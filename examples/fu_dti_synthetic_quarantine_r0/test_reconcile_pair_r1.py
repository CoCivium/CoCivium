#!/usr/bin/env python3
"""Conservative two-file crash / receipt integrity tests, synthetic only."""
from __future__ import annotations
import copy,io,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import fu_dti_quarantine_r0 as q
import reconcile_pair_r1 as pair

ROOT=Path(__file__).resolve().parent
def read(n):return (ROOT/n).read_bytes()
class PairTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix="FU-DTI-CrashCase-")
        self.addCleanup(self.temp.cleanup)
        self.r=Path(self.temp.name)
        for a,b in [("source/ai-conversation.json","schema"),("synthetic_packet.json","packet"),("receipt_quarantine.json","receipt"),
                    ("synthetic_conversation.json","restored"),("receipt_restore.json","restore_receipt")]:
            (self.r/b).write_bytes(read(a))
    def runpair(self,mode="quarantine"):
        return pair.check_pair(self.r/"schema",self.r/"packet",
               self.r/("receipt" if mode=="quarantine" else "restore_receipt"),
               mode,self.r/"restored" if mode=="restore" else None)
    def expect(self,state,mode="quarantine"):
        r=self.runpair(mode)
        self.assertEqual(r["state"],state,r)
        self.assertTrue(r["no_effect"])
    def mutate(self,filename,fn):
        p=self.r/filename
        j=json.loads(p.read_text(encoding="utf8"))
        fn(j)
        p.write_text(json.dumps(j,sort_keys=True,indent=2)+"\n",encoding="utf8")
    def test_valid_quarantine(self):self.expect(pair.PAIRED)
    def test_valid_restore(self):self.expect(pair.PAIRED,"restore")
    def test_missing_packet(self):
        (self.r/"packet").unlink()
        self.expect(pair.UNPAIRED)
    def test_missing_receipt(self):
        (self.r/"receipt").unlink()
        self.expect(pair.UNPAIRED)
    def test_missing_restored_bytes(self):
        (self.r/"restored").unlink()
        self.expect(pair.UNPAIRED,"restore")
    def test_missing_restore_receipt(self):
        (self.r/"restore_receipt").unlink()
        self.expect(pair.UNPAIRED,"restore")
    def test_packet_tamper(self):
        self.mutate("packet",lambda o:o.update(raw_bytes_base64="ZmFrZQ=="))
        self.expect(pair.MISMATCH)
    def test_packet_receipt_hash_tamper(self):
        self.mutate("receipt",lambda o:o.update(packet_sha256="0"*64))
        self.expect(pair.MISMATCH)
    def test_extra_receipt_field(self):
        self.mutate("receipt",lambda o:o.update(coex=True))
        self.expect(pair.MISMATCH)
    def test_receipt_missing_nonclaim(self):
        self.mutate("receipt",lambda o:o.update(nonclaims=[]))
        self.expect(pair.MISMATCH)
    def test_receipt_forged_authority(self):
        self.mutate("receipt",lambda o:o.update(authority="EXECUTE"))
        self.expect(pair.MISMATCH)
    def test_receipt_consent_type_confusion(self):
        self.mutate("receipt",lambda o:o.update(consent=0))
        self.expect(pair.MISMATCH)
    def test_receipt_message_count_forged(self):
        self.mutate("receipt",lambda o:o.update(message_count=True))
        self.expect(pair.MISMATCH)
    def test_receipt_wrong_mode(self):
        self.mutate("receipt",lambda o:o.update(mode="RESTORE"))
        self.expect(pair.MISMATCH)
    def test_restore_tampered_bytes(self):
        p=self.r/"restored"
        p.write_bytes(p.read_bytes()+b" ")
        self.expect(pair.MISMATCH,"restore")
    def test_restore_forged_ack(self):
        self.mutate("restore_receipt",lambda o:o.update(receiver_ack=True))
        self.expect(pair.MISMATCH,"restore")
    def test_bad_source_hash(self):
        p=self.r/"schema"
        p.write_bytes(p.read_bytes()+b" ")
        self.expect(pair.MISMATCH)
    def test_missing_source(self):
        (self.r/"schema").unlink()
        self.expect(pair.MISMATCH)
    def test_truncated_json_receipt(self):
        (self.r/"receipt").write_text('{"schema":',encoding="utf8")
        self.expect(pair.MISMATCH)
    def test_large_receipt(self):
        (self.r/"receipt").write_bytes(b" "* (q.MAX_SOURCE_BYTES+1))
        self.expect(pair.MISMATCH)
    def test_restored_without_packet(self):
        (self.r/"packet").unlink()
        self.expect(pair.UNPAIRED,"restore")
    def test_correctly_marked_orphan_from_failure_between_writes(self):
        """First output is created; injected failure before receipt leaves orphan.
        We do NOT claim transactional atomicity. This is preserved negative proof.
        """
        orphan=self.r/"new_packet.json"
        missing=self.r/"new_receipt.json"
        source=self.r/"input.json"
        source.write_bytes((ROOT/"synthetic_conversation.json").read_bytes())
        args=["probe","--schema",str(self.r/"schema"),"--synthetic-only",
              "quarantine","--input",str(source),"--packet",str(orphan),
              "--receipt",str(missing)]
        old=q.exclusive
        def injected(path,data):
            if path==missing:raise q.Hold("INJECTED_AFTER_FIRST_OUTPUT")
            return old(path,data)
        with patch.object(q,"exclusive",side_effect=injected):
            with patch.object(sys,"argv",args):
                with self.assertRaisesRegex(q.Hold,"INJECTED_AFTER_FIRST_OUTPUT"):
                    q.main()
        self.assertTrue(orphan.exists(),"The non-atomic R0 gap must be visible")
        self.assertFalse(missing.exists())
        r=pair.check_pair(self.r/"schema",orphan,missing,"quarantine",None)
        self.assertEqual(r["state"],pair.UNPAIRED)
    def test_cli_status_is_hold_for_orphan(self):
        (self.r/"receipt").unlink()
        args=["check","--schema",str(self.r/"schema"),"--packet",str(self.r/"packet"),
              "--receipt",str(self.r/"receipt"),"--mode","quarantine"]
        with patch.object(sys,"argv",args),patch("sys.stdout",new_callable=io.StringIO) as out:
            self.assertEqual(pair.main(),2)
        self.assertEqual(json.loads(out.getvalue())["state"],pair.UNPAIRED)
if __name__=="__main__":unittest.main(verbosity=2)
