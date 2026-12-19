"""Generate 999 deterministic combo-hypothesis slots for KidBook.

Each combo = 3 atoms from 3 different themes. Selection is seeded and
balanced so every atom appears a near-equal number of times. Slots start
as status 'slot'; written combos are marked 'written' in COMBOS_WRITTEN_R0.md
and listed in WRITTEN_IDS. Standard library only.
"""
import hashlib, itertools, json, random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
N = 999
SEED = 20261219
WRITTEN_IDS = {f"KB-C{i:03d}" for i in range(1, 10)}
FIXED = {  # hand-picked atoms for the first written combos
    "KB-C001": ["A02", "A33", "A36"], "KB-C002": ["A04", "A06", "A10"],
    "KB-C003": ["A16", "A18", "A27"], "KB-C004": ["A25", "A37", "A38"],
    "KB-C005": ["A07", "A20", "A32"], "KB-C006": ["A40", "A41", "A46"],
    "KB-C007": ["A11", "A19", "A39"], "KB-C008": ["A43", "A45", "A47"],
    "KB-C009": ["A22", "A23", "A28"],
}

def main():
    atoms = json.loads((HERE / "ATOMS_R0.json").read_text(encoding="utf-8"))["atoms"]
    theme = {a["id"]: a["theme"] for a in atoms}
    pool = [t for t in itertools.combinations(sorted(theme), 3)
            if len({theme[x] for x in t}) == 3]
    rng = random.Random(SEED)
    rng.shuffle(pool)
    used = Counter()
    fixed_sets = {tuple(sorted(v)) for v in FIXED.values()}
    for v in FIXED.values():
        used.update(v)
    chosen = []
    pool.sort(key=lambda t: 0)  # keep shuffled order
    while len(chosen) < N - len(FIXED):
        best = min((t for t in pool if t not in fixed_sets),
                   key=lambda t: sum(used[x] for x in t))
        pool.remove(best)
        chosen.append(best)
        used.update(best)
    combos = []
    for i in range(1, N + 1):
        cid = f"KB-C{i:03d}"
        ids = FIXED.get(cid) or list(chosen.pop(0))
        combos.append({"id": cid, "atoms": ids,
                       "themes": [theme[x] for x in ids],
                       "status": "written" if cid in WRITTEN_IDS else "slot"})
    out = {"id": "KIDBOOK_COMBOS_R0", "seed": SEED, "count": len(combos),
           "atom_usage_min": min(used.values()), "atom_usage_max": max(used.values()),
           "combos": combos}
    text = json.dumps(out, indent=1, ensure_ascii=False)
    (HERE / "COMBOS_R0.json").write_text(text + "\n", encoding="utf-8")
    print(len(combos), out["atom_usage_min"], out["atom_usage_max"],
          hashlib.sha256(text.encode()).hexdigest()[:16])

if __name__ == "__main__":
    main()
