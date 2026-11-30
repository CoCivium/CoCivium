#!/usr/bin/env python3
"""CoWave+ bounded, source-bound DIVERSITY PROPOSALS, never execution.

Consumes the existing public frontier index. No session-provider access, no
scheduler, no send, no X2 observation, no cross-session auto-drain or mutation.
A repeated *control* is legitimate only with its own proof, not a novelty label.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import re

SCHEMA = "CoAll.WaveDiversityProposal.R0"
FRONT_SCHEMA = "cocivium.frontier-index.r0"
INDEX_PATH = "docs/Evolution/FRONTIER_EVIDENCE_INDEX_R0.json"
# Audience/method/media/horizon/falsifier profiles supplement existing front IDs;
# the public frontier index remains the only source of front status/next gates.
PROFILES = {
    "receiver-evidence": ("readback-challenge", "operator", "receipt-test", "immediate", "forged-ack", 7),
    "x2-coorb-ux": ("human-first-use", "newcomer", "orb-journey", "day", "stale-visible-state", 6),
    "runtime-recovery": ("fault-injection", "maintainer", "restart-trace", "week", "crash-after-commit", 7),
    "conav-coregroup": ("source-rebound", "remote-reader", "nested-map", "day", "silent-missed-front", 5),
    "comvp-colockstep": ("rollback-qualification", "builder", "release-diff", "week", "intermediate-regression", 6),
    "coprimath-gdside": ("null-hypothesis-test", "researcher", "causal-model", "month", "baseline-beats-future", 4),
    "costead-onboarding": ("accessibility-task", "novice", "guided-setup", "day", "unrecoverable-first-use", 5),
    "comap-megascroller": ("reader-comprehension", "independent-reader", "public-megascroller", "day", "lost-navigation-context", 5),
    "colue-outreach": ("consent-route-test", "recipient", "mail-draft-review", "week", "cross-mailbox-send", 5),
    "colensmedia-lineage": ("media-provenance-audit", "access-reader", "media-graph", "month", "private-source-leak", 4),
    "cobrowser-cocarry": ("session-rebind", "session-owner", "browser-recovery", "immediate", "unsent-text-loss", 6),
}
AXES = ("method", "audience", "substrate", "horizon", "counterexample")
NONCLAIMS = (
    "WAVE_PROPOSAL_NE_EXECUTION", "ROTATION_NE_PARALLEL_SESSION_COORDINATION",
    "PUBLIC_FRONT_INDEX_NE_COMPLETE_HISTORY", "SOURCE_GIT_NE_RECEIVER_READPROOF",
    "NOVELTY_NE_VALUE", "REPLAY_FOR_CONTROLS_REMAINS_ALLOWED",
    "GDSIDE_NE_AUTHORITY", "NO_24H_OR_X2_RUNTIME_PROOF",
    "COPRE_ECHO_NE_PUBLICATION_AUTHORITY", "ONE_PROPOSAL_NE_ONE_RUNNING_ACTUATOR",
)


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(obj):
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def utc(value):
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("HOLD_OBSERVATION_TIME")
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("HOLD_OBSERVATION_TIME") from exc
    if dt.tzinfo is None or dt.utcoffset() != timedelta(0):
        raise ValueError("HOLD_OBSERVATION_TIME")
    return dt.isoformat().replace("+00:00", "Z")


def axes_for(front):
    method, audience, substrate, horizon, counterexample, _ = PROFILES[front]
    return dict(zip(AXES, (method, audience, substrate, horizon, counterexample)))


def distance(a, b):
    """Meaningful change across method/receiver/media/horizon/falsifier, not wording."""
    return sum(a[k] != b[k] for k in AXES)


REENTRY_FIELDS = {
    "front_id", "prior_proposal_id", "prior_source_sha256",
    "current_source_sha256", "change_kind", "evidence_ref",
    "expected_information_gain", "counterexample",
}
HEXDIGEST = re.compile(r"^[a-f0-9]{64}$")
EVIDENCE_REF = re.compile(
    r"^(?:gitblob:[a-f0-9]{40}|sha256:[a-f0-9]{64}|"
    r"receipt:[A-Za-z0-9][A-Za-z0-9._:-]{3,120})$"
)


def _meaningful_gate(value):
    """Ignore only superficial case and spacing differences."""
    return " ".join(value.split()).casefold()


def qualify_reentries(current, source, prior, requests):
    """Allow re-evaluation proposals, never effects or self-approved truth.

    Exact snapshot and predecessor identity are checked locally; a supplied
    evidence reference remains an ASSERTED pointer, not a fetched/verified
    third-party receipt. The caller must separately audit its meaning.
    """
    if not isinstance(requests, (list, tuple)) or len(requests) > len(PROFILES):
        raise ValueError("HOLD_REENTRY_BUDGET")
    history = {}
    for row in prior:
        fid = row["front_id"]
        if "source_index_sha256" in row:
            oldhash = row["source_index_sha256"]
            if not isinstance(oldhash, str) or not HEXDIGEST.fullmatch(oldhash):
                raise ValueError("HOLD_PRIOR_SOURCE_IDENTITY")
            signature = digest({"front_id": fid, "axes": axes_for(fid)})
            expected = f"cowave:{fid}:{oldhash[:12]}:{signature[:12]}"
            if row.get("proposal_id") != expected:
                raise ValueError("HOLD_PRIOR_SOURCE_IDENTITY")
        history[fid] = row  # the last admissible proposal is the comparison base

    qualified = {}
    for req in requests:
        if not isinstance(req, dict) or set(req) != REENTRY_FIELDS:
            raise ValueError("HOLD_REENTRY_SCHEMA")
        fid = req["front_id"]
        if not isinstance(fid, str) or fid not in PROFILES or fid not in current:
            raise ValueError("HOLD_REENTRY_FRONT")
        if fid in qualified:
            raise ValueError("HOLD_DUPLICATE_REENTRY")
        old = history.get(fid)
        if old is None or not old.get("source_index_sha256"):
            raise ValueError("HOLD_REENTRY_HISTORY_UNBOUND")
        for field in ("prior_source_sha256", "current_source_sha256"):
            if (not isinstance(req[field], str)
                    or not HEXDIGEST.fullmatch(req[field])):
                raise ValueError("HOLD_REENTRY_SOURCE_IDENTITY")
        if (req["prior_proposal_id"] != old.get("proposal_id")
                or req["prior_source_sha256"] != old["source_index_sha256"]):
            raise ValueError("HOLD_REENTRY_HISTORY_BINDING")
        if (req["current_source_sha256"] != source
                or req["prior_source_sha256"] == source):
            raise ValueError("HOLD_REENTRY_CURRENTNESS")
        if any(p["front_id"] == fid and p.get("source_index_sha256") == source
               for p in prior):
            raise ValueError("HOLD_ALREADY_PROPOSED_THIS_SOURCE")
        evidence = req["evidence_ref"]
        if not isinstance(evidence, str) or not EVIDENCE_REF.fullmatch(evidence):
            raise ValueError("HOLD_REENTRY_EVIDENCE_REF")
        for field in ("expected_information_gain", "counterexample"):
            claim = req[field]
            if not isinstance(claim, str) or not 12 <= len(claim.strip()) <= 256:
                raise ValueError("HOLD_REENTRY_FITNESS_CLAIM")
        kind = req["change_kind"]
        updated = current[fid]
        if updated["status"] == "released":
            raise ValueError("HOLD_RELEASED_FRONT")
        if kind == "STATUS_CHANGED":
            changed = old["source_status"] != updated["status"]
        elif kind == "NEXT_GATE_CHANGED":
            changed = (_meaningful_gate(old["next_gate"])
                       != _meaningful_gate(updated["next_gate"]))
        elif kind == "SOURCE_PIN_CHANGED":
            oldpin = old.get("front_source_blob_sha1")
            envelope = updated.get("wave_profile")
            newpin = (envelope.get("source_blob_sha1")
                      if isinstance(envelope, dict) else None)
            changed = (isinstance(oldpin, str) and isinstance(newpin, str)
                       and re.fullmatch(r"[a-f0-9]{40}", oldpin)
                       and re.fullmatch(r"[a-f0-9]{40}", newpin)
                       and oldpin != newpin)
            if changed and req["evidence_ref"] != "gitblob:" + newpin:
                raise ValueError("HOLD_REENTRY_PIN_EVIDENCE_MISMATCH")
        else:
            raise ValueError("HOLD_REENTRY_CHANGE_KIND")
        if not changed:
            raise ValueError("HOLD_REENTRY_NO_MATERIAL_DELTA")
        qualified[fid] = req
    return qualified


def choose(index, observed_at_utc, *, limit=4, prior=(), reentry_requests=()):
    stamp = utc(observed_at_utc)
    if type(limit) is not int or not 1 <= limit <= len(PROFILES):
        raise ValueError("HOLD_WAVE_LIMIT")
    if not isinstance(index, dict) or index.get("schema") != FRONT_SCHEMA:
        raise ValueError("HOLD_SOURCE_FRONT_INDEX")
    fronts = index.get("fronts")
    if not isinstance(fronts, list) or not 1 <= len(fronts) <= 256:
        raise ValueError("HOLD_SOURCE_FRONT_SET")
    if not isinstance(prior, (tuple, list)) or len(prior) > 128:
        raise ValueError("HOLD_PRIOR_WAVE_HISTORY")
    current = {}
    for front in fronts:
        if not isinstance(front, dict) or not isinstance(front.get("id"), str):
            raise ValueError("HOLD_FRONT_ID")
        fid = front["id"]
        if fid in current:
            raise ValueError("HOLD_DUPLICATE_FRONT")
        if not isinstance(front.get("next_gate"), str) or not front["next_gate"].strip():
            raise ValueError("HOLD_UNQUALIFIED_NEXT_GATE")
        if front.get("status") not in {"proposed", "source_committed", "tests_executed", "independently_observed", "released"}:
            raise ValueError("HOLD_UNTYPED_FRONT_STATUS")
        current[fid] = front
    previous = []
    for row in prior:
        if not isinstance(row, dict) or row.get("front_id") not in PROFILES:
            raise ValueError("HOLD_PRIOR_WAVE_ID")
        if row.get("axes") != axes_for(row["front_id"]):
            raise ValueError("HOLD_UNBOUND_WAVE_AXES")
        if row.get("state") == "RECEIVER_EFFECT_VERIFIED":
            raise ValueError("HOLD_EXTERNAL_READPROOF_UNSUPPORTED")
        if row.get("state") != "PROPOSED_ONLY":
            raise ValueError("HOLD_UNTYPED_WAVE_STATE")
        previous.append(row)
    source = digest(index)
    reentries = qualify_reentries(current, source, previous, reentry_requests)
    remaining = {fid for fid in current if fid in PROFILES and current[fid]["status"] != "released"}
    proposals = []
    while len(proposals) < limit and remaining:
        candidates = []
        for fid in remaining:
            candidate_axes = axes_for(fid)
            if any(p["front_id"] == fid for p in previous) and fid not in reentries:
                continue  # no silent replay; a sourced re-entry must be explicit
            most_recent = (previous + proposals)[-2:]
            nearest = min((distance(candidate_axes, p["axes"]) for p in most_recent), default=5)
            if nearest < 3 and fid not in reentries:
                continue  # source-qualified control replay is NOT novelty
            priority = PROFILES[fid][5]
            candidates.append((nearest, priority, fid))
        if not candidates:
            break
        _, _, chosen = sorted(candidates, key=lambda c: (-c[0], -c[1], c[2]))[0]
        remaining.remove(chosen)
        f = current[chosen]
        profile = axes_for(chosen)
        signature = digest({"front_id": chosen, "axes": profile})
        reentry = reentries.get(chosen)
        proposals.append({
            "front_id": chosen, "state": "PROPOSED_ONLY", "axes": profile,
            "semantic_fingerprint_sha256": signature,
            "proposal_id": f"cowave:{chosen}:{source[:12]}:{signature[:12]}",
            "source_index_sha256": source,
            "front_source_blob_sha1": (
                f.get("wave_profile", {}).get("source_blob_sha1")
                if isinstance(f.get("wave_profile"), dict) else None),
            "source_status": f["status"], "next_gate": f["next_gate"],
            "reentry_from_proposal_id": reentry["prior_proposal_id"] if reentry else None,
            "reentry_change_kind": reentry["change_kind"] if reentry else None,
            "reentry_evidence_ref_asserted": reentry["evidence_ref"] if reentry else None,
            "reentry_information_gain_hypothesis": (
                reentry["expected_information_gain"] if reentry else None),
            "reentry_counterexample": reentry["counterexample"] if reentry else None,
            "independent_readproof": None, "external_effect": "NONE",
            "collision_domain": chosen,
            "next_step": "OBSERVE_OR_CHALLENGE_ONLY_UNTIL_AUTHORIZED",
        })
    return {
        "schema": SCHEMA,
        "source_index": INDEX_PATH, "source_sha256": source,
        "as_of_declared_utc": stamp,
        "state": "PROPOSED_ONLY" if proposals else "HOLD_NO_ADMISSIBLE_DISTINCT_WAVE",
        "proposals": proposals,
        "reentry_request_count": len(reentry_requests),
        "reentry_proposals": sorted(
            p["front_id"] for p in proposals if p["reentry_from_proposal_id"]),
        "held_fronts": sorted(set(current) - {p["front_id"] for p in proposals}),
        "unknown_profile_fronts": sorted(set(current) - set(PROFILES)),
        "single_actuator_elected": False, "receivers_acknowledged": 0,
        "effects_performed": 0, "sessions_drained": 0,
        "next_wake": "ON_VERIFIED_SOURCE_OR_RECEIVER_DELTA",
        "nonclaims": list(NONCLAIMS),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=Path, required=True)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--prior", type=Path,
                        help="Existing typed CoWave result JSON; source-only history")
    parser.add_argument("--reentry-requests", type=Path,
                        help="Explicit bounded re-entry request JSON list; never sends")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    prior = ()
    if args.prior is not None:
        prior_doc = json.loads(args.prior.read_text(encoding="utf-8"))
        if (not isinstance(prior_doc, dict)
                or prior_doc.get("schema") != SCHEMA
                or not isinstance(prior_doc.get("proposals"), list)):
            raise ValueError("HOLD_PRIOR_PLAN_SCHEMA")
        prior = prior_doc["proposals"]
    requests = ()
    if args.reentry_requests is not None:
        requests = json.loads(args.reentry_requests.read_text(encoding="utf-8"))
    result = choose(json.loads(args.index.read_text(encoding="utf-8")),
                    args.as_of, limit=args.limit, prior=prior,
                    reentry_requests=requests)
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream: stream.write(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
