import json, os, unittest
from unittest.mock import patch, MagicMock
from zcash_shielded_trade import trial_decrypt_with_zingo, verify_ufvk_receipt, compute_compliance_commitment

class TestOrchardTrialDecryption(unittest.TestCase):
    def test_remote_vps_orchard_worker(self):
        ufvk = "uviewtest1" + "a" * 200
        txid = "459750e46c0c9d1cde6e603cd52e13ebbefe0ecb0aa56730d50f7b4e1c820d12"
        cm = compute_compliance_commitment("URA-PRN-8849202", "UG", 57000.0, "UGX")
        mock_resp = MagicMock()
        mock_resp.read.return_value = json.dumps({"decrypted": True, "blockheight": 4803502, "status": "confirmed", "value_zat": 1500000, "pools_received": ["Ironwood"], "decrypted_memo": {"deal_id": "NLA-UG-2026-002"}, "ephemeral_wiped": True}).encode("utf-8")
        mock_cm = MagicMock(__enter__=MagicMock(return_value=mock_resp), __exit__=MagicMock(return_value=False))
        with patch.dict(os.environ, {"ZINGO_WORKER_URL": "https://vps.local", "ZINGO_CLI_PATH": "/nonexistent/zingo"}):
            with patch("urllib.request.urlopen", return_value=mock_cm):
                res = verify_ufvk_receipt(ufvk, txid, cm, live_check=True)
                self.assertEqual(res["verification_mode"], "live_zingo_orchard_trial_decryption")
                self.assertTrue(res["orchard_decryption"]["decrypted"])
    def test_unavailable_binary_returns_false(self):
        with patch.dict(os.environ, {"ZINGO_CLI_PATH": "/nonexistent/zingo", "ZINGO_WORKER_URL": ""}):
            self.assertFalse(trial_decrypt_with_zingo("uviewtest123", "abc")["available"])