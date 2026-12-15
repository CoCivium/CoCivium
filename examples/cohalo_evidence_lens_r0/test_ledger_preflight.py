#!/usr/bin/env python3
"""Tests the actual CoHalo builder preflight with synthetic adversarial inputs."""
import copy,json,unittest
from pathlib import Path
from validate_ledger import CoHaloLedgerHold,validate_claims,load_ledger,no_dupes,safe_https_link
HERE=Path(__file__).resolve().parent
FIXTURE=HERE/"claims.json"
BASE=load_ledger(FIXTURE)
class Preflight(unittest.TestCase):
 def negative(self,fn):
  b=copy.deepcopy(BASE)
  fn(b)
  with self.assertRaises(CoHaloLedgerHold):validate_claims(b)
 def test_original_valid(self):self.assertTrue(validate_claims(BASE))
 def test_duplicate_json_key(self):
  with self.assertRaises(CoHaloLedgerHold):json.loads('{"a":1,"a":2}',object_pairs_hook=no_dupes)
 def test_javascript_link_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="javascript:alert('x')"))
 def test_data_link_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="data:text/html,hi"))
 def test_scheme_relative_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="//evil.example"))
 def test_url_backslash_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="https://good.example\\@evil.example"))
 def test_url_space_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="https://bad.example/has space"))
 def test_credentials_in_url_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="https://user:pw@good.example"))
 def test_other_port_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(url="https://good.example:8080/path"))
 def test_duplicate_claim_id_rejected(self):
  self.negative(lambda b:b["claims"][1].update(id=b["claims"][0]["id"]))
 def test_false_signed_rejected(self):
  self.negative(lambda b:b.update(signed=True))
 def test_false_live_service_rejected(self):
  self.negative(lambda b:b.update(live_service=True))
 def test_false_reputation_score_rejected(self):
  self.negative(lambda b:b.update(reputation_score=99))
 def test_held_priority_promotion_rejected(self):
  self.negative(lambda b:next(c for c in b["claims"] if c["category"]=="held").update(priority_status="ESTABLISHED_FOR_NARROW_SCOPE"))
 def test_source_hash_missing_rejected(self):
  self.negative(lambda b:b["claims"][0]["sources"][0].update(git_blob=None))
 def test_script_text_escaped_can_be_allowed(self):
  b=copy.deepcopy(BASE);b["claims"][0]["name"]="Claim </script><script>danger()</script>"
  self.assertTrue(validate_claims(b))
 def test_allowed_https(self):
  self.assertTrue(safe_https_link("https://example.org/path?x=1#part"))
if __name__=="__main__":unittest.main(verbosity=2)
