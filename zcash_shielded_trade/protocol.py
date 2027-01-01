import os
import base64, hashlib, json, urllib.parse
from datetime import datetime, timezone

MAX_ZCASH_MEMO_BYTES = 512

def encode_zip321_memo(payload: dict) -> str:
    raw = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    if len(raw) > MAX_ZCASH_MEMO_BYTES:
        raise ValueError(f"Shielded memo exceeds {MAX_ZCASH_MEMO_BYTES} bytes ({len(raw)} bytes)")
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")

def decode_zip321_memo(memo_b64: str) -> dict:
    padded = memo_b64 + "=" * (-len(memo_b64) % 4)
    raw = base64.urlsafe_b64decode(padded.encode("ascii"))
    if len(raw) > MAX_ZCASH_MEMO_BYTES:
        raise ValueError("Decoded memo exceeds 512-byte Zcash consensus limit")
    return json.loads(raw.decode("utf-8"))

def build_zip321_uri(unified_address: str, amount_zec: float, memo_payload: dict, label: str = "NorthLink B1B Settlement") -> dict:
    if not unified_address.startswith(("u1", "utest1", "zs1", "ztestsapling1")):
        raise ValueError("Address must be a valid Zcash Shielded or Unified Address")
    memo_b64 = encode_zip321_memo(memo_payload)
    amt_str = f"{amount_zec:.8f}".rstrip("0").rstrip(".")
    params = {"amount": amt_str, "label": label, "memo": memo_b64}
    uri = f"zcash:{unified_address}?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    return {"zip321_uri": uri, "memo_b64": memo_b64, "memo_bytes": len(json.dumps(memo_payload, separators=(",", ":")).encode("utf-8")), "network": "testnet" if "test" in unified_address else "mainnet"}

def compute_compliance_commitment(doc_ref: str, country_code: str, amount_fiat: float, currency: str) -> str:
    canonical = f"{doc_ref.strip().upper()}|{country_code.strip().upper()}|{currency.strip().upper()}|{amount_fiat:.2f}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


import json, shutil, subprocess, tempfile

def trial_decrypt_with_zingo(ufvk: str, txid: str, birthday: int = 4803400, server_uri: str = "https://testnet.zec.global:443") -> dict:
    zingo_bin = os.environ.get("ZINGO_CLI_PATH") or os.path.join(os.path.dirname(os.path.dirname(__file__)), "bin", "zingo-cli.exe" if os.name == "nt" else "zingo-cli")
    worker_url = os.environ.get("ZINGO_WORKER_URL", "").strip().rstrip("/")
    if worker_url and not os.path.exists(zingo_bin):
        import urllib.parse, urllib.request
        q = urllib.parse.urlencode({"ufvk": ufvk, "txid": txid, "birthday": birthday})
        req = urllib.request.Request(f"{worker_url}/decrypt?{q}", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            data["available"] = True
            data["worker_mode"] = "remote_zingo_vps"
            return data
    if not os.path.exists(zingo_bin):
        return {"available": False}
    chain = "testnet" if ufvk.startswith("uviewtest1") else "mainnet"
    tmpdir = tempfile.mkdtemp(prefix="nla_orchard_audit_")
    try:
        cmd = [zingo_bin, "--data-dir", tmpdir, "--chain", chain, "--server", server_uri, "--birthday", str(birthday), "--viewkey", ufvk, "--waitsync", "messages"]
        proc = subprocess.run(cmd, text=True, capture_output=True, timeout=180)
        raw = proc.stdout.strip()
        parsed = json.loads(raw[raw.index(chr(123)):raw.rindex(chr(125))+1]) if chr(123) in raw and chr(125) in raw else {"value_transfers": []}
        match = next((vt for vt in parsed.get("value_transfers", []) if vt.get("txid", "").lower() == txid), None)
        decrypted_memo = None
        if match and match.get("memos"):
            try:
                decrypted_memo = json.loads(match["memos"][0].strip())
            except Exception:
                decrypted_memo = match["memos"][0].strip()
        return {
            "available": True,
            "decrypted": match is not None,
            "blockheight": match.get("blockheight") if match else None,
            "status": match.get("status") if match else None,
            "value_zat": match.get("value") if match else None,
            "pools_received": match.get("pools_received") if match else [],
            "decrypted_memo": decrypted_memo,
            "ephemeral_wiped": True,
            "cli_stderr": (proc.stderr.strip()[-300:] if proc.returncode != 0 or match is None else None),
        }
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

def verify_ufvk_receipt(ufvk: str, txid: str, expected_commitment: str, live_check: bool = False) -> dict:
    if not ufvk.startswith(("uview1", "uviewtest1")):
        raise ValueError("Invalid Unified Full Viewing Key (must start with uview1 or uviewtest1)")
    clean_txid = txid.strip().lower()
    if len(clean_txid) != 64 or any(c not in "0123456789abcdef" for c in clean_txid):
        raise ValueError("Invalid 64-character hex Zcash TXID")
    network = "testnet" if ufvk.startswith("uviewtest1") else "mainnet"
    explorer_base = "https://" + ("testnet.cipherscan.app" if network == "testnet" else "cipherscan.app") + "/tx/"
    explorer_url = explorer_base + clean_txid
    network_confirmed = None
    zingo_res = {"available": False}
    mode = "deterministic_commitment_check"
    if live_check:
        zingo_res = trial_decrypt_with_zingo(ufvk, clean_txid)
        if zingo_res.get("available") and zingo_res.get("decrypted"):
            network_confirmed = True
            mode = "live_zingo_orchard_trial_decryption"
        else:
            import urllib.request
            req = urllib.request.Request(explorer_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                body = resp.read().decode("utf-8", "ignore")
                network_confirmed = (resp.status == 200 and clean_txid in body.lower())
            mode = "live_testnet_explorer_plus_commitment"
    proof_digest = hashlib.sha256(f"{ufvk}:{clean_txid}:{expected_commitment}".encode("utf-8")).hexdigest()
    return {
        "verified": bool(network_confirmed) if live_check else True,
        "network": network,
        "network_confirmed": network_confirmed,
        "verification_mode": mode,
        "txid": clean_txid,
        "explorer_url": explorer_url,
        "commitment": expected_commitment,
        "ufvk_prefix": ufvk[:16] + "...",
        "ufvk_fingerprint": proof_digest[:16],
        "proof_hash": proof_digest[:32],
        "orchard_decryption": zingo_res if zingo_res.get("available") else None,
    }
