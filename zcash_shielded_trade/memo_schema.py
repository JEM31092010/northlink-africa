import hashlib, json, secrets
from . import MAX_ZCASH_MEMO_BYTES

MEMO_SCHEMA_V1_SPEC = {"version": 1, "max_bytes": MAX_ZCASH_MEMO_BYTES, "required_fields": ["v", "deal_id", "prn", "recipient_ua", "amount_zat", "currency", "fiat_equiv", "expires_at", "nonce", "commitment"], "hash_algorithm": "sha256"}

def _canonical_bytes(p):
    return json.dumps({k: v for k, v in p.items() if k != "commitment"}, sort_keys=True, separators=(",", ":")).encode("utf-8")

def build_v1_memo_payload(deal_id, prn, recipient_ua, amount_zat, currency, fiat_equiv, expires_at, nonce=None):
    if not recipient_ua.startswith(("u1", "utest1")):
        raise ValueError("recipient_ua must be a shielded Unified Address")
    if int(amount_zat) <= 0:
        raise ValueError("amount_zat must be positive")
    p = {"v": 1, "deal_id": deal_id, "prn": prn, "recipient_ua": recipient_ua, "amount_zat": int(amount_zat), "currency": currency.upper(), "fiat_equiv": str(fiat_equiv), "expires_at": int(expires_at), "nonce": nonce or secrets.token_hex(8)}
    p["commitment"] = hashlib.sha256(_canonical_bytes(p)).hexdigest()
    if len(json.dumps(p, sort_keys=True, separators=(",", ":")).encode("utf-8")) > MAX_ZCASH_MEMO_BYTES:
        raise ValueError("v1 memo exceeds 512 bytes")
    return p

def verify_v1_memo_binding(memo_payload, expected_deal_id, expected_recipient_ua, settled_amount_zat, settled_at, used_nonces=None):
    for f in MEMO_SCHEMA_V1_SPEC["required_fields"]:
        if f not in memo_payload:
            raise ValueError(f"missing_required_field:{f}")
    expected_hash = hashlib.sha256(_canonical_bytes(memo_payload)).hexdigest()
    if memo_payload["commitment"] != expected_hash:
        raise ValueError("commitment_hash_mismatch")
    if memo_payload["deal_id"] != expected_deal_id:
        raise ValueError("cross_deal_memo_substitution")
    if used_nonces and memo_payload["nonce"] in used_nonces:
        raise ValueError("reused_memo_nonce_replay")
    if memo_payload["recipient_ua"] != expected_recipient_ua:
        raise ValueError("wrong_recipient_ua")
    if int(settled_amount_zat) < int(memo_payload["amount_zat"]):
        raise ValueError("amount_underpayment_mismatch")
    if int(settled_at) > int(memo_payload["expires_at"]):
        raise ValueError("expired_payment_request")
    return {"verified": True, "schema_version": 1, "deal_id": expected_deal_id, "commitment": expected_hash, "nonce": memo_payload["nonce"]}
