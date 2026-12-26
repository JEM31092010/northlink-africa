import unittest
from urllib.parse import urlparse, parse_qs
from zcash_shielded_trade import MAX_ZCASH_MEMO_BYTES, build_zip321_uri, compute_compliance_commitment, decode_zip321_memo, encode_zip321_memo, verify_ufvk_receipt

class TestZcashSdkEdgeCases(unittest.TestCase):
    def setUp(self):
        self.ua = "utest1q7x18rt8y2z23a4b5c6d7e8f9g0h1j2k3l4m5n6p7q8r9s0t1u2v3wx4y5z6a7b8c9d"
        self.ufvk = "uviewtest1abcdef0123456789abcdef0123456789"
        self.txid = "a" * 64

    def test_512_byte_boundary_and_overflow(self):
        exact = {"d": "x" * (MAX_ZCASH_MEMO_BYTES - 8)}
        self.assertEqual(decode_zip321_memo(encode_zip321_memo(exact)), exact)
        with self.assertRaises(ValueError):
            encode_zip321_memo({"d": "x" * (MAX_ZCASH_MEMO_BYTES - 7)})

    def test_zip321_uri_query_params(self):
        payload = {"inv": "INV-2026-9001", "commit": "abcd1234"}
        res = build_zip321_uri(self.ua, 2.5, payload, label="Kampala Clearing")
        parsed = urlparse(res["zip321_uri"])
        qs = parse_qs(parsed.query)
        self.assertEqual(parsed.scheme, "zcash")
        self.assertEqual(qs["amount"][0], "2.5")
        self.assertEqual(decode_zip321_memo(qs["memo"][0]), payload)

    def test_ufvk_receipt_and_invalid_key(self):
        commit = compute_compliance_commitment("PRN-9901", "UG", 2500.0, "USD")
        proof = verify_ufvk_receipt(self.ufvk, self.txid, commit)
        self.assertTrue(proof["verified"])
        with self.assertRaises(ValueError):
            verify_ufvk_receipt("secret-extended-key-invalid", self.txid, commit)

if __name__ == "__main__":
    unittest.main()
