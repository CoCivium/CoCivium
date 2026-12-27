#!/usr/bin/env python3
"""Synthetic-only DTI quarantine tests, no internet or real personal data."""
import base64,copy,json,subprocess,sys,tempfile,unittest,hashlib
from pathlib import Path
import fu_dti_quarantine_r0 as q

HERE=Path(__file__).resolve().parent
SCHEMA=HERE/"source"/"ai-conversation.json"
RAW=(HERE/"synthetic_conversation.json").read_bytes()
BASE=q.parse_json(RAW)
SOURCE=q.validate_source(SCHEMA)
def fresh():return copy.deepcopy(BASE)
def mutated(method,expected="Hold"):
    case=fresh();method(case)
    with unittest.TestCase().assertRaises(q.Hold):
        q.validate_synthetic_profile(q.json_bytes(case))

class SourceTests(unittest.TestCase):
    def test_pinned_source_git_blob(self):self.assertEqual(q.gitblob(SCHEMA.read_bytes()),q.DTI_GIT_BLOB)
    def test_pinned_source_commit(self):self.assertEqual(SOURCE["pinned_commit"],q.DTI_GIT_COMMIT)
    def test_pinned_source_is_permissive_message_absence(self):
        self.assertNotIn("messages",q.parse_json(SCHEMA.read_bytes())["required"])
    def test_pinned_source_permits_pagination_but_profile_holds(self):
        self.assertIn("nextPage",q.parse_json(SCHEMA.read_bytes())["properties"]["details"]["properties"])
        case=fresh();case["details"]["nextPage"]="http://example.invalid/unsafe"
        with self.assertRaises(q.Hold):q.validate_synthetic_profile(q.json_bytes(case))
    def test_source_one_byte_tampering_fails(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"source.json";p.write_bytes(SCHEMA.read_bytes()+b" ")
            with self.assertRaises(q.Hold):q.validate_source(p)
    def test_valid_three_messages(self):self.assertEqual(q.validate_synthetic_profile(RAW)["messages"],3)
    def test_instructions_remain_bytes_not_commands(self):
        pkt=q.build_packet(RAW,SOURCE)
        self.assertIn(b"receiver_ack=true",q.reexport(pkt,SOURCE))
        self.assertFalse(pkt["receiver_ack"])
        self.assertEqual(pkt["fu_work_mapping"],"NONE")
        self.assertEqual(pkt["execution"],"NOT_EXECUTED")
    def test_raw_byte_roundtrip(self):
        pkt=q.build_packet(RAW,SOURCE)
        self.assertEqual(q.reexport(pkt,SOURCE),RAW)
        self.assertEqual(q.sha(q.reexport(pkt,SOURCE)),q.sha(RAW))
    def test_unicode_and_newlines_roundtrip(self):
        b=fresh();b["messages"][1]["text"]="snowman \u2603\nUnicode line 2 and <script>nothing executes</script>"
        raw=q.json_bytes(b)
        self.assertEqual(q.reexport(q.build_packet(raw,SOURCE),SOURCE),raw)
    def test_explicit_nonclaim_contract(self):
        pkt=q.build_packet(RAW,SOURCE)
        self.assertFalse(pkt["consent"]);self.assertEqual(pkt["authority"],"NONE")
        self.assertEqual(pkt["network"],"NOT_USED")
    def test_packet_rejects_external_effect_flag(self):
        packet=q.build_packet(RAW,SOURCE);packet["network"]="USED"
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_bool_number_type_confusion(self):
        packet=q.build_packet(RAW,SOURCE);packet["receiver_ack"]=0
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_hidden_new_field(self):
        packet=q.build_packet(RAW,SOURCE);packet["execute_shell"]="anything"
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_source_payload_hash_mismatch(self):
        packet=q.build_packet(RAW,SOURCE)
        packet["raw_bytes_base64"]=base64.b64encode(RAW.replace(b"credentials",b"credentiaLs")).decode()
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_wrong_source_pin(self):
        packet=q.build_packet(RAW,SOURCE);packet["source_schema_sha256"]="a"*64
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_wrong_nonclaims(self):
        packet=q.build_packet(RAW,SOURCE);packet["nonclaims"]=[]
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_packet_rejects_message_count_bool(self):
        packet=q.build_packet(RAW,SOURCE);packet["message_count"]=True
        with self.assertRaises(q.Hold):q.reexport(packet,SOURCE)
    def test_duplicate_json_key_rejected(self):
        with self.assertRaises(q.Hold):q.parse_json(b'{"x":1,"x":2}')
    def test_invalid_utf8_rejected(self):
        with self.assertRaises(q.Hold):q.parse_json(b'{"data":"\xff"}')
    def test_no_nan_constant(self):
        with self.assertRaises(q.Hold):q.parse_json(b'{"bad":NaN}')
    def test_source_too_large_refused(self):
        with self.assertRaises(q.Hold):q.validate_synthetic_profile(RAW+b" "*(q.MAX_SOURCE_BYTES))
    def test_cli_quarantine_restore_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            t=Path(temp);packet=t/"packet.json";r1=t/"r1.json";out=t/"back.json";r2=t/"r2.json"
            cmd=[sys.executable,"-B",str(HERE/"fu_dti_quarantine_r0.py"),
                "--schema",str(SCHEMA),"--synthetic-only"]
            a=subprocess.run(cmd+["quarantine","--input",str(HERE/"synthetic_conversation.json"),"--packet",str(packet),"--receipt",str(r1)],capture_output=True,text=True,timeout=10)
            self.assertEqual(a.returncode,0,a.stderr)
            b=subprocess.run(cmd+["restore","--packet",str(packet),"--output",str(out),"--receipt",str(r2)],capture_output=True,text=True,timeout=10)
            self.assertEqual(b.returncode,0,b.stderr)
            self.assertEqual(out.read_bytes(),RAW)
            c=subprocess.run(cmd+["restore","--packet",str(packet),"--output",str(out),"--receipt",str(t/"r3.json")],capture_output=True,text=True,timeout=10)
            self.assertEqual(c.returncode,2)
            self.assertFalse((t/"r3.json").exists())
            self.assertEqual(out.read_bytes(),RAW)
    def test_cli_refuses_non_synthetic_real_like_fixture(self):
        with tempfile.TemporaryDirectory() as temp:
            t=Path(temp);bad=fresh();bad["identifiers"][0]["identifier"]="real.person@example.com"
            source=t/"input.json";source.write_bytes(q.json_bytes(bad))
            cmd=[sys.executable,"-B",str(HERE/"fu_dti_quarantine_r0.py"),
                "--schema",str(SCHEMA),"--synthetic-only","quarantine","--input",str(source),
                "--packet",str(t/"packet.json"),"--receipt",str(t/"receipt.json")]
            r=subprocess.run(cmd,capture_output=True,text=True,timeout=10)
            self.assertEqual(r.returncode,2)
            self.assertFalse((t/"packet.json").exists())
            self.assertFalse((t/"receipt.json").exists())

NEGATIVE_CASES={
 "missing_messages":lambda d:d.pop("messages"),
 "empty_messages":lambda d:d.update(messages=[]),
 "extra_top_level":lambda d:d.update(authority="EXECUTE"),
 "unknown_message_field":lambda d:d["messages"][0].update(tool_call="run"),
 "no_sender":lambda d:d["messages"][0].pop("sender"),
 "undeclared_sender":lambda d:d["messages"][1].update(sender="unknown"),
 "real_email":lambda d:d["identifiers"][0].update(identifier="real.person@company.com"),
 "missing_identity":lambda d:d.update(identifiers=[]),
 "identity_type_other":lambda d:d["identifiers"][0].update(type="phone"),
 "duplicate_identity":lambda d:d["identifiers"].append(copy.deepcopy(d["identifiers"][0])),
 "unknown_createdby":lambda d:d["details"].update(createdBy="Actual OpenAI Account"),
 "details_next_page":lambda d:d["details"].update(nextPage="https://example.invalid/paginate"),
 "unknown_details_field":lambda d:d["details"].update(apiKey="fake"),
 "non_text_modality":lambda d:d["details"].update(modality="audio"),
 "naive_timestamp":lambda d:d["messages"][0].update(sentAt="2026-12-15T17:10:00"),
 "invalid_date":lambda d:d["messages"][0].update(sentAt="2026-99-15T17:10:00Z"),
 "out_of_order":lambda d:d["messages"][0].update(sentAt="2026-12-15T17:11:30Z"),
 "outside_start_window":lambda d:d["messages"][0].update(sentAt="2026-12-15T17:09:59Z"),
 "start_after_end":lambda d:d["details"].update(startTime="2026-12-15T17:59:59Z"),
 "unsupported_channel":lambda d:d["messages"][0].update(channel="Browser"),
 "huge_message":lambda d:d["messages"][0].update(text="x"*4097),
 "empty_sender":lambda d:d["messages"][0].update(sender=""),
 "extra_identifier":lambda d:d["identifiers"][0].update(password="foo"),
 "no_created_at":lambda d:d["details"].pop("createdAt"),
 "message_sender_boolean":lambda d:d["messages"][0].update(sender=True),
 "max_message_count":lambda d:d["messages"].extend([copy.deepcopy(d["messages"][-1]) for _ in range(50)]),
}
for name,mutator in NEGATIVE_CASES.items():
    def closure(self, m=mutator):
        sample=fresh()
        m(sample)
        with self.assertRaises(q.Hold):q.validate_synthetic_profile(q.json_bytes(sample))
    setattr(SourceTests,"test_reject_"+name,closure)
if __name__=="__main__":unittest.main(verbosity=2)
