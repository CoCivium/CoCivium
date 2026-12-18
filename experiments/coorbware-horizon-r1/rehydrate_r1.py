#!/usr/bin/env python3
"""CoOrbWare Renewable Horizon R1: local-only reduction and crash recovery.

Creates at most one child OS process at a time; intentionally kills only its own
spawned process. Uses synthetic data, no network, models, devices, external
actuators, credential access, persistent scheduler, or global claims.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

SPEC = {"schema": "CoOrbWare.Rehydrate.R1", "model": "SYNTHETIC",
        "source_namespace": "coorbware-horizon-r1-v1",
        "dimensions": ["work", "source", "time", "privacy", "evidence"]}
SPEC_BYTES = json.dumps(SPEC, sort_keys=True, separators=(",", ":")).encode()
SPEC_HASH = hashlib.sha256(SPEC_BYTES).hexdigest()
HOLD_CODES = {"SOURCE_CHANGED", "AUTHORITY_EXPIRED", "SOURCE_MISSING", "LOSSY_STATE",
              "CORRUPT_STATE", "INCOMPLETE_CHILD", "CONFLICTING_RESULT"}


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def payload(ordinal):
    return {"schema": SPEC["schema"], "spec_sha256": SPEC_HASH,
            "ordinal": ordinal, "result_sha256": digest((SPEC_HASH + ":" + str(ordinal)).encode()),
            "authority": "LOCAL_SYNTHETIC_ONLY", "effects": [], "receiver_ack": None}


def verify_payload(value, ordinal):
    if value != payload(ordinal):
        raise ValueError("HOLD_CONFLICTING_RESULT")


def sync_directory(folder):
    if os.name == "posix":
        fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def atomic_first_writer(path, data):
    """Commit one deterministic object or reuse exact bytes. Never clobber."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name("." + path.name + "." + str(os.getpid()) + ".temp")
    try:
        with tmp.open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        try:
            os.link(tmp, path)  # atomic no-replace on this local POSIX canary
            sync_directory(path.parent)
            created = True
        except FileExistsError:
            created = False
        if path.read_bytes() != data:
            raise ValueError("HOLD_CONFLICTING_RESULT")
        return "CREATED" if created else "REUSED_EXACT"
    finally:
        tmp.unlink(missing_ok=True)


def worker(root, phase, ordinal):
    dest = root / "results" / ("task_%03d.json" % ordinal)
    if phase == "PREPARE_THEN_WAIT":
        # All computation is deterministic, but no result is committed yet.
        _ = payload(ordinal)
        signal = root / "PREPARED"
    elif phase == "COMMIT_THEN_WAIT":
        atomic_first_writer(dest, encoded(payload(ordinal)))
        signal = root / "COMMITTED_UNACKED"
    elif phase == "RECOVER":
        disposition = atomic_first_writer(dest, encoded(payload(ordinal)))
        verify_payload(json.loads(dest.read_bytes()), ordinal)
        print(json.dumps({"result": disposition, "pid": os.getpid(),
                          "result_sha256": digest(dest.read_bytes())}), flush=True)
        return
    else:
        raise ValueError("unknown phase")
    signal.write_text(str(os.getpid()), encoding="ascii")
    with signal.open("rb") as f:
        os.fsync(f.fileno())
    # Parent must kill this exact owned PID. Timeout is a fail-closed safety.
    for _ in range(1000):
        time.sleep(0.01)
    sys.exit(78)


def run_owned_child(root, phase, ordinal=7):
    cmd = [sys.executable, str(Path(__file__).resolve()), "--worker", phase,
           "--root", str(root), "--ordinal", str(ordinal)]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    marker = root / ("PREPARED" if phase == "PREPARE_THEN_WAIT" else "COMMITTED_UNACKED")
    deadline = time.monotonic() + 5
    try:
        while time.monotonic() < deadline and not marker.exists():
            if p.poll() is not None:
                break
            time.sleep(0.01)
        if not marker.exists() or p.poll() is not None:
            raise ValueError("HOLD_INCOMPLETE_CHILD")
        if int(marker.read_text()) != p.pid:
            raise ValueError("HOLD_INCOMPLETE_CHILD")
        p.kill()  # exact subprocess started above, no OS/global process scan
        out, err = p.communicate(timeout=5)
        if p.returncode == 0:
            raise ValueError("HOLD_INCOMPLETE_CHILD")
        return {"phase": phase, "spawned_pid": p.pid, "killed_exit_code": p.returncode,
                "marker_observed": True, "child_output": out, "child_stderr": err}
    finally:
        if p.poll() is None:
            p.kill()
            p.communicate(timeout=5)


def run_clean_recovery(root, ordinal=7):
    cmd = [sys.executable, str(Path(__file__).resolve()), "--worker", "RECOVER",
           "--root", str(root), "--ordinal", str(ordinal)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=True)
    return json.loads(r.stdout)


def snapshot(cursor=4, *, expires_at_epoch=20):
    return {"schema": SPEC["schema"], "spec_sha256": SPEC_HASH,
            "cursor": cursor, "parent_root": epoch_root(cursor),
            "provenance": [{"ordinal": i, "source": SPEC_HASH, "outcome": "SYNTHETIC"}
                           for i in range(cursor)],
            "authority": {"scope": "LOCAL_SYNTHETIC_ONLY", "expires_at_epoch": expires_at_epoch},
            "privacy": "SYNTHETIC_PUBLIC", "receiver_ack": None}


def exact_restore(packed, *, expected_spec=SPEC_HASH,
                  expected_snapshot_sha256=None, now_epoch=9):
    if not expected_snapshot_sha256:
        raise ValueError("HOLD_MISSING_EXPECTED_DIGEST")
    try:
        raw = gzip.decompress(packed)
        obj = json.loads(raw)
    except (OSError, EOFError, ValueError, UnicodeDecodeError) as exc:
        raise ValueError("HOLD_CORRUPT_STATE") from exc
    if digest(raw) != expected_snapshot_sha256:
        raise ValueError("HOLD_SNAPSHOT_DIGEST_MISMATCH")
    if obj.get("spec_sha256") != expected_spec:
        raise ValueError("HOLD_SOURCE_CHANGED")
    if obj.get("authority", {}).get("expires_at_epoch", -1) < now_epoch:
        raise ValueError("HOLD_AUTHORITY_EXPIRED")
    if type(obj.get("cursor")) is not int or not 0 <= obj["cursor"] <= 8:
        raise ValueError("HOLD_INVALID_CURSOR")
    if len(obj.get("provenance", [])) != obj.get("cursor"):
        raise ValueError("HOLD_LOSSY_STATE")
    if obj.get("parent_root") != epoch_root(obj["cursor"]):
        raise ValueError("HOLD_CHECKPOINT_ROOT_MISMATCH")
    if encoded(obj) != raw:
        raise ValueError("HOLD_LOSSY_STATE")
    return obj


def epoch_root(cursor):
    state = digest(SPEC_BYTES)
    for i in range(cursor):
        state = digest((state + ":" + payload(i)["result_sha256"]).encode())
    return state


def resume_epoch(source_root, start_cursor, end_cursor):
    if not 0 <= start_cursor <= end_cursor <= 8:
        raise ValueError("HOLD_WINDOW_CEILING")
    state = source_root
    for i in range(start_cursor, end_cursor):
        state = digest((state + ":" + payload(i)["result_sha256"]).encode())
    return state


def verify_untrusted_restore(restored, reference):
    # Semantic and exact-source checks are distinct from byte-compression checks.
    if encoded(restored) != encoded(reference):
        raise ValueError("HOLD_LOSSY_STATE")
    return True


def run_canary(output):
    if output.exists():
        raise FileExistsError("refuse to overwrite: " + str(output))
    output.mkdir(parents=True, exist_ok=False)
    checks = []
    def check(name, expected, observed):
        def presentation(item):
            if isinstance(item, bytes):
                return {"sha256": digest(item), "bytes": len(item)}
            return item
        checks.append({"name": name, "status": "PASS" if expected == observed else "FAIL",
                       "expected": presentation(expected), "observed": presentation(observed)})
    original = snapshot()
    raw = encoded(original)
    packed = gzip.compress(raw, compresslevel=9, mtime=0)
    raw_hash = digest(raw)
    restored = exact_restore(packed, expected_snapshot_sha256=raw_hash)
    check("lossless_round_trip_exact_bytes", raw, encoded(restored))
    check("compressed_smaller_than_source", True, len(packed) < len(raw))
    check("two_epoch_resume_equals_baseline", epoch_root(8),
          resume_epoch(restored["parent_root"], restored["cursor"], restored["cursor"] + 4))
    try:
        exact_restore(packed)
        missing_digest_rejected = False
    except ValueError as exc:
        missing_digest_rejected = str(exc) == "HOLD_MISSING_EXPECTED_DIGEST"
    check("missing_snapshot_digest_rejected", True, missing_digest_rejected)
    check("no_fabricated_receiver_ack", None, restored["receiver_ack"])
    check("reduced_authority_scope_unchanged", "LOCAL_SYNTHETIC_ONLY", restored["authority"]["scope"])
    try:
        exact_restore(packed, expected_snapshot_sha256=raw_hash, now_epoch=21)
        expired = False
    except ValueError as exc:
        expired = str(exc) == "HOLD_AUTHORITY_EXPIRED"
    check("expired_authority_not_automatically_restored", True, expired)
    try:
        exact_restore(packed, expected_snapshot_sha256=raw_hash, expected_spec="f"*64)
        changed = False
    except ValueError as exc:
        changed = str(exc) == "HOLD_SOURCE_CHANGED"
    check("semantic_namespace_drift_rejected", True, changed)
    try:
        exact_restore(packed[:-6], expected_snapshot_sha256=raw_hash)
        corrupt = False
    except ValueError as exc:
        corrupt = str(exc) == "HOLD_CORRUPT_STATE"
    check("corrupt_compressed_snapshot_rejected", True, corrupt)
    altered = dict(original)
    altered["provenance"] = [{**x, "outcome": "ALTERED"} for x in original["provenance"]]
    tampered = gzip.compress(encoded(altered), compresslevel=9, mtime=0)
    try:
        exact_restore(tampered, expected_snapshot_sha256=raw_hash)
        tampered_rejected = False
    except ValueError as exc:
        tampered_rejected = str(exc) == "HOLD_SNAPSHOT_DIGEST_MISMATCH"
    check("canonical_but_tampered_payload_rejected", True, tampered_rejected)
    lossy = dict(original)
    lossy.pop("provenance")
    try:
        verify_untrusted_restore(lossy, original)
        no_exact = False
    except ValueError as exc:
        no_exact = str(exc) == "HOLD_LOSSY_STATE"
    check("lossy_compaction_cannot_claim_exact_reattachment", True, no_exact)
    # Two real OS processes deliberately terminated by the parent.
    before = output / "before_commit"
    before.mkdir()
    killed_before = run_owned_child(before, "PREPARE_THEN_WAIT")
    dest_before = before / "results" / "task_007.json"
    check("killed_before_commit_no_result", False, dest_before.exists())
    recovered_before = run_clean_recovery(before)
    check("restart_after_prepared_creates_one", "CREATED", recovered_before["result"])
    check("before_commit_result_count", 1, len(list((before / "results").glob("*.json"))))
    check("before_commit_exact_reference", encoded(payload(7)), dest_before.read_bytes())
    after = output / "after_commit_before_ack"
    after.mkdir()
    killed_after = run_owned_child(after, "COMMIT_THEN_WAIT")
    dest_after = after / "results" / "task_007.json"
    digest_before = digest(dest_after.read_bytes())
    mtime_before = dest_after.stat().st_mtime_ns
    recovered_after = run_clean_recovery(after)
    check("restart_after_commit_reuses_exact", "REUSED_EXACT", recovered_after["result"])
    check("after_commit_result_count", 1, len(list((after / "results").glob("*.json"))))
    check("after_commit_hash_unchanged", digest_before, digest(dest_after.read_bytes()))
    check("after_commit_file_not_overwritten", mtime_before, dest_after.stat().st_mtime_ns)
    check("two_distinct_killed_worker_processes", True,
          killed_before["spawned_pid"] != killed_after["spawned_pid"])
    check("recovery_not_same_pid_as_killed", True,
          recovered_before["pid"] != killed_before["spawned_pid"] and
          recovered_after["pid"] != killed_after["spawned_pid"])
    check("both_recovery_paths_identical_result", dest_before.read_bytes(), dest_after.read_bytes())
    conflict = dest_after
    prior = conflict.read_bytes()
    try:
        atomic_first_writer(conflict, encoded({"conflicting": True}))
        rejected_conflict = False
    except ValueError as exc:
        rejected_conflict = str(exc) == "HOLD_CONFLICTING_RESULT"
    check("conflicting_same_key_fails_closed", True, rejected_conflict)
    check("conflict_preserved_existing_result", prior, conflict.read_bytes())
    # One source identity projected to independent *formats* (not receivers).
    views = [{"mode": mode, "cursor": restored["cursor"], "source": SPEC_HASH,
              "epistemic": "SYNTHETIC", "runtime": False,
              "private_details": None if mode == "AMBIENT" else "SYNTHETIC_ONLY",
              "receiver_ack": None} for mode in ("HEADLESS", "COMAP", "COORB", "AMBIENT")]
    check("projection_source_invariant", 1, len({v["source"] for v in views}))
    check("ambient_hides_detail", None, views[-1]["private_details"])
    check("views_are_not_live_runtime", True, all(v["runtime"] is False for v in views))
    all_pass = all(x["status"] == "PASS" for x in checks)
    records = []
    run_token = digest(str(output).encode())[:12]
    def event(name, verdict, claim, proof):
        records.append({"schema": "CoStretch.BenchmarkEvo.R0", "event_id": "coorb-r1-"+name+"-"+run_token,
                        "run_id": "COORBWARE_REHYDRATE_R1_"+run_token, "task_id": "renewable-work-continuity",
                        "created_utc": "2026-10-23T22:37:00Z", "evidence_class": "DETERMINISTIC_LOCAL",
                        "task_sha256": digest(b"coorb-r1"), "fixture_sha256": SPEC_HASH,
                        "method": name, "verdict": verdict,
                        "checks": [{"name": claim, "outcome": verdict}],
                        "authority": {"effect_scope": "BOUNDED_AUTHORIZED", "consent_state": "NOT_REQUIRED"},
                        "lifecycle": {"stage": "VERIFIED_LOCAL", "landing_receipt_sha256": None,
                                      "receiver_ack_sha256": None, "integration_receipt_sha256": None},
                        "resource": {"wall_ms": None, "cpu_ms": None, "energy_j": None,
                                     "token_count": None, "peak_memory_bytes": None,
                                     "cost_usd": None, "reviewer_minutes": None},
                        "receiver": {"id": None, "origin_verified": False},
                        "notes": proof,
                        "nonclaims": ["NO_EXTERNAL_RECEIVER", "NOT_CROSS_HOST", "NOT_INFRA_RUNTIME", "NO_INFINITE_EXECUTION"]})
    event("lossless-recovery", "PASS" if all_pass else "FAIL", "finite-process-reconstruction", "exact byte and semantic/source checks")
    event("precommit-kill-retry", "PASS" if all_pass else "FAIL", "owner-process-killed", "local child killed before commit, restarted")
    event("postcommit-kill-retry", "PASS" if all_pass else "FAIL", "duplicate-durable-result", "local child killed after commit before ACK, reused exactly")
    event("always-recover-lossy", "FAIL", "unsupported-lossy-recovery-generalization", "intentional negative control")
    event("independent-device", "HOLD", "independent-receiver-unmeasured", "one local host only")
    event("forever-compute", "HOLD", "infinite-execution-unmeasured", "only finite tests")
    event("media-provider-gates", "HOLD", "external-media-gmail-model-unmeasured", "all external operational thresholds NOT_RUN")
    for value in records:
        value["created_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    (output / "snapshot.json.gz").write_bytes(packed)
    (output / "report.json").write_bytes(encoded({
        "schema": SPEC["schema"], "status": "PASS_LOCAL_ONLY" if all_pass else "FAIL",
        "spec_sha256": SPEC_HASH, "check_count": len(checks),
        "pass_count": sum(x["status"] == "PASS" for x in checks),
        "fail_count": sum(x["status"] == "FAIL" for x in checks),
        "checks": checks, "killed_processes": [killed_before, killed_after],
        "recovery_processes": [recovered_before, recovered_after],
        "before_snapshot_bytes": len(raw), "compressed_bytes": len(packed),
        "source_raw_sha256": digest(raw), "restored_raw_sha256": digest(encoded(restored)),
        "independent_device": False, "cross_platform": False,
        "effects": {"network": 0, "provider": 0, "external_send": 0, "persistent_workers": 0},
        "nonclaims": ["NOT_ANSWERING_FUTURE_ALWAYS", "NOT_LOSSY_REVERSIBILITY", "NO_RECEIVER_ACK",
                      "NO_NATIVE_COORBWARE", "NO_CLOUD_PROVIDER_ADAPTER"]})+b"\n")
    with (output / "benchmark_evo.jsonl").open("x", encoding="utf-8") as f:
        for row in records:
            f.write(encoded(row).decode("utf-8")+"\n")
    (output / "views.json").write_bytes(encoded(views)+b"\n")
    result = {"result": "PASS_LOCAL_ONLY" if all_pass else "FAIL",
              "checks": len(checks), "passed": sum(x["status"] == "PASS" for x in checks),
              "killed_processes": 2, "recovered_result_files": 2,
              "source_hash": SPEC_HASH, "run_path": str(output)}
    print(json.dumps(result, sort_keys=True))
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--worker", choices=["PREPARE_THEN_WAIT", "COMMIT_THEN_WAIT", "RECOVER"])
    p.add_argument("--root", type=Path)
    p.add_argument("--ordinal", type=int, default=7)
    p.add_argument("--run", type=Path)
    args = p.parse_args()
    if args.worker:
        if args.root is None or args.ordinal not in range(0, 8):
            raise SystemExit("HOLD_INVALID_WORKER_ARGS")
        worker(args.root, args.worker, args.ordinal)
        return
    if args.run is None:
        p.error("--run required unless --worker")
    outcome = run_canary(args.run)
    if outcome["result"] != "PASS_LOCAL_ONLY":
        raise SystemExit(2)

if __name__ == "__main__":
    main()
