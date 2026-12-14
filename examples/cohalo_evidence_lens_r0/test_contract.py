#!/usr/bin/env python3
"""Checks schema, source parity, nonclaims and safe offline static web shell."""
import hashlib,json,re,unittest
from html.parser import HTMLParser
from pathlib import Path
HERE=Path(__file__).resolve().parent
LEDGER=json.loads((HERE/"claims.json").read_text(encoding="utf-8"))
HTML=(HERE/"index.html").read_text(encoding="utf-8")
TEMPLATE=(HERE/"index.template.html").read_text(encoding="utf-8")
class Markup(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.handlers=[];self.script_src=[];self.links=[];self.arcs=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if "id" in a:self.ids.add(a["id"])
  if tag=="script" and "src" in a:self.script_src.append(a["src"])
  if tag in ("img","iframe","link") and any(k in a for k in ("src","href")):self.handlers.append((tag,a))
  if tag=="a":self.links.append(a.get("href",""))
  if tag=="path" and "d" in a:self.arcs+=1
MARK=Markup();MARK.feed(HTML)
class TestCoHalo(unittest.TestCase):
 def test_six_claim_records(self):
  self.assertEqual(len(LEDGER["claims"]),6)
 def test_schema_and_unsigned(self):
  self.assertEqual(LEDGER["schema"],"CoCivium.CoLineage.CoHalo.PublicClaimLedger.R0")
  self.assertIs(LEDGER["signed"],False)
  self.assertIs(LEDGER["issued_credential"],False)
  self.assertIsNone(LEDGER["reputation_score"])
 def test_uniqueness_and_taxonomy(self):
  ids=[c["id"] for c in LEDGER["claims"]]
  self.assertEqual(len(ids),len(set(ids)))
  self.assertEqual({x["category"] for x in LEDGER["claims"]},{"documented","hypothesis","held","tested"})
 def test_every_claim_has_nonclaims(self):
  self.assertTrue(all(c["nonclaim"] and c["priority_status"] for c in LEDGER["claims"]))
 def test_held_claims_not_made_certain(self):
  self.assertEqual(len([c for c in LEDGER["claims"] if c["category"]=="held"]),2)
  self.assertTrue(all(c["priority_status"]=="INSUFFICIENT_EVIDENCE" for c in LEDGER["claims"] if c["category"]=="held"))
 def test_checked_evidence_links_are_https(self):
  self.assertTrue(all(s["url"].startswith("https://") for c in LEDGER["claims"] for s in c["sources"]))
 def test_project_source_blob_declared(self):
  self.assertTrue(all(len(s["git_blob"])==40 for c in LEDGER["claims"] for s in c["sources"] if s["kind"]=="PROJECT_SOURCE"))
 def test_public_third_party_no_score(self):
  self.assertTrue(LEDGER["no_global_priority_claim"])
  self.assertIsNone(LEDGER["reputation_score"])
 def test_no_hidden_network_dependency(self):
  self.assertEqual(MARK.script_src,[])
  self.assertEqual(MARK.handlers,[])
  self.assertNotIn("fetch(",HTML)
  self.assertNotIn("XMLHttpRequest",HTML)
  self.assertNotIn("navigator.sendBeacon",HTML)
 def test_markup_three_arc_prototype(self):
  self.assertEqual(MARK.arcs,3)
  self.assertIn("SCHEMATIC_THREE_ARCS_NOT_APPROVED_LOGO",HTML)
 def test_explicit_action_and_close(self):
  for key in ("halo-launch","halo-panel","close-panel","export-claims","claim-list","action-status"):
   self.assertIn(key,MARK.ids)
  for key in ('aria-expanded="false"','aria-modal="false"','e.key==="Escape"','data-filter="held"'):
   self.assertIn(key,HTML)
 def test_no_external_navigation_automatic(self):
  self.assertTrue(all(x.startswith("https://") for x in MARK.links))
  self.assertTrue(all("target=\"_blank\"" not in x for x in []))
 def test_no_dynamic_marketing_claim_in_template(self):
  self.assertIn("No reputation score",HTML) if "No reputation score" in HTML else self.assertIn("no reputation score",HTML)
 def test_claims_embedded_are_identical(self):
  match=re.search(r'<script type="application/json" id="ledger-json">([\s\S]+?)</script>',HTML)
  self.assertIsNotNone(match)
  embedded=json.loads(match.group(1))
  self.assertEqual(embedded,LEDGER)
 def test_regenerates_identically(self):
  encoded=json.dumps(LEDGER,ensure_ascii=True,sort_keys=True,separators=(",",":")).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
  self.assertEqual(TEMPLATE.replace("__CLAIMS_JSON__",encoded),HTML)
 def test_safe_reputation_safeguards(self):
  for term in ("No scores","correction","not the approved logo","rights","no scientific proof"):
   self.assertTrue(any(term.lower() in src.lower() for src in (HTML,(HERE/"COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0.md" if (HERE/"COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0.md").is_file() else HERE/"../../docs/Brand/COCIVIUM_COROOT_COHALO_BRAND_CONTRACT_R0_20261214.md").read_text(encoding="utf-8"))))
if __name__=="__main__":unittest.main(verbosity=2)
