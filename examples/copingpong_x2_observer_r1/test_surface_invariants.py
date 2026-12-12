import unittest
from surface_invariants import assess

SHA='a'*64
T='2026-11-30T12:30:00Z'
NOW='2026-11-30T12:35:00Z'

class SurfaceTests(unittest.TestCase):
    def test_visible_not_ack(self):
        self.assertEqual(assess({'evidence':['SCREEN_VISIBLE']})['state'],'SCREEN_OBSERVED_ONLY')
    def test_http_not_live_front(self):
        x=assess({'evidence':['SCREEN_VISIBLE','HTTP_ENDPOINT_READBACK']})
        self.assertEqual(x['state'],'HTTP_READBACK_ONLY')
        self.assertFalse(x['live_front_accepted'])
    def test_isolated_r6_not_r5(self):
        x=assess({'evidence':['RECEIVER_AUTHORED_EXACT_READPROOF'],
                  'receiver_id':'isolated_R6','source_sha256':SHA,'ack_source_sha256':SHA,
                  'target_front_id':'live_R5'})
        self.assertEqual(x['state'],'PICKED_UP_BY_NAMED_RECEIVER')
        self.assertFalse(x['live_front_accepted'])
    def test_receipt_without_hash_rejected(self):
        x=assess({'evidence':['RECEIVER_AUTHORED_EXACT_READPROOF'],
                  'receiver_id':'R6','source_sha256':SHA,'ack_source_sha256':'b'*64})
        self.assertEqual(x['state'],'UNKNOWN')
    def test_integrated_only_with_specific_front_and_receipt(self):
        x=assess({'evidence':['RECEIVER_AUTHORED_EXACT_READPROOF','INTEGRATION_ACCEPTED'],
                  'receiver_id':'R5','source_sha256':SHA,'ack_source_sha256':SHA,
                  'target_front_id':'R5','accepted_front_id':'R5','integrated_receipt_id':'receipt:R5'})
        self.assertEqual(x['state'],'LIVE_FRONT_ACCEPTED')
    def test_unproven_human_approval_stays_front_only(self):
        x=assess({'evidence':['RECEIVER_AUTHORED_EXACT_READPROOF','INTEGRATION_ACCEPTED','HUMAN_USE_ACCEPTED'],
                  'receiver_id':'R5','source_sha256':SHA,'ack_source_sha256':SHA,
                  'target_front_id':'R5','accepted_front_id':'R5','integrated_receipt_id':'receipt:R5'})
        self.assertEqual(x['state'],'LIVE_FRONT_ACCEPTED')
        self.assertFalse(x['human_accepted'])
    def test_time_ttl_expires(self):
        x=assess({'evidence':['HTTP_ENDPOINT_READBACK'],'observed_at_utc':T,
                  'evaluated_at_utc':NOW,'ttl_seconds':120})
        self.assertEqual(x['freshness'],'STALE_OR_CLOCK_SKEW')
    def test_unknown_ttl_is_not_fresh(self):
        x=assess({'observed_at_utc':T,'evaluated_at_utc':NOW})
        self.assertEqual(x['freshness'],'UNKNOWN')
    def test_quality_hold_even_if_delivered(self):
        x=assess({'evidence':['RECEIVER_AUTHORED_EXACT_READPROOF'],
                  'receiver_id':'R6','source_sha256':SHA,'ack_source_sha256':SHA,
                  'model_response_truncated':True})
        self.assertEqual(x['quality'],'HOLD_TRUNCATED')
    def test_private_screen_not_public(self):
        x=assess({'evidence':['SCREEN_VISIBLE'],'privacy':'PRIVATE'})
        self.assertFalse(x['public_body_allowed'])
    def test_provider_self_report_not_global_proof(self):
        x=assess({'evidence':['MODEL_SELF_REPORT']})
        self.assertIn('MODEL_SELF_REPORT_NE_CAPABILITY_PROOF',x['nonclaims'])
    def test_unknown_evidence_rejected(self):
        with self.assertRaises(ValueError): assess({'evidence':['GOD_MODE_SUCCESS']})

if __name__=='__main__': unittest.main()
