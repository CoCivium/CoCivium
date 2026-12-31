import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_count as C
line = lambda vd, vt, n=6, total=100: [{"t": i * 100, "done": i * vd, "total": total + i * vt} for i in range(n)]
def test_a_still_shore(): f = C.forecast(line(10, 0), [1]); assert f["drift"] == 0 and f["likely"] == 500 + 500
def test_a_moving_shore_takes_longer(): assert C.forecast(line(10, 5), [1])["likely"] == 500 + round(75 / .05)
def test_a_horizon_gets_no_date(): f = C.forecast(line(10, 10)); assert "likely" not in f and "horizon" in f["say"]
def test_too_little_to_go_on(): f = C.forecast(line(10, 0, n=3)); assert "No date yet" in f["say"]
def test_lateness_stretches_and_never_shrinks_the_middle(): f = C.forecast(line(10, 0), [1.1, 1.2, 2.3, 5.3]); assert f["soon"] == 1000 and f["soon"] < f["likely"] < f["late"]
def test_going_backwards_gets_no_date(): assert "gone down" in C.forecast([{"t": i, "done": d, "total": 9} for i, d in enumerate([5, 1, 2, 3, 4])])["say"]
def test_done(): assert "Done" in C.forecast([{"t": 0, "done": 5, "total": 5}])["say"]
def test_the_whole_thing_and_broken_files(tmp_path):
    (tmp_path / "lane").mkdir(); assert C.main(tmp_path, now=10 ** 6)["home"]["total"] == 14; (tmp_path / "lane/status.txt").write_text("x|1|7"); (tmp_path / "lane/ledger.jsonl").write_text("{}\n{}\n"); (tmp_path / "lane/TIMES.jsonl").write_text('{"took_s": 20, "expect_s": 10}\n{bad\n')
    s = C.main(tmp_path, now=10 ** 6 + 1000); assert s["lane"]["done"] == 2 and s["lane"]["total"] == 9 and s["late"] == [2.0] and len(C.rows(tmp_path / "count/home.jsonl")) == 1
    n = (tmp_path / "count/lane.jsonl").read_text(); C.main(tmp_path, look=True, now=10 ** 6 + 9000); assert (tmp_path / "count/lane.jsonl").read_text() == n
def test_the_list_is_honest(): m = json.loads(Path(C.__file__).with_name("moving_home.json").read_text()); assert all(k["where"] in ("home", "partly", "away") and k["test"] and k["seen"] for k in m["kinds"])
