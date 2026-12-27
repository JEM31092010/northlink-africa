# Security Policy

## Key Custody & Viewing Key Handling
- **Non-Custodial Architecture:** `zcash_shielded_trade` never generates, stores, or transmits Zcash spend keys (`usk`). All signing occurs client-side in user-controlled wallets (YWallet / Zashi).
- **Ephemeral UFVK Verification:** Unified Full Viewing Keys (`uview1...`, ZIP-316) submitted for single-deal audit verification are processed strictly in volatile memory and are never persisted to disk or database.

## Reporting a Vulnerability
Please report security issues privately via GitHub Security Advisories on `JEM31092010/northlink-africa` rather than opening a public issue.
