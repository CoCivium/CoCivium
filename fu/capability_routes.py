"""FU capability routing: pure decisions, never a grant of permission or a retry loop.

A quota block belongs to a resource domain, not to a browser, device, or model name.
Only independently authorized, policy-compatible routes may be selected. A reset
estimate is a wake hint, not evidence of restored service.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import FrozenSet, Optional, Tuple

@dataclass(frozen=True)
class Route:
    name: str
    resource_domain: str
    state: str  # verified_ready | limited | unavailable | unknown
    capabilities: FrozenSet[str]
    authorized: bool = False
    data_allowed: bool = False
    evidence: Optional[str] = None
    wake_at: Optional[datetime] = None

@dataclass(frozen=True)
class Decision:
    state: str
    route: Optional[str]
    reason: str
    wake_at: Optional[datetime] = None

def select(required: FrozenSet[str], routes: Tuple[Route, ...],
           now: datetime, blocked_domains: FrozenSet[str] = frozenset()) -> Decision:
    """Order represents caller's preference. Evidence and domain IDs are caller-bound.
    No provider request is made here, and a reported reset never clears a block.
    """
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("timezone-aware time required")
    if not required:
        raise ValueError("required capabilities must be explicit")
    allowed_states = {"verified_ready", "limited", "unavailable", "unknown"}
    if any(not r.name or not r.resource_domain or r.state not in allowed_states
           or (r.wake_at is not None and (r.wake_at.tzinfo is None or r.wake_at.utcoffset() is None))
           for r in routes):
        raise ValueError("invalid route descriptor")
    if len({r.name for r in routes}) != len(routes):
        raise ValueError("duplicate route")
    blocked = blocked_domains | frozenset(r.resource_domain for r in routes if r.state == "limited")
    eligible = tuple(r for r in routes if r.authorized and r.data_allowed and required <= r.capabilities)
    for r in eligible:
        if r.resource_domain not in blocked and r.state == "verified_ready" and r.evidence and r.evidence.strip():
            return Decision("ready", r.name, "AUTHORIZED_INDEPENDENT_ROUTE_VERIFIED")
    wakes = [r.wake_at for r in routes if r.resource_domain in blocked
             and r.wake_at is not None and r.wake_at > now
             and any(e.resource_domain == r.resource_domain for e in eligible)]
    if wakes:
        return Decision("waiting", None, "RESOURCE_LIMIT_REQUIRES_FRESH_PROBE", min(wakes))
    if any(r.resource_domain in blocked for r in eligible):
        return Decision("waiting", None, "RESOURCE_LIMIT_REQUIRES_FRESH_PROBE")
    return Decision("waiting", None, "NO_VERIFIED_AUTHORIZED_COMPATIBLE_ROUTE")
