# Consolidated Registers

These registers are derived from the migration manifest and preserved canonical registers. They are navigation and audit layers, not replacements for the original phase records.

- `PHASE_MASTER_REGISTER.csv`: normalized phase coverage and migration status.
- `SOURCE_REGISTER.csv`: one row per migrated or source-only file record.
- `EVIDENCE_REGISTER.csv`: file-level evidence inventory with conservative verification states.
- `DUPLICATE_CONFLICT_REGISTER.csv`: exact duplicate groups and conflict status.
- `EXCLUSION_REGISTER.csv`: discovered files not copied in the first pass, with reasons.
- `ENTITY_REGISTER.csv`, `ALLEGATION_REGISTER.csv`, `RELATIONSHIP_REGISTER.csv`, `CLAIM_SOURCE_CROSSREF.csv` and `TIMELINE_REGISTER.json`: inherited semantic registers copied from the canonical workspace.

No row in these registers authorizes a new factual claim. Unverified allegations, unresolved identity links and missing primary records retain their inherited uncertainty status.
