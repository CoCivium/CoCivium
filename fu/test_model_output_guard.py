import unittest
from model_output_guard import normalize_envelope, ModelResponseProtocolError
class Guard(unittest.TestCase):
    def test_plain(self): self.assertEqual(normalize_envelope(" READY ","qwen3:4b").text,"READY")
    def test_pair(self): self.assertEqual(normalize_envelope("<think>synthetic marker</think>READY","qwen3:4b").text,"READY")
    def test_orphan(self):
        a=normalize_envelope("synthetic prefix\nnot final</think>\n\nREADY","qwen3:4b")
        self.assertEqual((a.text,a.state),("READY","recovered_qwen3_orphan_close"))
    def test_other_family(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("one\ntwo</think>READY","other:1b")
    def test_literal_short(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("tag </think> text","qwen3:4b")
    def test_unclosed(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("<think>no boundary","qwen3:4b")
    def test_nested(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("<think><think>x</think></think>READY","qwen3:4b")
    def test_preamble(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("preamble <think>x</think>READY","qwen3:4b")
    def test_empty_suffix(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("a\nb</think> ","qwen3:4b")
    def test_blank(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope(" ","qwen3:4b")
    def test_nontext(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope(None,"qwen3:4b")
    def test_json_unchanged(self):
        self.assertEqual(normalize_envelope('{"facts":[]}',"qwen3:4b").text,'{"facts":[]}')
    def test_suffix_ambiguity(self):
        with self.assertRaises(ModelResponseProtocolError): normalize_envelope("<think>x</think>answer</think>","qwen3:4b")
if __name__=="__main__": unittest.main()
