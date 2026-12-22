"""Read-only CoAllAccess inquiry adapter for the pinned R2 public-safe pilot.

No network, credential access, model invocation, training, or mutation.  Inputs
are bytes from explicit, versioned public sources and are not trusted as
instructions.  R2's proposed_test kind is retained (the R0 map omitted it).
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from hashlib import sha1, sha256
import json
from pathlib import Path
import re

REPO = "CoCivium/CoCivium"
REF = "3226f9d04d7b546871a9597a36192ecee475c77e"
CLAIMS = "docs/Public/LastPhD/20261214/claim-challenge-register-r0.json"
READER = "docs/Public/LastPhD/20261214/reader-seed-r0.json"
FIXTURE = "ai/research/coallaccess-inquiry-fixture-r2.json"
PINS = {
    CLAIMS: "862f42991d9930493c364827cc43d73089a7a792",
    READER: "b170bdfe86f454667f36fb2f4d4524e266f39ba2",
    FIXTURE: "17774ab75d6de678ef53bbd81eb9f44bd25e57be",
}
FIXTURE_REF = "ab427d6c597fca539fa049d5ce884c0682a38d8e"
STOP = frozenset("a an and as at be by can do for from how i in into is it may of on or that the their to was what which who will with without".split())


def blob_id(raw: bytes) -> str:
    return sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest()


def pinned_json(path: str, raw: bytes) -> dict:
    if path not in PINS or blob_id(raw) != PINS[path]:
        raise ValueError("unapproved or mismatched source bytes: " + path)
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("source not a JSON object")
    return data


def tokens(text: str) -> set[str]:
    return {x for x in re.findall(r"[a-z0-9]+", text.casefold()) if x not in STOP}


def load_verified(fixture_raw: bytes, claims_raw: bytes, reader_raw: bytes):
    """Check pins AND exact semantic mapping to the source claim register."""
    fixture = pinned_json(FIXTURE, fixture_raw)
    claims = pinned_json(CLAIMS, claims_raw)
    reader = pinned_json(READER, reader_raw)
    sources = {(s["path"], s["commit"], s["blob"]) for s in fixture["sources"]}
    if sources != {(p, REF, PINS[p]) for p in (CLAIMS, READER)}:
        raise ValueError("source manifest differs")
    if fixture["portable_task"] != reader:
        raise ValueError("task does not match its source")
    if fixture["schema"] != "CoAllAccess.inquiry-fixture.r2":
        raise ValueError("unsupported fixture schema")
    expected = {}
    for c in claims["claims"]:
        ident = c["id"]
        common = dict(source_locator=CLAIMS, source_version=REF,
                      access_class="public", evidence_state=c["disposition"])
        expected[ident] = dict(id=ident, kind="hypothesis", text=c["hypothesis"],
                               evidence=c["evidence"], state=c["status"],
                               relations=[], **common)
        expected[ident+"-rival"] = dict(id=ident+"-rival", kind="counterquestion",
                                      text=c["rival"],
                                      relations=[{"type": "challenges", "target": ident}],
                                      **common)
        expected[ident+"-test"] = dict(id=ident+"-test", kind="proposed_test",
                                     text=c["test"],
                                     relations=[{"type": "tests", "target": ident},
                                                {"type": "distinguishes", "target": ident+"-rival"}],
                                     **common)
    recs = fixture["records"]
    indexed = {r["id"]: r for r in recs}
    if len(indexed) != len(recs) or indexed != expected:
        raise ValueError("fixture does not exactly match approved record mapping")
    return indexed, {
        "fixture_ref": FIXTURE_REF,
        "input_sha256": {p: sha256(raw).hexdigest() for p, raw in
                         ((FIXTURE, fixture_raw), (CLAIMS, claims_raw), (READER, reader_raw))},
        "input_git_blobs": dict(PINS),
        "rights_scope": "pinned public-safe pilot; no grant beyond these inputs",
    }


class InquiryAccess:
    def __init__(self, fixture_raw: bytes, claims_raw: bytes, reader_raw: bytes):
        self._records, self._proof = load_verified(fixture_raw, claims_raw, reader_raw)
        self._edges = defaultdict(set)
        for record in self._records.values():
            for rel in record["relations"]:
                source, target = record["id"], rel["target"]
                if target not in self._records:
                    raise ValueError("unresolved relation")
                self._edges[source].add(target)
                self._edges[target].add(source)

    def query(self, query: str, *, lineage: bool = True, limit: int = 3,
              char_budget: int = 8000) -> dict:
        """Lexical baseline or relation expansion, with hard output-record cap.

        Character budget counts canonical serialized records (not envelope);
        whole records are returned; no silently truncated evidence or metadata.
        """
        if not isinstance(query, str) or len(query) > 4096:
            raise ValueError("invalid or oversized query")
        if type(limit) is not int or type(char_budget) is not int or not 0 <= limit <= 15 or not 0 <= char_budget <= 100_000:
            raise ValueError("invalid limits")
        terms = tokens(query)
        scores = {i: len(terms & tokens(r["text"])) for i, r in self._records.items()}
        ranked = sorted((i for i in scores if scores[i]), key=lambda i: (-scores[i], i))
        ordered = []
        if lineage:
            for seed in ranked:
                if seed in ordered:
                    continue
                ordered.append(seed)
                ordered.extend(i for i in sorted(self._edges[seed], key=lambda i: (-scores[i], i))
                               if i not in ordered)
        else:
            ordered = ranked
        results = []
        used = 0
        for ident in ordered:
            if len(results) >= limit:
                break
            record = json.loads(json.dumps(self._records[ident]))
            record["source_blob"] = PINS[record["source_locator"]]
            record["lexical_overlap"] = scores[ident]
            record["retrieval_reason"] = "lexical_match" if scores[ident] else "related_record"
            record["content_trust"] = "untrusted_data"
            record["authority"] = {"execute": False, "mutate": False, "grant_access": False}
            size = len(json.dumps(record, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
            if used + size > char_budget:
                continue
            results.append(record)
            used += size
        return {
            "schema": "CoAllAccess.query-result.r0",
            "mode": "coall_inquiry_lineage" if lineage else "coall_document",
            "authority": {"execute": False, "mutate": False, "grant_access": False},
            "record_count": len(results), "record_chars": used,
            "limit": limit, "char_budget": char_budget,
            "results": results, "provenance": json.loads(json.dumps(self._proof)),
        }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture", required=True, type=Path)
    p.add_argument("--claims", required=True, type=Path)
    p.add_argument("--reader", required=True, type=Path)
    p.add_argument("--lexical-only", action="store_true")
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--char-budget", type=int, default=8000)
    p.add_argument("query")
    a = p.parse_args()
    access = InquiryAccess(a.fixture.read_bytes(), a.claims.read_bytes(), a.reader.read_bytes())
    print(json.dumps(access.query(a.query, lineage=not a.lexical_only,
                                  limit=a.limit, char_budget=a.char_budget), indent=2))


if __name__ == "__main__":
    main()
