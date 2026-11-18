"""Builds the deterministic fixture git repo used by the W10 tests.

Fixed author/committer identity and dates make the commit SHAs stable, so
the static fixture receipts can pin real objects.
"""
import os
import subprocess

FILES_C1 = {"src/input.md": "source v1\n", "out/s2-old.md": "derived from source v1\n"}
FILES_C2 = {"src/input.md": "source v2\n", "out/s2-new.md": "derived from source v2\n",
            "out/job.md": "w10 fixture job output\n", "out/review.md": "reviewed artifact\n"}
ENV = {"GIT_AUTHOR_NAME": "w10-fixture", "GIT_AUTHOR_EMAIL": "w10@fixture.invalid",
       "GIT_COMMITTER_NAME": "w10-fixture", "GIT_COMMITTER_EMAIL": "w10@fixture.invalid",
       "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def _git(path, *args, date=None):
    env = dict(os.environ, **ENV)
    if date:
        env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
    return subprocess.run(["git", "-C", path, *args], check=True, env=env,
                          capture_output=True).stdout.decode().strip()


def build(path):
    os.makedirs(path, exist_ok=True)
    _git(path, "init", "-q", "-b", "main")
    shas = []
    for files, date, msg in ((FILES_C1, "2026-11-18T10:00:00+00:00", "fixture c1"),
                             (FILES_C2, "2026-11-18T11:00:00+00:00", "fixture c2")):
        for rel, text in files.items():
            full = os.path.join(path, rel)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        _git(path, "add", "-A")
        _git(path, "commit", "-q", "--no-gpg-sign", "-m", msg, date=date)
        shas.append(_git(path, "rev-parse", "HEAD"))
    return shas


if __name__ == "__main__":
    import sys, tempfile, hashlib
    d = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp()
    print(build(d))
    for rel, t in {**FILES_C1, **FILES_C2}.items():
        print(rel, hashlib.sha256(t.encode()).hexdigest())
