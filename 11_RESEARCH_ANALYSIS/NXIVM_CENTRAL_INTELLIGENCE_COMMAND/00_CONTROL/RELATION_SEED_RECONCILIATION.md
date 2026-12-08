# Operational relation-seed reconciliation

The first initialization snapshot was generated before the operational
cross-index preserved duplicate relation-register rows separately. It contained
29 unique relation keys. The existing canonical `NXIVM_EFTA_RELATION_REGISTER`
contains 45 rows.

On 2026-12-08, only the newly created SQLite projection rows with
`source_batch_id=BASELINE-NXIVM-EFTA` were rebuilt from that unchanged
canonical register. The current operational database contains all 45 rows.
No source file, canonical register, original PDF, or existing report was
changed. The later manual register snapshot records the reconciled state.
