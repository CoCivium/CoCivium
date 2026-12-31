import json, os, re, sys, tempfile, zipfile
sys.path.insert(0, os.path.dirname(__file__)); import cobook_doors as d
Q = json.load(open(os.path.join(os.path.dirname(__file__), "doors", "snap.json"), encoding="utf-8"))
def links(): return {i: [b[2] for b in bl if b[0] == "go"] for i, _, bl in d.pages(Q)}
def test_every_link_lands_and_none_points_back():
    L = links()
    for a, to in L.items():
        for b in to: assert b in L and a not in L[b]
def test_one_right_answer_each_and_all_roads_reach_the_end():
    L = links()
    for i in range(1, 5): assert L[f"q{i}"].count(f"q{i}yes") == 1
    for a in L:
        seen, todo = set(), [a]
        while todo: x = todo.pop(); seen.add(x); todo += [y for y in L[x] if y not in seen]
        assert "end" in seen
def test_book_has_no_scripts_and_every_file():
    p = os.path.join(tempfile.mkdtemp(), "x.epub"); d.epub(Q, p); z = zipfile.ZipFile(p); N = z.namelist()
    assert N[0] == "mimetype" and not any("<script" in z.read(n).decode("utf8", "ignore") for n in N if n.endswith("xhtml"))
    for n in N:
        if n.endswith("xhtml"):
            for h in re.findall(r'(?:href|src)="([^":]+)"', z.read(n).decode()): assert "b/" + h in N, h
def test_a_wrong_key_is_refused():
    bad = json.loads(json.dumps(Q)); bad["questions"][0]["right"] = 9
    try: d.pages(bad)
    except ValueError: return
    assert False


def test_the_walk_about_book():
    q = json.load(open(os.path.join(os.path.dirname(__file__), "doors", "play.json"), encoding="utf-8")); P = d.pages(q); L = {i: [b[2] for b in bl if b[0] == "go"] for i, _, bl in P}
    for a in L:
        for b in L[a]: assert b in L and a not in L[b], (a, b)
        assert L[a] or a == "way"                                        # only the last page is a stop
        seen, todo = set(), [a]
        while todo: x = todo.pop(); seen.add(x); todo += [y for y in L[x] if y not in seen]
        assert "way" in seen
    seen, todo = set(), ["start"]
    while todo: x = todo.pop(); seen.add(x); todo += [y for y in L[x] if y not in seen]
    assert seen == set(L)                                                # nothing is lost behind a wall
    p = os.path.join(tempfile.mkdtemp(), "y.epub"); d.epub(q, p); z = zipfile.ZipFile(p); N = z.namelist()
    for n in N:
        if n.endswith("xhtml"):
            for h in re.findall(r'(?:href|src)="([^":]+)"', z.read(n).decode()): assert "b/" + h in N, h
