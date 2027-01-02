import json, random, shutil, subprocess, sys, tempfile, threading, urllib.request
from pathlib import Path
import pytest
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE)); import news, wall as W
TEXT = "I want a wall where all of us can write together, and where nobody has to ask first. " * 3


def many(n): return {"strokes": [{"id": f"s{i:05}", "text": TEXT, "t": 1000 + i} for i in range(n)], "marks": [{"id": f"m{i:05}", "stroke": f"s{i:05}", "who": "FU", "text": f"note {i}", "t": 1} for i in range(n)]}


def test_one_change_in_five_thousand_is_a_small_answer():
    w = W.Wall(tempfile.mkdtemp(), lambda *a: {}); w.d = many(5000); s = W.serve(w, 8795); threading.Thread(target=s.serve_forever, daemon=True).start()
    def get(since=""): return urllib.request.urlopen("http://127.0.0.1:8795/state" + since).read()
    try:
        whole = get(); v = json.loads(whole)["v"]; still = get("?since=" + v); w.write("s02500", TEXT + "And more."); one = get("?since=" + v); old = json.loads(get())
    finally: s.shutdown(); s.server_close()
    assert len(whole) > 1_000_000 and len(still) < 5_000 and len(one) < 50_000, (len(whole), len(still), len(one))
    j = json.loads(one); assert json.loads(still)["news"] == [] and "strokes" not in j and [(q["s"]["id"], len(q["marks"])) for q in j["news"]] == [("s02500", 1)] and j["news"][0]["s"]["text"].endswith("And more.")
    assert len(old["strokes"]) == len(old["marks"]) == 5000          # a page or a small program that knows nothing of this still gets everything


def test_every_kind_of_change_is_seen():
    d = many(3); N = news.News(); v = N.look(d, {})["v"]
    def told(near={}):
        nonlocal v
        j = N.look(d, near, v); v = j["v"]; return [q["s"]["id"] for q in j["news"]] if "news" in j else "everything"
    assert told() == []
    d["strokes"][1]["go"] = True; assert told() == ["s00001"]                                    # changed in place, and nobody said so
    d["marks"].pop(0); assert told() == ["s00000"]                                               # rubbed out
    assert told({"s00002": {"page": "x"}}) == ["s00002"] and told() == ["s00002"]                 # an old page came, and went
    d["strokes"].insert(1, {"id": "new", "text": "hello", "t": 1}); j = N.look(d, {}, v); assert j["news"][0]["after"] == "s00000"; assert told() == ["new"]
    d["strokes"].pop(0); assert told() == "everything" and told() == []                            # one taken away
    d["strokes"].reverse(); assert told() == "everything"


def test_a_strange_or_older_version_gets_everything():
    d = many(2); N = news.News(); v = N.look(d, {})["v"]; name = v.split("-")[0]
    for s in ("", "x", "-", name, name + "-", name + "-99", name + "--1", "other-1", name + "-²"): assert "strokes" in N.look(d, {}, s), s
    assert "strokes" in news.News().look(d, {}, v)          # the wall was started again


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_the_page_ends_up_with_the_same_wall(tmp_path):
    """Three hundred random changes. After each answer, what the page has put together must equal the real wall."""
    R = random.Random(7); d = many(6); N = news.News(); near = {}; v = ""; L = []; c = 0
    for step in range(300):
        for _ in range(R.randint(0, 3)):
            k = R.randint(0, 6); c += 1; x = R.choice(d["strokes"]); i = x["id"]
            if k == 0: d["strokes"].insert(R.randint(0, len(d["strokes"])), {"id": f"n{c}", "text": str(c), "t": c})
            elif k == 1: x["text"] = f"changed {c}"
            elif k == 2: d["marks"].append({"id": f"k{c}", "stroke": i, "who": "FU", "text": str(c), "t": c})
            elif k == 3 and d["marks"]: d["marks"].remove(R.choice(d["marks"]))
            elif k == 4: near[i] = {"page": str(c)}
            elif k == 5: near.pop(i, None)
            elif k == 6 and R.random() < .1 and len(d["strokes"]) > 3: d["strokes"].remove(x); d["marks"] = [m for m in d["marks"] if m["stroke"] != i]; near.pop(i, None)
        j = N.look(d, near, v); last, v = v, j["v"]; L.append(json.loads(json.dumps({"j": j, "want": {"strokes": d["strokes"], "near": near, "marks": {s["id"]: [m for m in d["marks"] if m["stroke"] == s["id"]] for s in d["strokes"]}}})))
    assert sum("news" in x["j"] for x in L) > 200
    (tmp_path / "L.json").write_text(json.dumps(L)); (tmp_path / "t.js").write_text((HERE / "cloud.js").read_text(encoding="utf-8") + """
const L=JSON.parse(require("fs").readFileSync(process.argv[2],"utf8")),A=require("assert"),n=CoNews();let old=null;
for(const{j,want}of L){const late=old&&old.news?structuredClone(old):null,S=n.take(structuredClone(j));if(late&&old.v!==j.v)n.take(late);
 A.deepStrictEqual(S.strokes,want.strokes);A.deepStrictEqual(S.near,want.near);for(const s of want.strokes)A.deepStrictEqual(S.marks.filter(m=>m.stroke===s.id),want.marks[s.id]);old=j}
console.log("same")""", encoding="utf-8")
    r = subprocess.run(["node", str(tmp_path / "t.js"), str(tmp_path / "L.json")], capture_output=True, text=True); assert r.stdout.strip() == "same", r.stderr[-1500:]
