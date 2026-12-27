import unittest
from zcash_shielded_trade import build_v1_memo_payload, encode_zip321_memo, decode_zip321_memo, verify_v1_memo_binding

class TestV1MemoBindingVectors(unittest.TestCase):
    def setUp(self):
        self.ua_a = "utest1q7x18rt8y2z23a4b5c6d7e8f9g0h1j2k3l4m5n6p7q8r9s0t1u2v3wx4y5z6a7b8c9d"
        self.ua_b = "utest1z9y8x7w6v5u4t3s2r1q0p9n8m7l6k5j4h3g2f1e0d9c8b7a6z5y4x3w2v1u0t9s8r7q6"
        self.memo = build_v1_memo_payload("DEAL-2026-0042", "EFRIS-882104", self.ua_a, 125000000, "USD", "5000.00", 1798761600, nonce="9f86d081884c7d65")

    def test_positive_canonical_roundtrip(self):
        decoded = decode_zip321_memo(encode_zip321_memo(self.memo))
        res = verify_v1_memo_binding(decoded, "DEAL-2026-0042", self.ua_a, 125000000, 1798760000, used_nonces=set())
        self.assertTrue(res["verified"])

    def test_vector_1_reused_memo_nonce_replay(self):
        with self.assertRaisesRegex(ValueError, "reused_memo_nonce_replay"):
            verify_v1_memo_binding(self.memo, "DEAL-2026-0042", self.ua_a, 125000000, 1798760000, used_nonces={"9f86d081884c7d65"})

    def test_vector_2_amount_underpayment_mismatch(self):
        with self.assertRaisesRegex(ValueError, "amount_underpayment_mismatch"):
            verify_v1_memo_binding(self.memo, "DEAL-2026-0042", self.ua_a, 124999999, 1798760000)

    def test_vector_3_wrong_recipient_ua(self):
        with self.assertRaisesRegex(ValueError, "wrong_recipient_ua"):
            verify_v1_memo_binding(self.memo, "DEAL-2026-0042", self.ua_b, 125000000, 1798760000)

    def test_vector_4_expired_payment_request(self):
        with self.assertRaisesRegex(ValueError, "expired_payment_request"):
            verify_v1_memo_binding(self.memo, "DEAL-2026-0042", self.ua_a, 125000000, 1798761601)

    def test_vector_5_cross_deal_memo_substitution(self):
        with self.assertRaisesRegex(ValueError, "cross_deal_memo_substitution"):
            verify_v1_memo_binding(self.memo, "DEAL-2026-9999", self.ua_a, 125000000, 1798760000)

if __name__ == "__main__":
    unittest.main()
