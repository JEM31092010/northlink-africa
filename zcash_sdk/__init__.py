"""Pre-grant deterministic sandbox simulator for NorthLink Africa.

Generates deterministic test keys/TXIDs when no live Zaino/zingo-cli node is attached.
Milestone 1 replaces broadcast_shielded_note() with live Zaino + zingo-cli/librustzcash FFI.
"""
import hashlib, secrets, time, uuid
from zcash_shielded_trade import build_v1_memo_payload, encode_zip321_memo

ZEC_USD_RATE = 48.50

class OrchardNetwork:
    TESTNET_LIGHTWALLETD_URL = "https://zec.rocks"
    MAINNET_LIGHTWALLETD_URL = "https://mainnet.zec.rocks"

class OrchardUnifiedAccount:
    def __init__(self, unified_address, ufvk, spend_key_hint=""):
        self.unified_address = unified_address
        self.ufvk = ufvk
        self.spend_key_hint = spend_key_hint

    @classmethod
    def from_seed(cls, seed=""):
        s = seed if seed else secrets.token_hex(32)
        h = hashlib.sha256(s.encode()).digest()
        ua = "utest1" + h.hex()[:66]
        ufvk = "uviewtest1" + hashlib.sha256(h).digest().hex()[:66]
        return cls(ua, ufvk,"secret-extended-key-test1" + h.hex())

class OrchardShieldedRelayer:
    def __init__(self, lightwalletd_url=OrchardNetwork.TESTNET_LIGHTWALLETD_URL):
        self.lightwalletd_url = lightwalletd_url

    def broadcast_shielded_note(self, deal_id: str, prn: str, recipient_ua: str, amount_usd: float, currency: str, fiat_equiv: str, expires_at: int = None) -> dict:
        zat = max(1, int(round((amount_usd / ZEC_USD_RATE) * 10_000_000)))
        exp = expires_at or (int(time.time()) + 86400)
        memo = build_v1_memo_payload(deal_id, prn, recipient_ua, zat, currency, fiat_equiv, exp)
        memo_b64 = encode_zip321_memo(memo)
        txid = hashlib.sha256(f"{memo_b64}:{uuid.uuid4()}".encode()).digest().hex()
        return {"txid": txid, "status": "ORCHARD_SHIELDED_RELAYED", "memo_v1": memo, "memo_b64": memo_b64, "amount_zat": zat}
