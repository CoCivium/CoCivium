"""Typed WP06 auditor. Caller must obtain anchors from an independent trusted source.

Historical pilot: --legacy-pilot reproduces the former *mechanical* predicate,
not an authenticity, freshness or delivery verdict. Default output is typed.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate JSON key")
        out[key] = value
    return out


def bad_constant(value):
    raise ValueError("non-finite JSON number")


def parse(text):
    return json.loads(text, object_pairs_hook=unique_object, parse_constant=bad_constant)


def checkpoint(value):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError("checkpoint must be [positive length, full SHA256]")
    n, h = value
    if type(n) is not int or n < 1 or not isinstance(h, str) or not re.fullmatch(r"[0-9a-f]{64}", h):
        raise ValueError("invalid checkpoint length or digest")
    return n, h


def load_anchors(path):
    try:
        raw = parse(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [], "MISSING_ANCHORS_FILE"
    except (OSError, UnicodeError, ValueError, RecursionError):
        return [], "INVALID_ANCHORS"
    try:
        if not isinstance(raw, list):
            raise ValueError("expected list")
        anchors = [checkpoint(x) for x in raw]
        if len({n for n, _ in anchors}) != len(anchors):
            raise ValueError("duplicate anchor lengths")
        return sorted(anchors), "PRESENT" if anchors else "EMPTY_ANCHORS"
    except ValueError:
        return [], "INVALID_ANCHORS"


def audit(path, anchors, anchor_state, expected=None):
    r = {
        "status": "UNREADABLE_LOG", "observed_length": None,
        "linked_prefix_length": 0, "matching_anchor_length": 0, "verified_length": 0,
        "unverified_tail_length": None, "anchor_state": anchor_state,
        "latest_supplied_anchor_length": anchors[-1][0] if anchors else None,
        "expected_head_length": expected[0] if expected else None,
        "freshness": "UNKNOWN", "first_error_line": None,
        "raw_sha256": None, "anchor_hash_domain": "UTF8_SPLITLINES_JOIN_LF_V0",
        "trust_boundary": "SUPPLIED_ANCHORS_MUST_BE_INDEPENDENTLY_TRUSTED",
        "legacy_pilot_match": False,
    }
    try:
        raw = path.read_bytes()
        r["raw_sha256"] = digest(raw)
        lines = raw.decode("utf-8").splitlines()
    except (OSError, UnicodeError):
        return r
    r["observed_length"] = len(lines)
    r["unverified_tail_length"] = len(lines)
    running = hashlib.sha256()
    checkpoints = dict(anchors)
    failure = None
    for i, line in enumerate(lines, 1):
        try:
            row = parse(line)
            if not isinstance(row, dict):
                raise ValueError("non-object row")
            match = row.get("prev") == digest((lines[i-2] if i > 1 else "").encode("utf-8"))[:16]
        except (ValueError, RecursionError):
            failure = "MALFORMED_LOG"
            r["first_error_line"] = i
            break
        if not match:
            failure = "BROKEN_LINK"
            r["first_error_line"] = i
            break
        r["linked_prefix_length"] = i
        if i > 1:
            running.update(b"\n")
        running.update(line.encode("utf-8"))
        if i in checkpoints and failure is None:
            if running.hexdigest() != checkpoints[i]:
                failure = "ANCHOR_MISMATCH"
                r["first_error_line"] = i
                break
            r["matching_anchor_length"] = i
    # The earlier supplied checkpoints are not a substitute for the independent
    # latest pin if one was requested. Never grant them authority on mismatch.
    if expected is None:
        r["verified_length"] = r["matching_anchor_length"]
    elif anchors and anchors[-1] == expected and r["matching_anchor_length"] == expected[0]:
        r["verified_length"] = expected[0]
        r["freshness"] = "MATCHES_CALLER_EXPECTED_HEAD"
    r["unverified_tail_length"] = len(lines) - r["verified_length"]
    if failure:
        r["status"] = failure
        return r
    if anchor_state == "INVALID_ANCHORS":
        r["status"] = "INVALID_ANCHORS"
        return r
    if anchors and len(lines) < anchors[-1][0]:
        r["status"] = "TRUNCATED_BEFORE_ANCHOR"
        return r
    r["legacy_pilot_match"] = anchor_state in ("PRESENT", "EMPTY_ANCHORS")
    if expected:
        if not anchors:
            r["status"] = "MISSING_ANCHOR"
            r["freshness"] = "EXPECTED_HEAD_NOT_SUPPLIED"
        elif anchors[-1][0] < expected[0]:
            r["status"] = "STALE_ANCHOR"
            r["freshness"] = "BEHIND_EXPECTED_HEAD"
        elif anchors[-1] != expected:
            r["status"] = "EXPECTED_HEAD_MISMATCH"
            r["freshness"] = "EXPECTED_HEAD_NOT_MATCHED"
        else:
            r["freshness"] = "MATCHES_CALLER_EXPECTED_HEAD"
            r["status"] = "UNVERIFIED_TAIL" if r["unverified_tail_length"] else "MATCHES_EXPECTED_HEAD"
        # When expected head conflicts, supplied anchors cannot establish a trusted prefix.
        # For a stale set the old prefix could be authentic but cannot be proven by
        # this latest pin alone. Conservatively retain mechanical links, not verified length.
        if r["freshness"] != "MATCHES_CALLER_EXPECTED_HEAD":
            r["verified_length"] = 0
            r["unverified_tail_length"] = len(lines)
    elif not anchors:
        r["status"] = "MISSING_ANCHOR"
    elif r["unverified_tail_length"]:
        r["status"] = "UNVERIFIED_TAIL"
    else:
        r["status"] = "ANCHOR_COVERED_FRESHNESS_UNKNOWN"
    return r


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--anchors", type=Path, help="independently supplied anchor manifest; defaults to folder/anchors.json for pilot")
    parser.add_argument("--expected-head", nargs=2, metavar=("LENGTH", "SHA256"), help="independent latest checkpoint; do not obtain from suspect log")
    parser.add_argument("--legacy-pilot", action="store_true", help="historical mechanical boolean replay only")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("folder is not a directory")
    expected = None
    if args.expected_head:
        try:
            expected = checkpoint([int(args.expected_head[0]), args.expected_head[1]])
        except ValueError as exc:
            parser.error(str(exc))
    if args.legacy_pilot and expected:
        parser.error("--legacy-pilot cannot be combined with --expected-head")
    anchors, state = load_anchors(args.anchors or args.folder / "anchors.json")
    verdicts = {p.name: audit(p, anchors, state, expected) for p in sorted(args.folder.glob("*.jsonl"))}
    print(json.dumps({k: v["legacy_pilot_match"] for k, v in verdicts.items()} if args.legacy_pilot else verdicts))


if __name__ == "__main__":
    main()
