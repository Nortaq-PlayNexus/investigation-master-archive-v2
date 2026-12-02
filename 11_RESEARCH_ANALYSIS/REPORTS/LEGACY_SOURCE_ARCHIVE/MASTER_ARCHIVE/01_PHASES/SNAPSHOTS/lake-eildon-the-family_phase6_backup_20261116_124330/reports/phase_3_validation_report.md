# Phase 3 Validation Report

Generated: 2026-11-15

```json
{
  "generated": "2026-11-15",
  "summary": {
    "errors": 0,
    "warnings": 23,
    "checks": [
      "duplicate_ids",
      "duplicate_entities_heuristic",
      "invalid_foreign_keys",
      "missing_source_references",
      "orphaned_claim_refs",
      "orphaned_entities",
      "page_reference_spotcheck",
      "date_format_check",
      "unsupported_outcome_classification_heuristic",
      "missing_source_metadata",
      "inconsistent_evidence_level_heuristic"
    ]
  },
  "issues": [
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP006-STAGE-CHARGE",
      "message": "date=2004-07 (reported filing)"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP008-STAGE-CHARGE",
      "message": "date=2009 reported"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP008-STAGE-JUDGMENT",
      "message": "date=2009 reported"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP008-STAGE-SENTENCE",
      "message": "date=2009 reported"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP009-STAGE-CHARGE",
      "message": "date=1983-1987 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP009-STAGE-JUDGMENT",
      "message": "date=1983-1987 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP009-STAGE-SENTENCE",
      "message": "date=1983-1987 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP010-STAGE-CHARGE",
      "message": "date=1978-1988 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP010-STAGE-JUDGMENT",
      "message": "date=1978-1988 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP011-STAGE-CHARGE",
      "message": "date=1979-1988 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP011-STAGE-JUDGMENT",
      "message": "date=1979-1988 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP012-STAGE-CHARGE",
      "message": "date=1980-1987 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "date_format_unusual",
      "item": "uit:LP012-STAGE-JUDGMENT",
      "message": "date=1980-1987 offending period reported; conviction date not located"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG001",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG002",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG003",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG004",
      "message": "source partially_addressed not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG005",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG006",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG007",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG008",
      "message": "source open not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG009",
      "message": "source partially_addressed not in registry"
    },
    {
      "severity": "warning",
      "category": "missing_source_ref",
      "item": "EG:EG010",
      "message": "source open not in registry"
    }
  ],
  "corrections_log": [
    {
      "timestamp": "2026-11-15",
      "scope": "Phase 3 deliverable generation",
      "action": "Created/updated Phase 3 reports, registers, cross-references, and JSON datasets from existing verified workspace records.",
      "historical_claim_changed": "no",
      "notes": "No silent correction of historical claims; Creese approval timing noted as excerpt-based clarification already recorded in prior notes/sources (S014)."
    }
  ],
  "counts": {
    "entities": 26,
    "relationships": 24,
    "timeline_events": 17,
    "legal_proceedings": 13,
    "pdr": 14,
    "evidence_gaps": 10,
    "prosecution_gaps": 9,
    "institutional_actions": 7,
    "sources": 15,
    "claims": 13,
    "uit_events": 73
  }
}
```
