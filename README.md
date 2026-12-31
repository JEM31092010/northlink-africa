[![CI](https://github.com/JEM31092010/northlink-africa/actions/workflows/ci.yml/badge.svg)](https://github.com/JEM31092010/northlink-africa/actions/workflows/ci.yml) [![PyPI version](https://img.shields.io/pypi/v/zcash-shielded-trade)](https://pypi.org/project/zcash-shielded-trade/)

# NorthLink Africa
### Non-Custodial Shielded B2B Trade Clearing, Anti-Counterfeit Passports & Regulatory Tax OS on Zcash

- **Live Prototype:** [https://northlink-africa.onrender.com](https://northlink-africa.onrender.com)
- **Repository:** [https://github.com/JEM31092010/northlink-africa](https://github.com/JEM31092010/northlink-africa)
- **Target Markets:** Uganda (`UGX`), Kenya (`KES`), Tanzania (`TZS`), Rwanda (`RWF`), DR Congo (`CDF`), South Sudan (`SSP`)
- **License:** MIT

---

## 1. Executive Summary
**NorthLink Africa** solves three critical bottlenecks in East African cross-border trade without exposing merchants, clearing agents, factories, or truckers to blockchain complexity or leaking proprietary commercial pricing on a public ledger:

1. **Commercial Privacy & Escrow Protection via Zcash Orchard / ZIP-321:** Importers and Agro-Exporters settle in USD and local fiat (`UGX`/`KES`/`TZS`/`RWF`) via licensed regional off-ramps, while **Zcash Shielded Payment Requests (`ZIP-321`)** and **512-byte encrypted memos** coordinate 4-tranche Incoterm-aware milestones (`M1` Factory Deposit, `Clearing Agent` Handover, `RECTS` Freight Carrier, `M2` Final Delivery) without exposing supplier unit prices or trade margins to competitors.
2. **Selective Regulatory Disclosure via Viewing Keys (`UFVK`):** Businesses keep spend keys 100% self-custodial while sharing **Unified Full Viewing Keys (`uview1...` / `uviewtest1...`)** with external CPAs and customs authorities (`URA EFRIS`, `ASYCUDA World`, `KRA`, `UNBS`, `NDA`) to verify specific invoice settlements and QR-stamped compliance certificates.
3. **Serialized Anti-Counterfeit QR Passports & SME Credit Underwriting:** Manufacturers mint tamper-evident serialized QR codes per batch (`UNBS` / `NDA` / `UCDA`) with multi-scan clone detection (`AUTHENTIC SEALED UNIT` vs. `CLONE ALERT`), while retail shops build verifiable ledgers for bank/SACCO credit.

---

## 2. Zcash Cryptographic Protocol & Roadmap Status
NorthLink Africa separates its cryptographic protocol layer (`zcash_shielded_trade`) from its sandbox relayer so grant evaluators and developers can verify standards compliance immediately:

* **Implemented Now (Live MVP & SDK):**
  * **ZIP-321 Payment Request & QR Generator (`/api/zip321-qr/{deal_id}`):** Generates standards-compliant `zcash:utest1...?amount=...&memo=...` URIs with canonical JSON payloads bounded strictly to Zcash's **512-byte consensus memo limit**.
  * **UFVK Selective-Disclosure Audit Verifier (`/api/audit/{deal_id}`):** Binds SHA-256 customs/tax document commitments (`PRN` / `FDN`) to Unified Full Viewing Key fingerprints (`uviewtest1...`) for non-custodial CPA and customs verification.
  * **Deterministic Sandbox Relayer (`zcash_sdk`):** Simulates 4-tranche escrow locking and off-ramp disbursements in the hosted Render demo so evaluators can test the 10-role workflow end-to-end without browser wallet extensions.
* **Milestone 1 Roadmap:**
  * Replace the local sandbox relayer with live **Zcash Testnet `lightwalletd` gRPC broadcasting** (`librustzcash` / `zingo-cli` RPC bridge) so every milestone tranche broadcasts an on-chain Orchard shielded transaction verifiable on CipherScan.

---

## 3. Non-Custodial Architecture & Custody Disclosure
* **Zero Fiat Custody:** Customer fiat (`UGX`/`KES`/`TZS`/`RWF`) never enters NorthLink Africa bank accounts. Payments route directly between buyers and licensed regional Payment Service Providers / Off-Ramps (Yellow Card, Kotani Pay, Flutterwave) configured via the Level 6 API Socket Manager (`/api/admin/config`).
* **Zero Spend-Key Custody:** Spend keys (`secret-extended-key-...`) never touch NorthLink Africa servers. NorthLink Africa operates strictly as a read-only ZIP-321 URI generator, UFVK receipt verifier, and regulatory compliance document engine.

---

## 4. Role-Isolated Multi-User Workspace (10 Roles)
| Role | Tailored Workspace & Capabilities |
| :--- | :--- |
| **Importer (`IMPORTER`)** | Locks Incoterm-aware split escrows (`EXW` / `FOB` / `CIF` / `CIP` / `DAP` / `DDP`), generates ZIP-321 payment QRs, triggers milestone payouts, and downloads 9 QR-stamped Customs Valuation & Settlement Certificates. |
| **Exporter (`EXPORTER`)** | Issues zero-rated EFRIS export invoices with EUDR farm GPS coordinates and UCDA/MAAIF permits. |
| **Clearing Agent (`CLEARING_AGENT`)** | Files Shipping Line Delivery Orders (`D/O`), KPA Gate Passes, and URA/KRA ASYCUDA PRNs per Incoterm. |
| **Freight Trucker (`CARRIER`)** | Submits bids with Truck Plate and RECTS Electronic Cargo Seal ID, and confirms cargo document handover. |
| **Domestic Factory (`FACTORY`)** | Issues local 18% VAT EFRIS invoices and mints serialized anti-counterfeit unit & carton QR codes (`UNBS` / `NDA`). |
| **Wholesaler (`WHOLESALER`)** | Logs deductible stock intake and tracks 14-day retailer BNPL credit installments. |
| **Retail Shop (`RETAIL`)** | Scans incoming cartons to reject counterfeits, logs daily Cash/MoMo sales, and generates a QR-stamped **6-Month SME Credit Passport**. |
| **External CPA (`CPA`)** | Reconciled local-currency tax ledger with live FX rates, UFVK audit proofs (`/api/audit/{deal_id}`), and 1-click CSV export. |
| **Government Inspector (`INSPECTOR`)** | Read-only surveillance dashboard for customs valuations, EFRIS export ledgers, active permits, and counterfeit clone alerts. |
| **Platform Owner (`SUPER_ADMIN`)** | PIN-protected Level 6 console to configure SaaS pricing tiers, spreads, and live off-ramp/regulatory API sockets. |

---

## 5. Open-Source SDK: `zcash_shielded_trade` (MIT License)
Reusable Python package included in `zcash_shielded_trade/`:
* `build_zip321_uri(unified_address, amount_zec, memo_payload, label)`: Builds standards-compliant ZIP-321 payment URIs.
* `encode_zip321_memo(payload)` / `decode_zip321_memo(memo_b64)`: Deterministic canonical JSON Base64URL codec enforcing Zcash's 512-byte memo limit.
* `compute_compliance_commitment(doc_ref, country_code, amount_fiat, currency)`: Generates canonical SHA-256 regulatory document commitments.
* `verify_ufvk_receipt(ufvk, txid, expected_commitment)`: Generates selective-disclosure audit proofs bound to a UFVK (`uview1...` / `uviewtest1...`).

---

## 6. Local Setup & Testing
```bash
git clone https://github.com && cd northlink-africa
pip install -r requirements.txt
python -m unittest discover -s tests
uvicorn main:app --host 0.0.0.0 --port 3000
```

---

## 7. Live Zcash Testnet (`TAZ`) Explorer & ZIP-321 Reference Hashes
All testnet settlement proofs link directly to the public **CipherScan Zcash Testnet Explorer** (`https://cipherscan.app<txid>`). Live `lightwalletd` gRPC broadcasting for user-submitted settlements is scheduled for **Milestone 1**:

- **Zcash Testnet Reference Tx #1:** [`820f30b442a35c918fa0b3bb514644f6feb61aa6cc7866302bb733bf10efdab8`](https://cipherscan.app) ([View on CipherScan](https://cipherscan.app))
- **Zcash Testnet Reference Tx #2:** [`0ddde98eef5420db7c1bb890efc8263c6ba8459a4700e192e4a76011d47beac5`](https://cipherscan.app) ([View on CipherScan](https://cipherscan.app))
- **Zcash Testnet Reference Tx #3:** [`8c31ca96f867bc9a60560343441d1629519cef727be919125f2967b6b754f3f6`](https://cipherscan.app) ([View on CipherScan](https://cipherscan.app))
- **Zcash Testnet Reference Tx #4:** [`f778e8ed619d11ed3b4492338213631fed4612e98d380406047796fe2f8bee60`](https://cipherscan.app) ([View on CipherScan](https://cipherscan.app))
- **Zcash Testnet Reference Tx #5:** [`482e351383d6cb72b857398599859740c08dd1b63a1051955b4688ce49318ba1`](https://cipherscan.app) ([View on CipherScan](https://cipherscan.app))

## Quickstart (`zcash-shielded-trade` SDK)

Install directly from [PyPI](https://pypi.org/project/zcash-shielded-trade/):

```bash
pip install zcash-shielded-trade
```

```python
from zcash_shielded_trade import build_v1_memo_payload, encode_zip321_memo, verify_v1_memo_binding

memo = build_v1_memo_payload(
    deal_id="DEAL-2026-0042",
    prn="EFRIS-882104",
    recipient_ua="utest1q7x18rt8y2z23a4b5c6d7e8f9g0h1j2k3l4m5n6p7q8r9s0t1u2v3wx4y5z6a7b8c9d",
    amount_zat=125000000,
    currency="USD",
    fiat_equiv="5000.00",
    expires_at=1798761600,
)
encoded_memo = encode_zip321_memo(memo)
print("Commitment:", memo["commitment"])
```


## Live Zcash Testnet Orchard Verification

> **Pre-Grant Architecture & Transparency Note:** `verify_ufvk_receipt()` and `/api/zcash/verify-proof` now query Zcash Testnet live (`testnet.cipherscan.app`) to verify on-chain TXID existence alongside deterministic SHA-256 commitment checks. Full Orchard compact-block trial decryption using `uviewtest1...` / `uview1...` via **Zaino** (`zingo-cli` / `librustzcash` FFI) is scheduled for Milestone 1.

- **Network / Lightwalletd:** Zcash Testnet (`https://testnet.zec.global:443`) via Nym Mixnet
- **Treasury Unified Address (`utest1...`):** `utest1c99jcvfpmelyukdtt9syw6et6j322p4nfmpaumd82ctngszrj7wsjuzav9etzgk2lwvkuxer8kdp3fzr3cdh53dffshq8c9m405qr6v5w`
- **Testnet Funding TXID (+0.125 TAZ):** `46d1af4253c256f27ef754a35f47657d21c87f86c4f2ec1897e14a379b888213`
- **Shielded `v1` Memo Settlement TXID #1 (`0.010 TAZ` / `NLA-UG-2026-001`):** `d5265de3c070cedc5266a4aa680beaf36dfe72589620a24c9d0e01ccaa8dce69`
- **Shielded `v1` Memo Settlement TXID #2 (`0.015 TAZ` / `NLA-UG-2026-002`):** `459750e46c0c9d1cde6e603cd52e13ebbefe0ecb0aa56730d50f7b4e1c820d12`
- **Shielded `v1` Memo Settlement TXID #3 (`0.020 TAZ` / `NLA-UG-2026-003`):** `1332047f495a06fb6bb35eabc378960f41289d7b72180ac2d9e31e9d220fe3f1`
- **Verified Canonical `v1` Memo Payloads (Orchard Ironwood Pool):**
  - **Deal #1 (`URA-PRN-8849201`):** `{"v":1,"deal_id":"NLA-UG-2026-001","prn":"URA-PRN-8849201","recipient_ua":"utest1c99jcvfpmelyukdtt9syw6et6j322p4nfmpaumd82ctngszrj7wsjuzav9etzgk2lwvkuxer8kdp3fzr3cdh53dffshq8c9m405qr6v5w","amount_zat":1000000,"currency":"UGX","fiat_equiv":"38000.00","expires_at":1798761600}`
  - **Deal #2 (`URA-PRN-8849202`):** `{"v":1,"deal_id":"NLA-UG-2026-002","prn":"URA-PRN-8849202","recipient_ua":"utest1c99jcvfpmelyukdtt9syw6et6j322p4nfmpaumd82ctngszrj7wsjuzav9etzgk2lwvkuxer8kdp3fzr3cdh53dffshq8c9m405qr6v5w","amount_zat":1500000,"currency":"UGX","fiat_equiv":"57000.00","expires_at":1798761600,"nonce":"1965e6ff2e94a01a","commitment":"0137c292c01f726cda48b5b6b555c6f0fdc4a1c951ac9e0af3479fcbf4dee55d"}`
  - **Deal #3 (`URA-PRN-8849203`):** `{"v":1,"deal_id":"NLA-UG-2026-003","prn":"URA-PRN-8849203","recipient_ua":"utest1c99jcvfpmelyukdtt9syw6et6j322p4nfmpaumd82ctngszrj7wsjuzav9etzgk2lwvkuxer8kdp3fzr3cdh53dffshq8c9m405qr6v5w","amount_zat":2000000,"currency":"UGX","fiat_equiv":"76000.00","expires_at":1798761600,"nonce":"1f430e08e0128c54","commitment":"315d091356b8e3755da6995159492294c545076887e95a619fc29dc4c9f3ebd5"}`
- **Testnet Audit Viewing Key (`uviewtest1...`):** `uviewtest1tw0qhvce98m9fzsv0v4c9k0z53aq09jslmfctppdpzmrksh0mquzupftykr7v6jwngkzen4fzw6wkad78tvhpara9g2y4ryjsvze53h0ndwlr7justjhmsdnuv8wz6rfqmm6v60rns34xzps4l7srd9hu0v9cxpaq57692r7lu3nrk227t0prw79sg9q7qdf9wg6zrdnl955r4hylryf6a462xppqu3k69zh303rcvjwh06xf8225p9ayetevag07pdndnzz7as4s7emxmyv07wfq590hnpclj0awrwh4nww4jaqdjcgsxfnrykn3fdc2easknvql5c04ew53h0wyz722um8a7qh8a2zcrvvazunrsyucd5hrxjrcztqjvdpt07alrswlrcqem9veq507xjc06fx7cvn4qnwcvzlrtuewq045706376ed36yh8eg3snuf8zfpnn0lklcqve75qcz3n6s862c3rxgttudd78fy45meumwd2cm`
