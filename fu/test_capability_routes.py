import unittest
from datetime import datetime, timedelta, timezone
from dataclasses import replace
from capability_routes import Route, select

NOW = datetime(2026, 12, 16, 14, 0, tzinfo=timezone.utc)
CAP = frozenset({"reason"})
READY = Route("primary", "shared-quota", "verified_ready", CAP, True, True, "probe-1")
LIMIT = replace(READY, name="limited", state="limited", wake_at=NOW+timedelta(hours=1))
LOCAL = replace(READY, name="local", resource_domain="independent-local", evidence="probe-2")

class Routes(unittest.TestCase):
    def test_primary(self): self.assertEqual(select(CAP,(READY,),NOW).route,"primary")
    def test_shared_quota(self): self.assertIsNone(select(CAP,(READY,LIMIT),NOW).route)
    def test_independent(self): self.assertEqual(select(CAP,(READY,LIMIT,LOCAL),NOW).route,"local")
    def test_reject_unauthorized(self): self.assertIsNone(select(CAP,(replace(LOCAL,authorized=False),),NOW).route)
    def test_reject_data(self): self.assertIsNone(select(CAP,(replace(LOCAL,data_allowed=False),),NOW).route)
    def test_unknown(self): self.assertIsNone(select(CAP,(replace(LOCAL,state="unknown"),),NOW).route)
    def test_evidence_required(self): self.assertIsNone(select(CAP,(replace(LOCAL,evidence=" "),),NOW).route)
    def test_capability_required(self): self.assertIsNone(select(frozenset({"act"}),(LOCAL,),NOW).route)
    def test_reset_hint(self): self.assertEqual(select(CAP,(LIMIT,),NOW).wake_at,LIMIT.wake_at)
    def test_reset_no_automatic_clear(self): self.assertIsNone(select(CAP,(READY,LIMIT),NOW+timedelta(hours=2)).route)
    def test_externally_blocked(self): self.assertIsNone(select(CAP,(READY,),NOW,frozenset({"shared-quota"})).route)
    def test_no_bare_time(self):
        with self.assertRaises(ValueError): select(CAP,(LOCAL,),NOW.replace(tzinfo=None))
    def test_no_duplicate(self):
        with self.assertRaises(ValueError): select(CAP,(LOCAL,LOCAL),NOW)
    def test_no_blank_requirement(self):
        with self.assertRaises(ValueError): select(frozenset(),(LOCAL,),NOW)
    def test_deadline_not_faked(self):
        self.assertIsNone(select(CAP,(replace(LIMIT,wake_at=None),),NOW).wake_at)
    def test_no_unrelated_wake(self):
        self.assertIsNone(select(CAP,(replace(LIMIT,authorized=False),),NOW).wake_at)

if __name__ == "__main__": unittest.main()
