import json, subprocess, sys
from pathlib import Path
H = Path(__file__).parent; sys.path.insert(0, str(H)); import make


def test_the_noise_is_the_same_every_time_and_everybody_got_all_of_it():
    N = make.noise(); assert len(set(N)) == 48 and N == make.noise()
    for c in make.CHATS: assert sorted(make.order(c)[0]) == sorted(N) and make.order(c)[0] != N
    A = json.loads((H / "answers_2027-01-02.json").read_text()); assert set(A) == set(make.CHATS) and all(set(A[c]) == set(N) and set(A[c].values()) <= set(make.WORDS) for c in A)


def test_the_count(): assert "different AIs: 31.8%" in subprocess.run([sys.executable, str(H / "count.py"), str(H / "answers_2027-01-02.json")], capture_output=True, text=True).stdout


def test_the_home_test_uses_the_same_noise():
    import home; assert home.WORDS == make.WORDS and home.order("x-1") == make.order("x-1") and len(set(home.strings("digits"))) == 150 and home.word("I'd say: Music.") == "music" and home.word("hm") is None
