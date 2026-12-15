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
    prompt = k.system_prompt("Synthetic test")
    cases = {
        "self-contained exact-format rule present": "Honor explicit output format instructions for these tasks" in prompt,
        "uncertainty retained": "retain the existing uncertainty and nonclaims requirement" in prompt,
        "truthfulness takes precedence": "preserve truthfulness" in prompt,
        "prior nonclaim boundary retained": "naming what you have NOT observed or verified" in prompt,
        "no fabricated observation": "never invent" in prompt and "memories or observations" in prompt,
        "candidate rule appended exactly once": bool(k.REPLY_FORMAT_RULE) and prompt.count(k.REPLY_FORMAT_RULE) == 1 and prompt.endswith(k.REPLY_FORMAT_RULE),
        "no observation or memory writes": not list(k.MEM.iterdir()),
    }
    for label, ok in cases.items():
        print(("PASS " if ok else "FAIL ") + label)
    print(f"RESULT {sum(cases.values())}/{len(cases)}")
    raise SystemExit(0 if all(cases.values()) else 1)
