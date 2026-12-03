# Identifier allocation register schema

`identifier_allocation_register.csv` records permanent IDs assigned by the
mechanical source/document pass.

| Field | Meaning |
|---|---|
| `record_id` | Allocated permanent ID. |
| `record_type` | `SOURCE` or `DOCUMENT`; no entity IDs are allocated here. |
| `source_inventory_id` | Inventory row used as the allocation anchor. |
| `source_sha256` | Hash anchoring the allocation to the preserved row. |
| `allocation_basis` | Deterministic rule used for allocation. |
| `allocation_status` | Active or preserved historical allocation state. |
| `allocated_utc` | Allocation audit timestamp. |
| `notes` | Limits and duplicate-preservation note. |
