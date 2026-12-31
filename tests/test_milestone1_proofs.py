import unittest
from zcash_sdk import OrchardUnifiedAccount, OrchardShieldedRelayer
from zcash_shielded_trade import verify_v1_memo_binding
from main import verify_zcash_proof

class TestMilestone1Proofs(unittest.TestCase):
    def test_three_live_orchard_txids_and_memos(self):
        ua = "utest1c99jcvfpmelyukdtt9syw6et6j322p4nfmpaumd82ctngszrj7wsjuzav9etzgk2lwvkuxer8kdp3fzr3cdh53dffshq8c9m405qr6v5w"
        m2 = {"v":1,"deal_id":"NLA-UG-2026-002","prn":"URA-PRN-8849202","recipient_ua":ua,"amount_zat":1500000,"currency":"UGX","fiat_equiv":"57000.00","expires_at":1798761600,"nonce":"1965e6ff2e94a01a","commitment":"0137c292c01f726cda48b5b6b555c6f0fdc4a1c951ac9e0af3479fcbf4dee55d"}
        m3 = {"v":1,"deal_id":"NLA-UG-2026-003","prn":"URA-PRN-8849203","recipient_ua":ua,"amount_zat":2000000,"currency":"UGX","fiat_equiv":"76000.00","expires_at":1798761600,"nonce":"1f430e08e0128c54","commitment":"315d091356b8e3755da6995159492294c545076887e95a619fc29dc4c9f3ebd5"}
        self.assertTrue(verify_v1_memo_binding(m2, "NLA-UG-2026-002", ua, 1500000, 1798760000)["verified"])
        self.assertTrue(verify_v1_memo_binding(m3, "NLA-UG-2026-003", ua, 2000000, 1798760000)["verified"])
        for txid, expected_deal in [
            ("d5265de3c070cedc5266a4aa680beaf36dfe72589620a24c9d0e01ccaa8dce69", "NLA-UG-2026-001"),
            ("459750e46c0c9d1cde6e603cd52e13ebbefe0ecb0aa56730d50f7b4e1c820d12", "NLA-UG-2026-002"),
            ("1332047f495a06fb6bb35eabc378960f41289d7b72180ac2d9e31e9d220fe3f1", "NLA-UG-2026-003"),
        ]:
            res = verify_zcash_proof(txid=txid, live=False)
            self.assertEqual(res["dealId"], expected_deal)
            self.assertTrue(res["proof"]["verified"])

    def test_orchard_sdk_from_seed(self):
        acct = OrchardUnifiedAccount.from_seed("milestone1-test-seed")
        self.assertTrue(acct.unified_address.startswith("utest1"))
        self.assertTrue(acct.ufvk.startswith("uviewtest1"))
        rel = OrchardShieldedRelayer()
        out = rel.broadcast_shielded_note("NLA-TEST-01", "URA-PRN-1", acct.unified_address, 10.0, "UGX", "38000.00")
        self.assertEqual(len(out["txid"]), 64)

if __name__ == "__main__":
    unittest.main()
