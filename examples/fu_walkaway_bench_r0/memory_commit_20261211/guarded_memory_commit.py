# SPDX-License-Identifier: GPL-3.0-only
"""FU r1 proposed memory commit helper, not installed in the kernel.
Requires a trusted dedicated Git repo and exclusive writer/index ownership.
No automatic init, rollback, push, deletion, or consent/retention decision.
"""
import os
import subprocess
from pathlib import Path

OWNED = frozenset({'human.md', 'archival.jsonl', 'heartbeat_state.json',
                   'observations.jsonl', 'world.md', 'receipts.jsonl'})


class CommitHeld(RuntimeError):
    """Local file writes are not rolled back; an attempted add may leave staged data."""


def commit_memory(root, files, message):
    """Return scoped commit identity or explicit no-op; otherwise raise CommitHeld.

    Conservative candidate: no ambient GIT_* overrides, linked worktrees, symlink
    files, deletions, pre-existing staged changes or out-of-allowlist paths.
    Does not fence other processes or hostile repository configuration/hooks.
    Caller must decide which records may be retained in Git history.
    """
    def need(ok, reason):
        if not ok:
            raise CommitHeld(reason)

    need(not any(k.upper().startswith('GIT_') for k in os.environ), 'AMBIENT_GIT_ENV')
    root = Path(root)
    need(root.is_dir() and not root.is_symlink(), 'MEMORY_ROOT_REQUIRED')
    root = root.resolve()
    need((root / '.git').is_dir() and not (root / '.git').is_symlink(), 'DEDICATED_REPO_REQUIRED')
    need(isinstance(files, (list, tuple)) and bool(files) and all(isinstance(f, str) and f in OWNED for f in files), 'PATH_SCOPE')
    need(len(set(files)) == len(files), 'DUPLICATE_PATH')
    need(isinstance(message, str) and bool(message.strip()) and '\x00' not in message, 'MESSAGE_REQUIRED')
    need(all((root / f).is_file() and not (root / f).is_symlink() for f in files), 'REGULAR_FILE_REQUIRED')

    def git(*args):
        try:
            p = subprocess.run(['git', *args], cwd=root, capture_output=True, timeout=20, check=False)
        except (OSError, subprocess.TimeoutExpired) as e:
            raise CommitHeld('GIT_UNAVAILABLE_OR_TIMEOUT') from e
        need(p.returncode == 0, 'GIT_FAILED:' + args[0])
        return p.stdout

    def names(raw):
        return {os.fsdecode(x) for x in raw.split(b'\0') if x}

    top = Path(os.fsdecode(git('rev-parse', '--show-toplevel').rstrip(b'\r\n'))).resolve()
    gitdir = Path(os.fsdecode(git('rev-parse', '--absolute-git-dir').rstrip(b'\r\n'))).resolve()
    need(top == root and gitdir == (root / '.git').resolve(), 'REPO_SCOPE')
    need(not names(git('diff', '--cached', '--name-only', '-z')), 'PREEXISTING_INDEX')
    git('add', '--', *files)
    staged = names(git('diff', '--cached', '--name-only', '-z'))
    need(staged <= set(files), 'STAGING_SCOPE')
    if not staged:
        return {'state': 'NO_CHANGE', 'commit': None, 'paths': []}
    git('commit', '-q', '-m', message)
    commit = git('rev-parse', 'HEAD').decode('ascii').strip()
    actual = names(git('diff-tree', '--root', '--no-commit-id', '--name-only', '-r', '-z', commit))
    need(actual == staged, 'POSTCOMMIT_SCOPE_MISMATCH')
    need(not names(git('diff', '--cached', '--name-only', '-z')), 'POSTCOMMIT_INDEX_CHANGED')
    return {'state': 'COMMITTED', 'commit': commit, 'paths': sorted(actual)}
