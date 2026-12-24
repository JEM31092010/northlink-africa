import unittest
from zcash_shielded_trade import build_zip321_uri, encode_zip321_memo, decode_zip321_memo, compute_compliance_commitment, verify_ufvk_receipt

class TestZcashShieldedTrade(unittest.TestCase):
    def test_zip321_roundtrip(self):
        payload = {"inv": "INV-ZEC-101", "stage": "ZEC_M1", "hash": "abc123"}
        res = build_zip321_uri("utest1q78l8r9x0y2z3a4b5c6d7e8f9g0h1j2k3l4m5n6p7q8r9s0t1u2v3wx4y5z6a7b8c9d", 12.5, payload)
        self.assertIn("zcash:utest1", res["zip321_uri"])
        self.assertEqual(decode_zip321_memo(res["memo_b64"]), payload)

    def test_memo_512_byte_limit(self):
        with self.assertRaises(ValueError):
            encode_zip321_memo({"data": "x" * 600})

    def test_ufvk_verification(self):
        commit = compute_compliance_commitment("PRN-9901", "UG", 2500.00, "USD")
        proof = verify_ufvk_receipt("uviewtest1abcdef0123456789abcdef0123456789", "a" * 64, commit)
        self.assertTrue(proof["verified"])

if __name__ == "__main__":
    unittest.main()
