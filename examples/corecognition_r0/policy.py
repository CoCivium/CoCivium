"""CoRecognition R0: deterministic, privacy-minimal shadow decision rule.

This function selects a response mode only. It neither writes memory nor
generates praise. Integrators must still ground wording in evidence and consent.
"""
from dataclasses import dataclass
from typing import Literal

Stage = Literal["first", "ongoing"]
Preference = Literal["normal", "quiet", "off"]
Evidence = Literal["verified", "user_supplied", "none"]
Mode = Literal["NONE", "FIRST_CONTACT_SPECIFIC", "NEW_MILESTONE_BRIEF", "REQUESTED_FACTUAL", "FACTUAL_CREDIT_ONLY"]


@dataclass(frozen=True)
class Context:
    stage: Stage
    preference: Preference = "normal"
    evidence: Evidence = "none"
    relevant: bool = False
    new_event: bool = False
    already_acknowledged: bool = False
    materiality: int = 0
    explicitly_requested: bool = False


@dataclass(frozen=True)
class Decision:
    mode: Mode
    max_sentences_of_recognition: int
    reason: str


def decide(c: Context) -> Decision:
    if c.stage not in {"first", "ongoing"}:
        raise ValueError("invalid contact stage")
    if c.preference not in {"normal", "quiet", "off"}:
        raise ValueError("invalid preference")
    if c.evidence not in {"verified", "user_supplied", "none"}:
        raise ValueError("invalid evidence class")
    if c.materiality not in {0, 1, 2, 3}:
        raise ValueError("materiality must be 0..3")

    if c.preference == "off":
        # Factual credit is not praise, but unsupported credit must not be invented.
        return Decision("FACTUAL_CREDIT_ONLY" if c.explicitly_requested and c.evidence != "none" else "NONE",
                        0, "recognition off; factual credit requires evidence")
    if c.explicitly_requested and c.evidence != "none":
        return Decision("REQUESTED_FACTUAL", 1, "direct, evidence-bound request")
    if c.preference == "quiet":
        return Decision("NONE", 0, "quiet preference; suppress unsolicited praise")
    if not c.relevant or c.evidence == "none":
        return Decision("NONE", 0, "unrelated or unsupported")
    if c.already_acknowledged:
        return Decision("NONE", 0, "already acknowledged; no repeat")
    # First introduction may refer to older work: it is the relationship
    # encounter that is new, not necessarily the credited achievement.
    if c.stage == "first":
        return Decision("FIRST_CONTACT_SPECIFIC", 1, "single grounded introduction")
    if not c.new_event:
        return Decision("NONE", 0, "known event; no repeat")
    if c.materiality == 3:
        return Decision("NEW_MILESTONE_BRIEF", 1, "new substantial, evidence-bound milestone")
    return Decision("NONE", 0, "ongoing work is more valuable than applause")
