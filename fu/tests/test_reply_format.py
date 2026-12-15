"""R12 prompt contract: preserve evidence boundaries while allowing exact-format answers.

Run: python fu/tests/test_reply_format.py
Deterministic assembly checks only. This does not prove model compliance.
No listener, personal memory, external model or learning.
"""
import importlib.util
from pathlib import Path
import tempfile

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("fu_reply_format_under_test", root / "fu_kernel.py")
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

with tempfile.TemporaryDirectory(prefix="fu-reply-format-") as td:
    k.MEM = Path(td)
    k.archival_search = lambda text: []
    # _read intentionally initializes missing default files. Verify exactly that
    # initialization, then verify subsequent prompt assembly does not change them.
    prompt = k.system_prompt("Synthetic test")
    expected = {
        "persona.md": k.DEFAULT_PERSONA,
        "human.md": k.DEFAULT_HUMAN,
        "world.md": "(no heartbeat yet)",
    }
    def snapshot():
        return {p.name: p.read_bytes() for p in k.MEM.iterdir() if p.is_file()}
    first = snapshot()
    first_text = {p.name: p.read_text(encoding="utf-8") for p in k.MEM.iterdir() if p.is_file()}
    second_prompt = k.system_prompt("Synthetic test")
    cases = {
        "self-contained exact-format rule present": "Honor explicit output format instructions for these tasks" in prompt,
        "uncertainty retained": "retain the existing uncertainty and nonclaims requirement" in prompt,
        "truthfulness takes precedence": "preserve truthfulness" in prompt,
        "prior nonclaim boundary retained": "naming what you have NOT observed or verified" in prompt,
        "no fabricated observation": "never invent" in prompt and "memories or observations" in prompt,
        "candidate rule appended exactly once": bool(k.REPLY_FORMAT_RULE) and prompt.count(k.REPLY_FORMAT_RULE) == 1 and prompt.endswith(k.REPLY_FORMAT_RULE),
        "only expected default initialization": first_text == expected,
        "subsequent assembly leaves memory unchanged": snapshot() == first and second_prompt == prompt,
    }
    for label, ok in cases.items():
        print(("PASS " if ok else "FAIL ") + label)
    print(f"RESULT {sum(cases.values())}/{len(cases)}")
    raise SystemExit(0 if all(cases.values()) else 1)
