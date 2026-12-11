"""CoPinCascadeCheck r0: find stale pins left behind by a change.

For every file changed between BASE and HEAD, compute its OLD git blob SHA-1 and OLD SHA-256, then
search the tracked tree at HEAD for any file that still contains either value. A hit means some
manifest, receipt or index still pins the old bytes and will fail its gate (now or on a schedule).

Usage: python scripts/copin_cascade_check.py BASE [HEAD]   (exit 1 if stale pins are found)
Historical logs (docs/Operations/*) are reported separately as informational, not failures.
"""
import hashlib, subprocess, sys

def git(*a, binary=False):
    out = subprocess.run(["git", *a], capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode("utf-8", "replace")

def main():
    base = sys.argv[1]; head = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
    changed = [p for p in git("diff", "--name-only", f"{base}..{head}").splitlines() if p]
    olds = {}
    for p in changed:
        try:
            raw = git("show", f"{base}:{p}", binary=True)
        except subprocess.CalledProcessError:
            continue  # file is new in HEAD
        blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
        olds[blob] = (p, "git_blob"); olds[hashlib.sha256(raw).hexdigest()] = (p, "sha256")
    stale, info = [], []
    if olds:
        args = ["grep", "-l", "-F"]
        for h in olds: args += ["-e", h]
        try:
            files = git(*args, head, "--").splitlines()
        except subprocess.CalledProcessError:
            files = []  # git grep exits 1 when nothing matches
        for line in files:
            f = line.split(":", 1)[1] if line.startswith(head + ":") else line
            text = git("show", f"{head}:{f}", binary=True).decode("utf-8", "ignore")
            for h, (src, kind) in olds.items():
                if h in text and f != src:
                    (info if f.startswith("docs/Operations/") else stale).append((f, src, kind, h[:12]))
    for f, src, kind, h in stale:
        print(f"STALE_PIN {f} pins old {kind} {h} of {src}")
    for f, src, kind, h in info:
        print(f"INFO_HISTORICAL {f} mentions old {kind} {h} of {src}")
    print(f"checked {len(changed)} changed files; stale pins: {len(stale)}")
    return 1 if stale else 0

if __name__ == "__main__":
    sys.exit(main())
