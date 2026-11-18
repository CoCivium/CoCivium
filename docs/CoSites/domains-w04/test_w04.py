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


def test_no_unbacked_registrar_or_dns():
    for r in ROWS:
        for key in ("registrar_evidence", "dns_authority"):
            v = r[key]
            if v != "unknown":
                assert r["evidence"], (r["domain"], key)
                if key == "dns_authority" and v.startswith("cloudflare"):
                    assert _cited(r, "steward_report") or _cited(r, "github:"), r["domain"]
                else:
                    assert any(re.search(r"(github:|steward_report:|directive:|x2:)", e) for e in r["evidence"]), (r["domain"], key)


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
    assert g["reported_godaddy"] == 40
    assert g["named_total"] == len(ROWS)
    assert g["unnamed_gap"] == 40 - len(ROWS)
    assert "40" in g["statement"] and str(g["unnamed_gap"]) in g["statement"]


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
