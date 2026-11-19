#!/usr/bin/env python3
"""Local CoVault/server (LAN/NAS filesystem) canary kit, stdlib only. Runs on the machine
that can see the vault; a cloud session should never hold that mount.

  write     --root DIR --vault-id ID --name NAME --file BYTES [--identity ID] [--session-id ID]
  readback  --root DIR --vault-id ID --rel canary/NAME [--expect-sha256 HEX]
            [--reader-identity ID] [--session-id ID]
  assemble  --write W.json --readback R.json --receiver-identity ID
            [--attestation A.json] [--disposition NONE|KEEP_MASTER]

write: atomic create-only into DIR/canary/NAME. Bytes go to a private temp file in the
same directory (fsync), then os.link() to the final name, which fails if the name exists.
Identical bytes already present -> NOOP_ALREADY_PRESENT; different bytes -> COLLISION_HOLD,
never overwritten. If the filesystem refuses hard links (some SMB/NAS mounts), it falls back
to O_CREAT|O_EXCL (still create-only; not crash-atomic; recorded as write_mode).
Foreign leftover temp files are counted, never deleted.
readback: run from a different process/session; re-reads and hashes the bytes.
assemble: builds a CoVaultReadproof.R2 receipt. Without --attestation it caps at HASH_VERIFIED.

Privacy: outputs carry vault_id + ptr:sha256(vault_id + "\\n" + rel) only, never DIR.
Exit: 0 = WRITTEN_PENDING_READBACK / NOOP_ALREADY_PRESENT / HASH_VERIFIED / assembled;
      1 = COLLISION_HOLD / MISMATCH_OR_ABSENT / RECEIVER_UNREACHABLE; 2 = usage.
"""
import argparse
import errno
import hashlib
import json
import os
import re
import secrets
import sys
from datetime import datetime, timezone

NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,120}$")
TMP_PREFIX = ".w08tmp-"


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def pointer(vault_id, rel):
    return "ptr:sha256:" + hashlib.sha256(("%s\n%s" % (vault_id, rel)).encode("utf-8")).hexdigest()


def _fsync_dir(d):
    try:
        fd = os.open(d, os.O_RDONLY)
    except OSError:
        return  # e.g. Windows: directories cannot be opened for fsync
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def write(root, vault_id, name, data, identity="w08-local-writer", session_id="UNKNOWN"):
    rel = "canary/" + name
    res = {"schema": "CoFsCanaryWrite.R0", "vault_id": vault_id, "rel": rel,
           "pointer": pointer(vault_id, rel), "sha256": hashlib.sha256(data).hexdigest(),
           "bytes": len(data), "identity": identity, "session_id": session_id,
           "sent_utc": utc(), "landed_utc": None, "status": None, "write_mode": None,
           "foreign_tmp_leftovers": 0, "detail": None}
    if not NAME.match(name) or name.startswith(TMP_PREFIX):
        res.update(status="COLLISION_HOLD", detail="name refused: basename [A-Za-z0-9._-] only")
        return res
    if not os.path.isdir(root):
        res.update(status="RECEIVER_UNREACHABLE", detail="vault root not mounted/visible")
        return res
    cdir = os.path.join(root, "canary")
    os.makedirs(cdir, exist_ok=True)
    dest = os.path.join(cdir, name)
    tmp = os.path.join(cdir, "%s%d-%s" % (TMP_PREFIX, os.getpid(), secrets.token_hex(6)))
    res["foreign_tmp_leftovers"] = sum(1 for x in os.listdir(cdir) if x.startswith(TMP_PREFIX))

    def existing():
        with open(dest, "rb") as fh:
            prior = fh.read()
        if prior == data:
            res.update(status="NOOP_ALREADY_PRESENT", detail="identical bytes already present")
        else:
            res.update(status="COLLISION_HOLD", detail="different bytes present; not overwritten")
        return res

    fd = os.open(tmp, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o644)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        try:
            os.link(tmp, dest)
            res["write_mode"] = "tmp_fsync_link_atomic"
        except FileExistsError:
            return existing()
        except OSError as e:
            if e.errno not in (errno.EPERM, errno.ENOTSUP, errno.EOPNOTSUPP, errno.EXDEV, errno.EACCES):
                raise
            try:
                fd2 = os.open(dest, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o644)
            except FileExistsError:
                return existing()
            with os.fdopen(fd2, "wb") as fh:
                fh.write(data)
                fh.flush()
                os.fsync(fh.fileno())
            res["write_mode"] = "excl_create_nonatomic_fallback"
    finally:
        try:
            os.unlink(tmp)  # only our own scratch file, created above
        except FileNotFoundError:
            pass
    _fsync_dir(cdir)
    res.update(status="WRITTEN_PENDING_READBACK", landed_utc=utc(),
               detail="written; LANDED requires separate-session readback")
    return res


def readback(root, vault_id, rel, expect=None, reader="UNKNOWN", session_id="UNKNOWN"):
    res = {"schema": "CoFsCanaryReadback.R0", "vault_id": vault_id, "rel": rel,
           "pointer": pointer(vault_id, rel), "reader_identity": reader, "session_id": session_id,
           "method": "fs_separate_process_read", "read_utc": utc(),
           "sha256": None, "bytes": None, "verdict": None}
    if not os.path.isdir(root):
        res["verdict"] = "RECEIVER_UNREACHABLE"
        return res
    p = os.path.normpath(os.path.join(root, rel))
    if os.path.commonpath([os.path.abspath(root), os.path.abspath(p)]) != os.path.abspath(root):
        res["verdict"] = "MISMATCH_OR_ABSENT"
        return res
    try:
        with open(p, "rb") as fh:
            data = fh.read()
    except FileNotFoundError:
        res["verdict"] = "MISMATCH_OR_ABSENT"
        return res
    res.update(sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
    res["verdict"] = "HASH_VERIFIED" if expect in (None, res["sha256"]) else "MISMATCH_OR_ABSENT"
    return res


def assemble(w, rb, receiver_identity, attestation=None, disposition="NONE"):
    if w.get("status") != "WRITTEN_PENDING_READBACK":
        raise ValueError("assemble needs the original WRITTEN write record, got %r; a NOOP rerun "
                         "confirms presence but cannot mint a second landing" % w.get("status"))
    if rb.get("verdict") != "HASH_VERIFIED" or rb.get("pointer") != w.get("pointer"):
        raise ValueError("readback must be HASH_VERIFIED for the same pointer")
    r = {
        "schema": "CoVaultReadproof.R2",
        "receipt_id": "receipt:w08:fs:%s" % w["pointer"][-16:],
        "object": {"id": "sha256:" + w["sha256"], "sha256": w["sha256"], "bytes": w["bytes"],
                   "path": w["pointer"]},
        "sender": {"identity": w["identity"], "session_id": w["session_id"], "sent_utc": w["sent_utc"]},
        "receiver": {"identity": receiver_identity, "attested_by": receiver_identity,
                     "vault": w["vault_id"], "path": w["pointer"], "stored_sha256": rb["sha256"],
                     "write_session_id": w["session_id"] + ":fswrite", "landed_utc": w["landed_utc"],
                     "landing_ref": {"kind": "fs", "vault_id": w["vault_id"], "pointer": w["pointer"],
                                     "bytes": rb["bytes"], "write_mode": w["write_mode"]}},
        "readback": {"session_id": rb["session_id"], "reader_identity": rb["reader_identity"],
                     "method": rb["method"], "read_utc": rb["read_utc"], "sha256": rb["sha256"]},
        "disposition": disposition,
        "nonclaims": ["LANDED_NE_PICKED_UP", "HASH_MATCH_NE_DELETE_SAFE", "POINTER_NE_LOCATION_DISCLOSURE"],
    }
    if attestation:
        r["receiver"]["attestation"] = attestation
    return r


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write")
    for a in ("--root", "--vault-id", "--name", "--file"):
        w.add_argument(a, required=True)
    w.add_argument("--identity", default="w08-local-writer")
    w.add_argument("--session-id", default="UNKNOWN")
    r = sub.add_parser("readback")
    for a in ("--root", "--vault-id", "--rel"):
        r.add_argument(a, required=True)
    r.add_argument("--expect-sha256")
    r.add_argument("--reader-identity", default="UNKNOWN")
    r.add_argument("--session-id", default="UNKNOWN")
    s = sub.add_parser("assemble")
    for a in ("--write", "--readback", "--receiver-identity"):
        s.add_argument(a, required=True)
    s.add_argument("--attestation")
    s.add_argument("--disposition", default="NONE", choices=("NONE", "KEEP_MASTER"))
    a = ap.parse_args(argv[1:])
    if a.cmd == "write":
        with open(a.file, "rb") as fh:
            out = write(a.root, a.vault_id, a.name, fh.read(), a.identity, a.session_id)
        rc = 0 if out["status"] in ("WRITTEN_PENDING_READBACK", "NOOP_ALREADY_PRESENT") else 1
    elif a.cmd == "readback":
        out = readback(a.root, a.vault_id, a.rel, a.expect_sha256, a.reader_identity, a.session_id)
        rc = 0 if out["verdict"] == "HASH_VERIFIED" else 1
    else:
        def ld(p):
            with open(p, encoding="utf-8") as fh:
                return json.load(fh)
        try:
            out = assemble(ld(a.write), ld(a.readback), a.receiver_identity,
                           ld(a.attestation) if a.attestation else None, a.disposition)
            rc = 0
        except ValueError as e:
            out, rc = {"error": str(e)}, 1
    sys.stdout.write(json.dumps(out, indent=2, sort_keys=True) + "\n")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
