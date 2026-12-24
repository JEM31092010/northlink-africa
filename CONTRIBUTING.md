# Contributing to NorthLink Africa

We follow Zcash engineering conventions modeled on `librustzcash`.

## Workflow
- Fork the repo and create a feature branch (`feat/zip321-parser` or `fix/ufvk-audit`).
- Write clear imperative commit messages and unit tests.
- Never commit spend keys (`secret-extended-key-test...`), seeds, or secrets.
- All payment flows must remain strictly non-custodial using ZIP-321 URIs and Unified Full Viewing Keys (UFVK).
