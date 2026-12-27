# SPDX-License-Identifier: GPL-3.0-only
"""Actual disposable Git repositories, fictional files, stdlib only.
Run python -B test_guarded_memory_commit.py and python -O -B ... .
"""
import json
import os
import subprocess
import tempfile
from pathlib import Path
from unittest.mock import patch
from guarded_memory_commit import commit_memory, CommitHeld


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, stderr=subprocess.STDOUT).strip()


def init(root):
    root.mkdir(exist_ok=True)
    git(root, 'init', '-q')
    git(root, 'config', 'user.name', 'Fictional Test')
    git(root, 'config', 'user.email', 'fixture@example.invalid')
    git(root, 'config', 'commit.gpgsign', 'false')
    git(root, 'config', 'core.autocrlf', 'false')
    git(root, 'config', 'core.hooksPath', str(root / '.git' / 'hooks'))
    git(root, 'commit', '--allow-empty', '-qm', 'baseline')
    return root


def run():
    checks = {}
    def check(name, ok):
        if not ok:
            raise RuntimeError(name)
        checks[name] = True
    def held(root, files, reason, message='fixture'):
        try:
            commit_memory(root, files, message)
        except CommitHeld as e:
            return str(e) == reason
        return False
    def put(root, name, value='fictional data\n'):
        (root / name).write_text(value, encoding='utf-8')
    with tempfile.TemporaryDirectory(prefix='fu_scope_') as d:
        base = Path(d)
        parent = init(base / 'parent'); mem = parent / 'memory'; mem.mkdir()
        put(parent, 'outside.txt'); put(mem, 'human.md')
        old = git(parent, 'rev-parse', 'HEAD')
        check('no_nested_repo_held', held(mem, ['human.md'], 'DEDICATED_REPO_REQUIRED'))
        check('parent_head_and_index_unchanged', git(parent, 'rev-parse', 'HEAD') == old and not git(parent, 'diff', '--cached', '--name-only'))
        init(mem)
        put(mem, 'conversation.jsonl'); put(mem, 'unrelated.txt')
        r = commit_memory(mem, ['human.md'], 'fictional commit')
        check('nested_commit_exact', r['state']=='COMMITTED' and r['paths']==['human.md'] and r['commit'].encode()==git(mem,'rev-parse','HEAD'))
        check('parent_still_unchanged', git(parent,'rev-parse','HEAD')==old and not git(parent,'diff','--cached','--name-only'))
        check('unselected_files_not_staged', git(mem,'ls-files')==b'human.md' and not git(mem,'diff','--cached','--name-only'))
        check('no_change_explicit',commit_memory(mem,['human.md'],'repeat')=={'state':'NO_CHANGE','commit':None,'paths':[]})
        check('unowned_file_rejected',held(mem,['conversation.jsonl'],'PATH_SCOPE'))
        check('traversal_rejected',held(mem,['../outside.txt'],'PATH_SCOPE'))
        check('duplicate_path_rejected',held(mem,['human.md','human.md'],'DUPLICATE_PATH'))
        check('missing_file_held',held(mem,['world.md'],'REGULAR_FILE_REQUIRED'))
        check('empty_paths_held',held(mem,[],'PATH_SCOPE'))
        check('empty_message_held',held(mem,['human.md'],'MESSAGE_REQUIRED',message=' '))
        put(mem,'world.md'); put(mem,'receipts.jsonl')
        r=commit_memory(mem,['world.md','receipts.jsonl'],'heartbeat fixture')
        check('two_owned_files_only',r['paths']==['receipts.jsonl','world.md'])
        git(mem,'add','--','unrelated.txt'); head=git(mem,'rev-parse','HEAD'); index=git(mem,'diff','--cached','--binary')
        check('unrelated_index_held',held(mem,['human.md'],'PREEXISTING_INDEX'))
        check('unrelated_index_preserved',git(mem,'rev-parse','HEAD')==head and git(mem,'diff','--cached','--binary')==index)
        git(mem,'reset','-q','HEAD','--','unrelated.txt')
        put(mem,'human.md','fictional revised\n'); git(mem,'add','--','human.md'); index=git(mem,'diff','--cached','--binary')
        check('owned_preexisting_index_held',held(mem,['human.md'],'PREEXISTING_INDEX'))
        check('owned_index_preserved',git(mem,'diff','--cached','--binary')==index and git(mem,'rev-parse','HEAD')==head)
        git(mem,'reset','-q','HEAD','--','human.md')
        with patch.dict(os.environ,{'GIT_INDEX_FILE':str(base/'other-index')}):
            check('ambient_override_held',held(mem,['human.md'],'AMBIENT_GIT_ENV'))
        check('no_external_index_created',not (base/'other-index').exists())
        # A real rejecting hook; only a fictional repository is affected.
        hook=mem/'.git'/'hooks'/'pre-commit'; hook.write_text('#!/bin/sh\nexit 1\n'); hook.chmod(0o700)
        check('real_commit_failure_visible',held(mem,['human.md'],'GIT_FAILED:commit'))
        check('failure_keeps_head_and_staged_change',git(mem,'rev-parse','HEAD')==head and git(mem,'diff','--cached','--name-only')==b'human.md')
        hook.unlink(); git(mem,'reset','-q','HEAD','--','human.md')
        (mem/'archival.jsonl').symlink_to(parent/'outside.txt')
        check('symlink_held',held(mem,['archival.jsonl'],'REGULAR_FILE_REQUIRED'))
        check('symlink_target_unmodified',(parent/'outside.txt').read_text()=='fictional data\n')
        empty=base/'empty'; empty.mkdir(); put(empty,'human.md')
        check('no_repo_no_auto_init',held(empty,['human.md'],'DEDICATED_REPO_REQUIRED') and not (empty/'.git').exists())
    return {'checks':checks,'passed':len(checks),'scope':'fictional disposable local Git repositories; no kernel execution, network, real memory, or external effects'}


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
