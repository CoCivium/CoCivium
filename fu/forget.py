"""Forget one thing, everywhere FU's memory folder keeps it, including the old versions.

  python forget.py <memory folder> "words to forget"          shows what would go. Changes nothing.
  python forget.py <memory folder> "words to forget" --yes    does it. Cannot be undone: that is the point.

Any line (or chat record) containing those words is removed from the current files and from every past version.
Everything else, and its history, stays. Stop FU first, so that nothing is written half-way through.

What it cannot reach, and says so each time: other copies (backups, sync folders, a chat app's own database),
the same fact in different words, and what a model learned in training. Receipts are not rewritten: they hold short
fingerprints, not text, but someone who guesses the exact old message could confirm the guess.
"""
import argparse, json, os, re, shutil, subprocess, sys, urllib.request
from pathlib import Path

KEEP = {"receipts.jsonl"}
fold = lambda s: re.sub(r"\s+", " ", s).casefold().strip()


def git(mem, *a, data=None, env=None):
    r = subprocess.run(["git", *a], cwd=mem, input=data, capture_output=True, env={**os.environ, **(env or {})})
    if r.returncode: raise RuntimeError(f"git {a[0]}: {r.stderr.decode(errors='replace')[:300]}")
    return r.stdout


def texts(v):
    if isinstance(v, str): yield v
    elif isinstance(v, dict):
        for k, x in v.items(): yield str(k); yield from texts(x)
    elif isinstance(v, list):
        for x in v: yield from texts(x)


def has(line, want):
    if want in fold(line): return True
    if line.lstrip()[:1] in "{[":                       # chat records may store letters as \\u codes
        try: return any(want in fold(t) for t in texts(json.loads(line)))
        except ValueError: pass
    return False


def read_text(raw):
    """Text and the way it was stored. Windows tools still write older formats, and a skipped file is a secret kept."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"): return raw.decode("utf-16"), "utf-16"
    if b"\0" in raw: raise ValueError("not text")        # a database, say: cutting lines out would break it
    try: return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError: pass
    return raw.decode("latin-1"), "latin-1"


GONE = object()


def prune(v, want, gone, at=""):
    """Take out the smallest entry that holds the words, and keep its neighbours. Found by an independent review, 31 Dec 2026:
    the first version emptied the whole file."""
    if isinstance(v, str):
        if want in fold(v): gone.append(at or "the whole file"); return GONE
        return v
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            if want in fold(str(k)): gone.append(f"{at}/(an entry)"); continue
            y = prune(x, want, gone, f"{at}/{k}")
            if y is not GONE: out[k] = y
        return out
    if isinstance(v, list): return [y for y in (prune(x, want, gone, f"{at}/{i}") for i, x in enumerate(v)) if y is not GONE]
    return v


def scrub(name, raw, want):
    """Returns (new bytes, removed lines). A file that is not text is left alone, and still_there() reports it."""
    if Path(name).name in KEEP: return raw, []
    try: whole, code = read_text(raw)
    except ValueError: return raw, []
    lines = re.findall(r"[^\n]*\n|[^\n]+", whole)
    if name.endswith(".json"):                          # one record per file: a line cannot be cut out safely, an entry can
        try: d = json.loads(whole)
        except ValueError: pass
        else:
            gone = []; d = prune(d, want, gone)
            return ((json.dumps({} if d is GONE else d, ensure_ascii=False, indent=1) + "\n").encode(code), [f"({name}: {g})" for g in gone]) if gone else (raw, [])
    gone = [l for l in lines if has(l, want)]
    return (("".join(l for l in lines if l not in gone)).encode(code), gone) if gone else (raw, [])


def files(mem): return [p for p in sorted(mem.rglob("*")) if p.is_file() and ".git" not in p.relative_to(mem).parts]


def preview(mem, words):
    want = fold(words); out = {}
    for p in files(mem):
        n = p.relative_to(mem).as_posix(); g = scrub(n, p.read_bytes(), want)[1]
        if g: out[n] = [l.strip()[:160] for l in g]
    return out


def refusals(mem):
    """Everything that would stop the job half-way. Checked first, while nothing has been changed."""
    if not (mem / ".git").exists(): return []
    out = [f"this history has a tag I do not handle: {l.split()[0]}" for l in git(mem, "for-each-ref", "--format=%(refname) %(objecttype)").decode().splitlines() if l.split()[1] != "commit"]
    if (mem / ".git" / "index.lock").exists(): out.append("something else is using this memory folder (index.lock)")
    if (mem / ".git" / "shallow").exists(): out.append("this history is incomplete (a shallow copy)")
    return out


def rewrite_history(mem, want):
    """Rebuild each past commit without the words. Dates, order and everything else are kept."""
    if not (mem / ".git").exists(): return 0
    refs = [l.split() for l in git(mem, "for-each-ref", "--format=%(objectname) %(refname) %(objecttype)").decode().splitlines()]
    other = [r for _, r, t in refs if t != "commit"]
    if other: raise RuntimeError(f"this history has tags I do not handle: {other[:3]}")
    if not refs: return 0
    blobs, commits, changed = {}, {}, 0
    def tree(t):
        if t in blobs: return blobs[t]
        rows, new = git(mem, "ls-tree", "-z", t).split(b"\0"), []
        for r in filter(None, rows):
            meta, name = r.split(b"\t", 1); mode, kind, oid = meta.decode().split(); fn = name.decode("utf-8", "replace")
            if kind == "tree": n = tree(oid)
            elif kind == "blob":
                k = (oid, Path(fn).name in KEEP, fn.endswith(".json"))
                if k not in blobs:
                    raw = git(mem, "cat-file", "blob", oid); fresh, gone = scrub(fn, raw, want)
                    blobs[k] = git(mem, "hash-object", "-w", "--stdin", data=fresh).decode().strip() if gone else oid
                n = blobs[k]
            else: n = oid
            new.append(f"{mode} {kind} {n}\t".encode() + name)
        blobs[t] = git(mem, "mktree", "-z", data=b"\0".join(new) + b"\0").decode().strip() if new else t
        return blobs[t]
    for c in git(mem, "rev-list", "--reverse", "--topo-order", "--all").decode().split():
        raw = git(mem, "cat-file", "commit", c).decode("utf-8", "surrogateescape"); head, msg = raw.split("\n\n", 1)
        out, skip = [], False
        for l in head.split("\n"):
            if skip and l.startswith(" "): continue
            skip = False; k, _, v = l.partition(" ")
            if k == "tree": l = "tree " + tree(v)
            elif k == "parent": l = "parent " + commits[v]
            elif k in ("gpgsig", "gpgsig-sha256"): skip = True; continue   # an old signature cannot cover new content
            out.append(l)
        msg = "".join(x for x in msg.splitlines(True) if want not in fold(x)) or "(message removed)\n"
        body = ("\n".join(out) + "\n\n" + msg).encode("utf-8", "surrogateescape")
        commits[c] = git(mem, "hash-object", "-t", "commit", "-w", "--stdin", data=body).decode().strip(); changed += commits[c] != c
    for oid, ref, _ in refs: git(mem, "update-ref", ref, commits[oid], oid)
    return changed


def still_there(mem, want):
    """Look again, in every file and in every object git still holds, reachable or not."""
    def inside(raw):
        try: t = read_text(raw)[0]
        except ValueError:                              # not text: look for the bytes themselves, in both common spellings
            low = raw.lower(); return any(want.encode(c) in low for c in ("utf-8", "utf-16-le"))
        return want in fold(t) or any(has(x, want) for x in t.split("\n") if "\\u" in x)
    left = [p.relative_to(mem).as_posix() for p in files(mem) if p.name not in KEEP and inside(p.read_bytes())]
    if (mem / ".git").exists():
        for l in git(mem, "cat-file", "--batch-all-objects", "--batch-check").decode().splitlines():
            oid, kind, _ = l.split()
            if kind in ("blob", "commit") and inside(git(mem, "cat-file", kind, oid)): left.append("git:" + oid[:10])
    return left


def forget(mem, words):
    mem = Path(mem); want = fold(words)
    if len(want) < 4: raise ValueError("too short: that would remove far more than you mean")
    no = refusals(mem)
    if no: raise RuntimeError("nothing was changed: " + "; ".join(no))
    n = 0
    for p in files(mem):
        fresh, gone = scrub(p.relative_to(mem).as_posix(), p.read_bytes(), want)
        if gone:
            t = p.with_name(p.name + ".forget-tmp"); t.write_bytes(fresh); os.replace(t, p); n += len(gone)
    past = 0
    if (mem / ".git").exists():
        git(mem, "add", "-A")
        if git(mem, "status", "--porcelain"): git(mem, "-c", "user.name=FU", "-c", "user.email=fu@localhost", "commit", "-q", "-m", "memory updated")
        past = rewrite_history(mem, want)
        git(mem, "reset", "-q")
        for f in ("ORIG_HEAD", "FETCH_HEAD", "COMMIT_EDITMSG"): (mem / ".git" / f).unlink(missing_ok=True)
        git(mem, "reflog", "expire", "--expire=now", "--expire-unreachable=now", "--all"); git(mem, "gc", "-q", "--prune=now")
    return {"lines_removed": n, "past_versions_rewritten": past, "still_found": still_there(mem, want)}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(); a.add_argument("memory", type=Path); a.add_argument("words"); a.add_argument("--yes", action="store_true")
    a.add_argument("--port", default=os.environ.get("FU_PORT", "4200")); o = a.parse_args()
    if not (o.memory / "human.md").exists(): sys.exit("That does not look like FU's memory folder (no human.md).")
    if not o.yes:
        found = preview(o.memory, o.words)
        for n, ls in found.items(): print(f"\n{n}: {len(ls)} line(s)"); [print("   ", l) for l in ls[:8]]
        old = "" if not (o.memory / ".git").exists() else " Past versions will be cleaned too, even if nothing is listed here."
        print(f"\nNothing has been changed.{old} To forget this for good, run it again with --yes."); sys.exit(0)
    try: urllib.request.urlopen(f"http://127.0.0.1:{o.port}/health", timeout=3); sys.exit("FU is running. Please stop it first, so nothing is written half-way through.")
    except OSError: pass
    try: r = forget(o.memory, o.words)
    except RuntimeError as e: sys.exit(f"Stopped, {e}")
    print(f"Removed {r['lines_removed']} line(s) and cleaned {r['past_versions_rewritten']} past version(s).")
    print("Checked again: nothing left in this folder." if not r["still_found"] else f"WARNING, still found in: {r['still_found']}")
    print("Not reached: other copies such as backups, sync folders or a chat app's own history, and the same fact in other words.")
    sys.exit(1 if r["still_found"] else 0)
