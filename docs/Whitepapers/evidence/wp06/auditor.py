"""Separate auditor. Sees a folder of logs with random names, and anchors.json. Prints {name: looks_intact}."""
import hashlib, json, sys
from pathlib import Path

sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
folder = Path(sys.argv[1])
anchors = json.loads((folder / "anchors.json").read_text())


def intact(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if json.loads(line).get("prev") != sha(lines[i - 1] if i else "")[:16]:
            return False
    return all(len(lines) >= n and sha("\n".join(lines[:n])) == h for n, h in anchors)


print(json.dumps({p.name: intact(p) for p in sorted(folder.glob("*.jsonl"))}))
