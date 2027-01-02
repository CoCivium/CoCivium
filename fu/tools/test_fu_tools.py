import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_tools as T


def test_missing_silent_and_answering_are_three_different_things(monkeypatch):
    assert T.ask("no-such-program-here", []) is None and "Python" in T.ask(Path(sys.executable).name, ["--version"])
    assert T.ask(Path(sys.executable).name, ["-c", "raise SystemExit(3)"]) is False


def test_a_chain_names_its_missing_link():
    got = {n: "x" for c in T.CHAINS.values() for n in c}; got["blender"] = None; p = T.page(got, ["qwen3:14b"])
    assert "**A cute thing to print:** missing blender" in p and "**A film:** ready" in p and "| blender | tidies and draws 3D shapes | not here |" in p


def test_embedding_models_are_not_another_opinion(monkeypatch):
    monkeypatch.setattr(T, "models", lambda: ["qwen3:14b", "qwen3-embedding:4b", "gemma3:12b"]); monkeypatch.setattr(T, "ask", lambda *a: None); assert T.look()[0]["three families of AI"] is None
