"""W04 domain inventory tests. Run: python3 -m pytest docs/CoSites/domains-w04/test_w04.py  (or python3 test_w04.py)"""
import csv
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
INV = json.loads((HERE / "inventory.json").read_text())
ROWS = INV["domains"]
ENUM = {"PRIMARY", "INDEPENDENT", "REDIRECT", "RESERVED", "HOLD"}
MP_COMMIT = "090c532627cd014e6c41355ddd70b90a56cc03ff"
FIELDS = ["domain", "registrar_evidence", "dns_authority", "cloudflare_zone", "repository", "hosting",
          "intended_destination", "classification", "public_status", "expiry_risk", "evidence", "next_action"]

# Pinned copy of the [MP.CGT.0735] table domains at MP_COMMIT (blob 88d402f6...).
MP_DOMAINS = """ballardassociates.com beaxa.com beaxa.org blabex.com blabex.org civium.cc cocivia.org
cocivium.com cocivium.net cocivium.org cogbx.com cogbx.net cogbx.org cogibber.com cogibber.net cogibber.org
copolitic.com copolitic.org coscendence.com coscendence.org entment.com entment.org godspawn.com godspawn.org
groupbuild.com groupbuild.org inseed.com opename.com opename.org rickpublic.com startupsboard.com whyhead.com
wihead.com""".split()


def _cited(row, needle):
    return any(needle in e for e in row["evidence"])


def test_fields_present():
    for r in ROWS:
        assert list(r.keys()) == FIELDS, r["domain"]
        assert isinstance(r["evidence"], list) and r["evidence"], r["domain"]


def test_classification_enum():
    for r in ROWS:
        assert r["classification"] in ENUM, (r["domain"], r["classification"])


POINTER = re.compile(r"^(github:\S+@[0-9a-f]{7,40}|steward_report:\S+|directive:\S+|x2:\S+|registrar_export:\S+|dns_probe:\S+|webfetch:https://\S+@\d{4}-\d{2}-\d{2})")
FIELD_TAGS = {"registrar_evidence": "[registrar] ", "dns_authority": "[dns] "}


def test_no_unbacked_registrar_or_dns():
    """A non-'unknown' value needs an evidence entry explicitly tagged for that field
    and followed by a resolvable pointer. Untagged mentions (including negations such as
    'registrar not named') never qualify; R1 keyword matching was fooled by exactly that."""
    for r in ROWS:
        for key, tag in FIELD_TAGS.items():
            if r[key] == "unknown":
                continue
            ok = [e for e in r["evidence"] if e.startswith(tag) and POINTER.match(e[len(tag):])]
            assert ok, (r["domain"], key, r[key])


def test_all_masterplan_domains_present():
    assert len(MP_DOMAINS) == 33
    names = [r["domain"] for r in ROWS]
    assert len(names) == len(set(names)), "duplicate domain rows"
    missing = set(MP_DOMAINS) - set(names)
    assert not missing, missing
    for d in MP_DOMAINS:
        row = next(r for r in ROWS if r["domain"] == d)
        assert _cited(row, MP_COMMIT), d


def test_pinned_list_matches_masterplan_if_available():
    try:
        text = subprocess.run(["git", "show", f"{MP_COMMIT}:plans/MasterPlan.md"], cwd=HERE,
                              capture_output=True, text=True, check=True).stdout
    except Exception:
        return  # commit not present locally; pinned list stands
    sec = text[text.index("## [MP.CGT.0735]"):text.index("### [MP.CGT.0738]")]
    found = re.findall(r"^\| ([a-z0-9-]+\.[a-z]+) \|", sec, re.M)
    assert sorted(found) == sorted(MP_DOMAINS)


def test_count_gap_stated():
    g = INV["count_gap"]
    assert g["reported_godaddy"] == 40 and g["transcription_count"] == 40
    assert g["named_total"] == len(ROWS)
    n = len(g["in_both"]) + len(g["spelling_conflicts"]) + len(g["transcription_only"])
    assert n == g["transcription_count"], n
    assert g["unnamed_gap"] == g["reported_godaddy"] - n
    assert "40" in g["statement"] and "unverified" in g["statement"]


TR_PREFIX = "github:CoCivium/CoCivium@d32b34a928df0ed2ec7a568c82878132a9a3a82d:"


def test_transcription_reconciliation():
    g = INV["count_gap"]; names = {r["domain"] for r in ROWS}
    tr = set(g["in_both"]) | {p["transcription"] for p in g["spelling_conflicts"]} | set(g["transcription_only"])
    assert len(tr) == 40 and tr <= names
    assert set(g["in_both"]) <= set(MP_DOMAINS)
    assert not (set(g["transcription_only"]) & set(MP_DOMAINS))
    for p in g["spelling_conflicts"]:
        assert p["masterplan"] in MP_DOMAINS and p["transcription"] not in MP_DOMAINS
        row = next(r for r in ROWS if r["domain"] == p["transcription"])
        assert row["classification"] == "HOLD" and p["masterplan"] in row["intended_destination"]
        assert any(p["transcription"] in c and p["masterplan"] in c for c in INV["collisions"])
    for d in g["transcription_only"]:
        if d != "coall.org":
            assert next(r for r in ROWS if r["domain"] == d)["classification"] == "HOLD", d
    for r in ROWS:
        assert any(e.startswith(TR_PREFIX) for e in r["evidence"]), r["domain"]


def test_repository_and_hosting_claims_cited():
    for r in ROWS:
        if not r["repository"].startswith("unknown"):
            repo = r["repository"].split(" ")[0]
            assert _cited(r, f"github:{repo}@"), (r["domain"], repo)
        if not r["hosting"].startswith("unknown") or r["expiry_risk"] != "unknown":
            raise AssertionError(f"{r['domain']}: live-state claim without observation")
        if r["public_status"] != "unknown":
            tagged = [e for e in r["evidence"] if e.startswith("[public] ") and POINTER.match(e[9:])]
            assert tagged, (r["domain"], "public_status without [public]-tagged pointer")
            own = any(e.startswith("[public] webfetch:") for e in r["evidence"])
            assert ("observed by W04 via WebFetch" in r["public_status"]) if own else ("not observed by W04" in r["public_status"]), r["domain"]
            if own:
                assert "not a release receipt" in r["public_status"], r["domain"]


def test_no_delegation_overclaim():
    for r in ROWS:
        assert "implies delegated" not in r["dns_authority"], r["domain"]
        if r["dns_authority"] != "unknown":
            assert "unverified" in r["dns_authority"], r["domain"]


def test_flagships_and_primary_present():
    by = {r["domain"]: r for r in ROWS}
    for d in ("cocivium.org", "inseed.com", "copolitic.org", "coall.org"):
        assert d in by, d
    assert [r["domain"] for r in ROWS if r["classification"] == "PRIMARY"] == ["coall.org"]
    assert any("coall.org" in c for c in INV["collisions"])


def test_revision_metadata():
    assert INV["revision"] == "R4" and INV["as_of_utc"].endswith("Z")
    assert INV["competing_artifacts_checked"]


def test_hold_inputs_not_claimed():
    for h in INV["sources"]["hold_inputs"]:
        assert h["status"].startswith("HOLD")


def test_csv_matches_json():
    with open(HERE / "inventory.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["domain"] for r in rows] == [r["domain"] for r in ROWS]
    for c, j in zip(rows, ROWS):
        assert list(c.keys()) == FIELDS
        for k in FIELDS:
            assert c[k] == (" | ".join(j[k]) if k == "evidence" else j[k]), (j["domain"], k)


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print("PASS", fn.__name__)
    print(f"{len(fns)} passed")
