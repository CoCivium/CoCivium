"""FU scoped Git checkpoint reference; not installed in the incumbent.

Caller must own a repository-wide writer lease (including external editors).
Refuse pre-existing staged changes. Never stage unrelated files, reset the
index or retry a possibly committed operation automatically. A failure after
staging may leave an index requiring owner reconciliation. Successful Git
readback is not power-loss durability, semantic correctness, or acceptance.
"""
import hashlib
import pathlib
import subprocess


class CheckpointHold(RuntimeError):
    def __init__(self, reason, stage_attempted=False, commit_attempted=False):
        super().__init__(reason)
        self.reason = reason
        self.stage_attempted = stage_attempted
        self.commit_attempted = commit_attempted


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def checkpoint(root, names, message):
    root = pathlib.Path(root).resolve(strict=True)
    names = tuple(names)
    # Incumbent memory files are flat, ASCII-named files, not arbitrary paths.
    import re
    if (not names or len(set(names)) != len(names) or
            any(not isinstance(n, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", n)
                or n.casefold() == ".git" for n in names)):
        raise CheckpointHold("INVALID_SCOPE")
    if not isinstance(message, str) or not message.strip() or "\0" in message:
        raise CheckpointHold("INVALID_MESSAGE")
    attempted = [False, False]
    def hold(reason):
        raise CheckpointHold(reason, *attempted)
    def git(*args, ok=(0,)):
        try:
            r = subprocess.run(["git", "--literal-pathspecs", "-C", str(root), *args],
                               capture_output=True, timeout=20)
        except (OSError, subprocess.TimeoutExpired):
            hold("GIT_UNAVAILABLE_OR_TIMEOUT")
        if r.returncode not in ok:
            hold("GIT_FAILED_" + args[0].upper().replace("-", "_"))
        return r.stdout, r.returncode
    def paths(raw):
        try:
            return {x.decode("utf-8") for x in raw.split(b"\0") if x}
        except UnicodeError:
            hold("UNREADABLE_PATH")
    top, _ = git("rev-parse", "--show-toplevel")
    if pathlib.Path(top.decode("utf-8").strip()).resolve() != root:
        hold("NOT_REPOSITORY_ROOT")
    # Require an existing parent commit; initial repository bootstrapping is separate.
    parent = git("rev-parse", "--verify", "HEAD")[0].strip().decode("ascii")
    if git("diff", "--cached", "--quiet", "--exit-code", ok=(0,1))[1]:
        hold("PREEXISTING_STAGED_CHANGES")
    # No merge/rebase continuation or unmerged index.
    if git("ls-files", "-u")[0]:
        hold("UNMERGED_INDEX")
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
                   "rebase-apply", "rebase-merge", "sequencer"):
        raw, _ = git("rev-parse", "--git-path", marker)
        location = pathlib.Path(raw.decode("utf-8").strip())
        if not location.is_absolute():
            location = root / location
        if location.exists():
            hold("IN_PROGRESS_GIT_OPERATION")
    before = {}
    for n in names:
        p = root / n
        if p.is_symlink() or not p.is_file() or p.resolve().parent != root:
            hold("MISSING_OR_NONREGULAR_SCOPE")
        before[n] = p.read_bytes()
    attempted[0] = True
    git("add", "--", *names)
    staged = paths(git("diff", "--cached", "--name-only", "-z", "--no-renames")[0])
    if not staged <= set(names):
        hold("UNEXPECTED_STAGED_PATH")
    # Reject transformations, missing blobs, or edits during preparation.
    for n in names:
        if git("show", ":" + n)[0] != before[n] or (root / n).read_bytes() != before[n]:
            hold("SOURCE_OR_INDEX_BYTE_DRIFT")
    if git("rev-parse", "--verify", "HEAD")[0].strip().decode("ascii") != parent:
        hold("PARENT_MOVED")
    if not staged:
        return dict(state="VERIFIED_NO_CHANGE", commit=parent, parent=parent,
                    paths={n:sha256(b) for n,b in before.items()},
                    new_commit=False, durability_verified=False, successor_authorized=False)
    attempted[1] = True
    # Normal Git commit honors repository hooks; this reference is not a sandbox.
    git("commit", "--only", "-m", message, "--", *names)
    head = git("rev-parse", "--verify", "HEAD")[0].strip().decode("ascii")
    parents = git("rev-list", "--parents", "-n", "1", head)[0].decode("ascii").split()
    if parents != [head, parent]:
        hold("UNEXPECTED_PARENT")
    changed = paths(git("diff-tree", "--no-commit-id", "--name-only", "--no-renames",
                        "-r", "-z", head)[0])
    if changed != staged or not changed <= set(names):
        hold("COMMIT_SCOPE_DRIFT")
    for n in names:
        if git("show", head+":"+n)[0] != before[n] or (root / n).read_bytes() != before[n]:
            hold("COMMIT_OR_SOURCE_BYTE_DRIFT")
    if git("diff", "--cached", "--quiet", "--exit-code", ok=(0,1))[1]:
        hold("POSTCOMMIT_INDEX_NOT_CLEAN")
    return dict(state="VERIFIED_GIT_CHECKPOINT", commit=head, parent=parent,
                paths={n:sha256(b) for n,b in before.items()}, new_commit=True,
                durability_verified=False, successor_authorized=False)


if __name__ == "__main__":
    import ast, datetime, json, os, tempfile, urllib.request
    from unittest.mock import patch
    CORE="4e374c078c81dede742652ebfca3c69bd439b168"
    PIN="02eb8f524092f737ad404a976e946dc2bd3a88ef"
    checks={}
    def ck(key, value):
        if not value: raise RuntimeError("HOLD "+key)
        checks[key]=True
    def blob(b): return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
    with urllib.request.urlopen("https://raw.githubusercontent.com/CoCivium/CoCivium/"+CORE+"/fu/fu_kernel.py",timeout=10) as r:
        raw=r.read(262145)
    ck("kernel_blob",len(raw)<=262144 and blob(raw)==PIN)
    node=next(n for n in ast.parse(raw).body if isinstance(n,ast.FunctionDef) and n.name=="_git_commit")
    with tempfile.TemporaryDirectory(prefix="fu-checkpoint-fixtures-") as d:
        sandbox=pathlib.Path(d)
        # Disallow inherited config/identity and repository selection in the fixture.
        keys=[k for k in os.environ if k.startswith("GIT_")]
        saved={k:os.environ.pop(k) for k in keys}
        isolated={"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":str(sandbox/"empty-global"),
                  "GIT_TERMINAL_PROMPT":"0"}
        os.environ.update(isolated)
        (sandbox/"empty-global").write_bytes(b"")
        def git(root,*a,ok=(0,)):
            z=subprocess.run(["git","-C",str(root),*a],capture_output=True,timeout=10)
            if z.returncode not in ok: raise RuntimeError("fixture git "+a[0])
            return z.stdout
        def init(label):
            root=sandbox/label;root.mkdir()
            git(root,"init","-q")
            git(root,"config","user.name","FU fictional test")
            git(root,"config","user.email","fixture@example.invalid")
            git(root,"config","commit.gpgsign","false")
            git(root,"config","core.autocrlf","false")
            git(root,"config","core.hooksPath",str(sandbox/"empty-hooks"))
            (sandbox/"empty-hooks").mkdir(exist_ok=True)
            (root/"human.md").write_bytes(b"fictional base\n")
            git(root,"add","--","human.md")
            git(root,"commit","-qm","fixture base")
            return root
        def head(root): return git(root,"rev-parse","HEAD").strip()
        def held(label,root,names,reason,stage=False,commit=False):
            try:checkpoint(root,names,"fictional checkpoint")
            except CheckpointHold as e:
                ck(label,e.reason==reason and e.stage_attempted==stage and e.commit_attempted==commit)
            else:ck(label,False)
        try:
            old=init("old")
            env={"MEM":old,"subprocess":subprocess}
            exec(compile(ast.Module(body=[node],type_ignores=[]),"<pinned _git_commit>","exec"),env)
            (old/"human.md").write_bytes(b"fictional revised\n")
            (old/"unrelated.txt").write_bytes(b"fictional unrelated\n")
            env["_git_commit"]("legacy witness")
            ck("legacy_captures_unrelated",git(old,"show","HEAD:unrelated.txt")==b"fictional unrelated\n")
            old_head=head(old)
            git(old,"config","user.name","")
            git(old,"config","user.email","")
            (old/"human.md").write_bytes(b"legacy failure\n")
            ck("legacy_failure_silent",env["_git_commit"]("legacy failure") is None and head(old)==old_head)
            root=init("candidate")
            (root/"human.md").write_bytes(b"fictional revised\n")
            (root/"archival.jsonl").write_bytes(b'{"fictional":true}\n')
            (root/"unrelated.txt").write_bytes(b"leave untouched\n")
            parent=head(root)
            r=checkpoint(root,["human.md","archival.jsonl"],"scoped witness")
            ck("scoped_commit",r["state"]=="VERIFIED_GIT_CHECKPOINT" and r["new_commit"] and
               r["parent"].encode()==parent and r["commit"].encode()==head(root))
            ck("exact_existing_bytes",git(root,"show","HEAD:human.md")==b"fictional revised\n")
            ck("exact_new_bytes",git(root,"show","HEAD:archival.jsonl")==b'{"fictional":true}\n')
            ck("unrelated_untracked",b"?? unrelated.txt" in git(root,"status","--porcelain") and
               (root/"unrelated.txt").read_bytes()==b"leave untouched\n")
            ck("not_power_loss_or_authority",not r["durability_verified"] and not r["successor_authorized"])
            current=head(root)
            r=checkpoint(root,["human.md","archival.jsonl"],"no change")
            ck("idempotent_no_new_commit",r["state"]=="VERIFIED_NO_CHANGE" and not r["new_commit"] and head(root)==current)
            git(root,"add","--","unrelated.txt")
            staged=git(root,"diff","--cached","--binary")
            held("foreign_index_held",root,["human.md"],"PREEXISTING_STAGED_CHANGES")
            ck("foreign_index_unchanged",git(root,"diff","--cached","--binary")==staged and head(root)==current)
            other=init("rejects")
            held("traversal_rejected",other,["../human.md"],"INVALID_SCOPE")
            held("duplicate_rejected",other,["human.md","human.md"],"INVALID_SCOPE")
            held("missing_file_rejected",other,["missing.md"],"MISSING_OR_NONREGULAR_SCOPE")
            (other/"nested").mkdir()
            held("subdirectory_rejected",other/"nested",["human.md"],"NOT_REPOSITORY_ROOT")
            fail=init("failed-commit")
            start=head(fail)
            (fail/"human.md").write_bytes(b"changed before failure\n")
            git(fail,"config","user.name","")
            git(fail,"config","user.email","")
            held("commit_failure_visible",fail,["human.md"],"GIT_FAILED_COMMIT",True,True)
            ck("commit_failure_no_head_move",head(fail)==start)
            ck("failed_stage_retained",git(fail,"show",":human.md")==b"changed before failure\n")
            # A Git clean filter/normalization must not silently alter source bytes.
            drift=init("transform")
            (drift/".gitattributes").write_bytes(b"human.md text eol=lf\n")
            (drift/"human.md").write_bytes(b"fictional CRLF\r\n")
            prev=head(drift)
            held("normalization_held",drift,["human.md"],"SOURCE_OR_INDEX_BYTE_DRIFT",True,False)
            ck("normalization_no_commit",head(drift)==prev)
            unavailable=init("unavailable")
            with patch.object(subprocess,"run",side_effect=subprocess.TimeoutExpired("git",20)):
                held("timeout_visible",unavailable,["human.md"],"GIT_UNAVAILABLE_OR_TIMEOUT")
            ck("no_runtime_memory",not (sandbox/"memory").exists())
        finally:
            for k in isolated:os.environ.pop(k,None)
            os.environ.update(saved)
    ck("scratch_removed",not sandbox.exists())
    b=pathlib.Path(__file__).read_bytes()
    print(json.dumps(dict(state="SCOPED_GIT_CHECKPOINT_REFERENCE",utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        kernel_commit=CORE,kernel_blob=PIN,source_blob=blob(b),source_sha256=sha256(b),
        matched=len(checks),checks=checks,authority="NONE",live_integration=False,receiver_ack=False,
        scope="Pinned original function, fictional Git repos, ordinary local Git operations. No real FU memory, model, live transition, crash/power-loss durability, independent host or cross-process writer exclusion."),sort_keys=True))
