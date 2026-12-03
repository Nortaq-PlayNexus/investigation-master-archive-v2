# Master index

This is the controlled index layer. It contains schemas and mechanical
source/document registers built after migration review. Register rows reference
canonical IDs and source/document IDs; they do not duplicate source files.

The current `sources.csv` and `documents.csv` pass is limited to provenance,
paths, hashes, and migration status. Entity, claim, relationship, event,
evidence-item, and case registers remain gated for substantive review.

- `REGISTERS` — approved CSV/JSONL registers.
- `SCHEMAS` — field definitions and controlled values.
- `INDEXES` — generated navigation indexes and reconciliation summaries.
