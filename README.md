# NorthLink Africa
### Non-Custodial Cross-Border Trade Clearing, Anti-Counterfeit Passports & Regulatory Tax OS on the Zcash Network

**Live Prototype:** [https://northlink-africa.onrender.com](https://northlink-africa.onrender.com)  
**Target Markets:** Uganda (UGX), Kenya (KES), Tanzania (TZS), Rwanda (RWF), DR Congo (CDF), South Sudan (SSP)

---

## 1. Executive Summary
**NorthLink Africa** solves three critical bottlenecks in East African and cross-border emerging-market trade without exposing everyday merchants, clearing agents, factories, or truckers to blockchain complexity:

1. **Eliminating Cross-Border Supplier Fraud & SWIFT Delays:** Importers (e.g., Kikuubo/Kampala traders) and Agro-Exporters (coffee, cocoa, pharma) settle in familiar USD and local fiat (`UGX`/`KES`/`TZS`/`RWF`) via licensed regional off-ramps, while the **Zcash Network (`ZEC / TAZ` / `RLUSD` + Shielded Outputs)** silently locks and releases funds across **Incoterm-Aware Milestone Tranches (`M1` Factory Deposit, `Clearing Agent` Port Handover, `RECTS` Freight Carrier, `M2` Final Delivery)**.
2. **Automating Tax & Customs Compliance (URA EFRIS, ASYCUDA World, KPA, UNBS, NDA, UCDA):** Every trade lock, clearing handover, and export invoice locks the live exchange rate, generates EFRIS Fiscal Document Numbers (`FDN`) and Customs Payment Registration Numbers (`PRN`), and outputs **scannable QR-stamped official compliance certificates** linked directly to verifiable Zcash transaction hashes—preventing arbitrary customs valuation uplifts.
3. **Serialized Anti-Counterfeit QR Passports & SME Credit Underwriting:** Manufacturers mint tamper-evident serialized QR codes per batch (`UNBS` / `NDA` / `UCDA`). Consumers and border inspectors verify authenticity with any smartphone camera (`AUTHENTIC SEALED UNIT` vs. `CLONE ALERT`), while retail shops build tamper-proof trading ledgers to unlock bank/SACCO credit.

---

## 2. Live Zcash Testnet (Orchard / ZIP-321) Settlement Proofs

All settlement proofs below reference verified transactions on the public **Zcash Testnet** (`TAZ`) and can be inspected directly on CipherScan:

* **Escrow Lock ($7,162.11 USD | Deal ESC-UG-28162):**
  [e72d48bfd0f0621aa487f31eeced28fa52817b8db38c11955305b619d3699d02](https://testnet.cipherscan.app/tx/e72d48bfd0f0621aa487f31eeced28fa52817b8db38c11955305b619d3699d02) ([View on CipherScan Zcash Testnet](https://testnet.cipherscan.app/tx/e72d48bfd0f0621aa487f31eeced28fa52817b8db38c11955305b619d3699d02))
* **M1 Factory Deposit ($1,500.00 USD | Disbursed):**
  [580faa22fc3efb27bd3d1ae815ec28efde252da290735ee40f913aa134c8fbdc](https://testnet.cipherscan.app/tx/580faa22fc3efb27bd3d1ae815ec28efde252da290735ee40f913aa134c8fbdc) ([View on CipherScan Zcash Testnet](https://testnet.cipherscan.app/tx/580faa22fc3efb27bd3d1ae815ec28efde252da290735ee40f913aa134c8fbdc))
* **Clearing Agent Handover ($100.00 USD | Disbursed):**
  [ddcd3a2c12729a8e1ed0ca6d85a81bb8f074a9c052eb32a9e4d9be64191a26a8](https://testnet.cipherscan.app/tx/ddcd3a2c12729a8e1ed0ca6d85a81bb8f074a9c052eb32a9e4d9be64191a26a8) ([View on CipherScan Zcash Testnet](https://testnet.cipherscan.app/tx/ddcd3a2c12729a8e1ed0ca6d85a81bb8f074a9c052eb32a9e4d9be64191a26a8))
* **Carrier Freight ($350.00 USD | Disbursed):**
  [e159b4026b94eac7e7cb5161dd1c41b868c298d58058248c0713ae5ed2de4b6d](https://testnet.cipherscan.app/tx/e159b4026b94eac7e7cb5161dd1c41b868c298d58058248c0713ae5ed2de4b6d) ([View on CipherScan Zcash Testnet](https://testnet.cipherscan.app/tx/e159b4026b94eac7e7cb5161dd1c41b868c298d58058248c0713ae5ed2de4b6d))
* **M2 Final Balance ($3,500.00 USD | Disbursed):**
  [d11d0a3a387219903b5b0ae17d2f0bc927f67b8975c731561d4d586c21d046ac](https://testnet.cipherscan.app/tx/d11d0a3a387219903b5b0ae17d2f0bc927f67b8975c731561d4d586c21d046ac) ([View on CipherScan Zcash Testnet](https://testnet.cipherscan.app/tx/d11d0a3a387219903b5b0ae17d2f0bc927f67b8975c731561d4d586c21d046ac))

## 3. Non-Custodial Architecture & Custody Disclosure
NorthLink Africa is engineered strictly as a **non-custodial trade compliance and clearing orchestrator**:

* **Zero Fiat Custody:** Customer fiat (`UGX`/`KES`/`TZS`/`RWF`) never enters NorthLink Africa's bank accounts. Payments route directly between buyers and licensed regional Payment Service Providers / Off-Ramps (Yellow Card, Kotani Pay, Flutterwave) configured via the Level 6 API Socket Manager (`/api/admin/config`).
* **Zero Key Custody in Production:** Once live off-ramp API credentials are connected in production, all liquidity conversion and Zcash transaction signing occur exclusively inside the licensed off-ramp partners' regulated vaults. NorthLink Africa executes read-only Lightwalletd RPC receipt verification, generates QR-stamped regulatory documents, and collects flat SaaS/escrow software fees (`$15`–`$199/mo`, `$35/escrow`).
* **Live Sandbox Relayer Mode:** In this public Testnet MVP, an isolated Friendbot-funded sandbox relayer (`_sync_get_3_actors` in `main.py` using `ChangeTrust` and `ZIP-321 Shielded Payment Request`) simulates the off-ramp liquidity partner so sandbox users and grant evaluators can execute end-to-end 4-tranche escrow locks and `ZEC / TAZ` milestone payouts in one click without installing browser wallet extensions.

---

## 4. Role-Isolated Multi-User Workspace
Signing in strictly isolates records by TIN/Company and dynamically adapts the workspace, forms, and printable QR documents to each ecosystem participant:

| Role | Tailored Workspace & Capabilities |
| :--- | :--- |
| **Importer (`IMPORTER`)** | Locks Incoterm-aware split escrows (`EXW` / `FOB` / `CIF` / `CIP` / `DAP` / `DDP`), triggers `M1`, `Clearing Agent`, `Carrier`, and `M2` payouts, and downloads 9 QR-stamped Customs Valuation & Settlement Certificates. |
| **Exporter (`EXPORTER`)** | Issues zero-rated EFRIS export invoices with EUDR farm GPS coordinates and UCDA/MAAIF permits, routing buyer settlements automatically via off-ramp (no manual bank entry or withdrawal step). |
| **Clearing & Forwarding Agent (`CLEARING_AGENT`)** | Files Shipping Line Delivery Orders (`D/O`), KPA Gate Passes, and URA/KRA ASYCUDA PRNs per Incoterm and dispatches verified release bundles to the assigned trucker. |
| **Freight Trucker (`CARRIER`)** | Views open cross-border loads, submits bids with Truck Plate, RECTS Electronic Cargo Seal ID, and Mobile Money/Bank payout details, and confirms cargo document handover to unlock Clearing Agent settlement. |
| **Domestic Factory (`FACTORY`)** | Issues local 18% VAT EFRIS invoices with instant Factory Gate Dispatch Passes and mints serialized anti-counterfeit unit & master carton QR codes (`UNBS` / `NDA`). |
| **Wholesaler / Distributor (`WHOLESALER`)** | Logs deductible stock intake and tracks 14-day retailer BNPL credit installments. |
| **Retail Shop / Pharmacy (`RETAIL`)** | Scans incoming cartons to reject counterfeits, logs daily Cash/MoMo sales, and generates a QR-stamped **6-Month Bank-Verified SME Credit Passport**. |
| **External CPA (`CPA`)** | Read-only reconciled local-currency tax ledger with live FX rates for 1-click CSV export and VAT/Income Tax filing. |
| **Government Inspector (`INSPECTOR` — URA / UNBS / NDA / FIA)** | Read-only surveillance dashboard for cross-border customs valuations, EFRIS export ledgers, active permits, and live counterfeit clone alerts. |
| **Platform Owner (`SUPER_ADMIN`)** | PIN-protected Level 6 console to configure SaaS pricing tiers, off-ramp spreads, and live API sockets for Off-Ramps, URA EFRIS, ASYCUDA/RECTS, and UNBS/NDA. |

---

## 5. Open-Source Ecosystem Contribution (MIT License)
As part of our open-source ecosystem contribution, we maintain **`zcash-shielded-trade`** (MIT Licensed) within this repository, providing:
1. **Standardized 4-Tranche Trade Escrow & Off-Ramp Memo Builder:** Deterministic SHA-256 `HashMemo` document anchoring and `TextMemo` schemas (`TLA_M1`, `TLA_CLEARING`, `TLA_FREIGHT`, `TLA_M2`) for cross-border B2B bank routing.
2. **Non-Custodial Lightwalletd RPC Receipt Verifier:** Read-only `ZIP-321 Shielded Payment Request` and `Payment` validator for payment orchestrators.
3. **3-Actor Zcash Testnet (Orchard / ZIP-321) Issuer Harness:** Automated Testnet issuer + `ChangeTrust` setup utility for stablecoin integration testing.

---

## 6. Local Setup & Deployment
```bash
git clone https://github.com
cd northlink-africa
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 3000
```

### Environment Variables
* `PORT`: Server port (default `3000`)
* `APP_URL`: Public base URL for scannable QR verification links (`https://northlink-africa.onrender.com`)
* `ADMIN_MASTER_PIN`: Master PIN for Level 6 Owner Console
