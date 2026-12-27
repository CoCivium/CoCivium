"""Reserved model-envelope delimiters. Return only answer text, not model scratch.

A known Qwen3 response can omit the opening delimiter while still closing its
reasoning section. Treat the sole orphan closing delimiter as a boundary only
for the explicitly qualified family and a nonempty multiline prefix. Otherwise
reject ambiguity. Delimiters are reserved; literal-marker requests may fail.
"""
import re
from dataclasses import dataclass

MARK = re.compile(r"</?think\s*>", re.IGNORECASE)

class ModelResponseProtocolError(ValueError):
    pass

@dataclass(frozen=True)
class Answer:
    text: str
    state: str

def normalize_envelope(content: str, model: str) -> Answer:
    if not isinstance(content, str):
        raise ModelResponseProtocolError("NON_TEXT_MODEL_CONTENT")
    stripped = content.strip()
    matches = list(MARK.finditer(stripped))
    if not matches:
        if not stripped:
            raise ModelResponseProtocolError("EMPTY_MODEL_ANSWER")
        return Answer(stripped, "plain")
    tags = ["close" if m.group().startswith("</") else "open" for m in matches]
    if tags == ["open", "close"] and matches[0].start() == 0:
        state = "paired_envelope"
    elif (tags == ["close"] and model.split(":", 1)[0].lower() == "qwen3"
          and "\n" in stripped[:matches[0].start()]
          and bool(stripped[:matches[0].start()].strip())):
        state = "recovered_qwen3_orphan_close"
    else:
        raise ModelResponseProtocolError("AMBIGUOUS_MODEL_ENVELOPE")
    answer = stripped[matches[-1].end():].strip()
    if not answer:
        raise ModelResponseProtocolError("EMPTY_MODEL_ANSWER")
    return Answer(answer, state)

def normalize_model_content(content: str, model: str) -> str:
    return normalize_envelope(content, model).text
