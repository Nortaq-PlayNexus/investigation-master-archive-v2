# Positive-control recovery plan

**Purpose:** Close the unresolved independently verified Family-linked institutional-positive-control gap without treating synthetic, metadata-only, placeholder or name-collision material as documentary evidence.

**Status:** Planning only. No search, request, fetch, queue insertion, database write or pilot execution occurred.

## 1. Current control decision

The Phase 2 control set contains:

- `P2-POS-001` and `P2-POS-002`: independently examined **target** positives useful for classifier calibration.
- `P2-POS-003`: explicitly synthetic Kew/Phillip Island gate-path test; not evidence.
- `P2-POS-004`: metadata-only Mayday Hills contextual lead; its current Newhaven wording is defective and does not establish a Newhaven link.
- `P2-NEG-002` and `P2-NEG-003`: placeholder/provenance-deficient controls that cannot be counted as independent documentary negatives.
- `P2-NEG-004`: unverified generic Newhaven ambiguity control, not an independent documentary negative.

**Independent Family-linked institutional positive count remains: `0`.**

## 2. Acceptance standard

A recovered item may be counted as an independent institutional positive only when all of the following are recorded:

1. **Stable identity:** repository/custodian, collection or series, item/exhibit/case identifier, title, creator and date or date range.
2. **Traceable provenance:** exact local capture or lawful source URL, access date, response/content type, hash where a file is examined, and an independent source path.
3. **Target-specific connection:** the record itself or authoritative item-level metadata names a Family-linked person, entity, operation, property, proceeding or institutional role in context.
4. **Institutional context:** the institution or agency is identified; a generic phrase such as “the family” is not enough.
5. **Independence:** the result is not merely copied from a Phase 1 control, a local secondary summary, a synthetic URL, or an unverified excerpt.
6. **Scope statement:** the finding distinguishes record identity, record contents, relationship, allegation and legal outcome.
7. **Reproducibility:** an independent reviewer can locate the same record or metadata route from the recorded identifiers.

A catalogue title alone is an institutional **lead** unless the title itself is the target-specific documentary connection and the identity/provenance tests are satisfied. A name match alone never passes.

## 3. Recovery sequence

### Gate 0 — preservation and authorization

Before any Phase 3 work:

- recheck the protected manifest, canonical register, checkpoint, live databases and classifier hashes;
- preserve the 75 sidecar-unavailable status;
- create a fresh approved before/after observation plan for all protected inputs;
- obtain written approval naming the exact repositories, identifiers and allowed response types;
- keep `resume_authorized=false`, `mass_acquisition_authorized=false`, `deletion_authorized=false` and `pilot_executed=false` unless the operator explicitly changes them.

No control may be recovered by resuming the paused worker or by broad discovery.

### Gate 1 — exact metadata resolution

Resolve the following leads in order, using local registers and official catalogue/collection metadata before any document request:

| Stream | Existing lead | Required first result | Do not count |
|---|---|---|---|
| Corpus Christi / CCI | `P2-NEG-002`; current URL is `example.edu` | Real repository, collection, report title, year, identifier and custodian, or a documented inability to identify the record | The placeholder URL or a generic seminary/annual-report description |
| CTJH | `CTJH.0001.001.0295_2`; `P2-NEG-003` | Actual collection/repository metadata and the local excerpt's path, hash, page and provenance | A placeholder URL, an excerpt without a recoverable source, or the phrase “the family” without target context |
| VPOL / Operation Forest | `P2-COURT-006`, `P2-INST-007` | Stable Victoria Police, PROV or NAA series/item/file identifier and access status | A generic police record, a reported task-force description or an unrelated “Forest” catalogue hit |
| VPRS | VPRS 17369, VPRS 267, VPRS 18069 and related exact item routes | Exact item-level identity plus target-specific contents or official metadata | A series title, guide-level VH reference or name-only VPRS hit |
| Police exhibit | Phase 2 police/court leads and any stable exhibit number found in a lawful court record | Exhibit index/identifier, originating case, creator/date and target-specific exhibit description | A press-kit exhibit mention with no official exhibit chain |
| Royal Commission exhibit | Phase 1/Case Study 35 exhibit leads | Official commission submission/exhibit index, exhibit number, submitting body and target-specific passage or metadata | A generic exhibit label, copied local reference or unlinked PDF name |

If a stream cannot produce a stable identity, it remains `UNRESOLVED` and is not a failed historical proposition.

### Gate 2 — provenance and independence review

For each candidate, create a control worksheet containing:

```text
candidate_id
repository_or_custodian
series_collection
item_case_exhibit_identifier
title_creator_date
source_url_or_local_path
access_date
content_type_and_bytes
sha256_if_file_examined
independent_source_basis
target_specific_passage_or_metadata
institutional_context
record_identity_facts
content_facts
relationship_or_allegation_status
known_limits
disposition
```

The reviewer must record whether the candidate is:

- `SYNTHETIC_CONTROL`
- `METADATA_ONLY_CANDIDATE`
- `INDEPENDENTLY_EXAMINED_TARGET_POSITIVE`
- `INDEPENDENTLY_EXAMINED_INSTITUTIONAL_POSITIVE`
- `NEGATIVE_OR_SCOPE_BOUNDARY`
- `UNRESOLVED_PROVENANCE`

Only the fourth category closes the Phase 2 institutional-positive blocker.

### Gate 3 — limited examination

If separately approved, examine only the named candidate. Record the minimum passage needed to establish:

- the institution or agency;
- the target-specific Family-linked name/entity/event;
- the record's date and context;
- the exact page, folio, exhibit or metadata field;
- any contrary or limiting passage.

Do not infer control, ownership, misconduct, criminality or clinical practice from institutional proximity.

### Gate 4 — independent recheck

A second reviewer should re-open the recorded source route and confirm:

1. the identifier resolves to the same record;
2. the source is not a placeholder or synthetic URL;
3. the target-specific passage is actually present;
4. the classification does not rely on a Kew/Phillip Island name collision;
5. the control remains independent of the source used to nominate it.

If any test fails, downgrade the candidate and preserve the failure reason.

## 4. Candidate-specific recovery actions

### CCI / Corpus Christi

Start from the local Case Study 35 control/register references, not `example.edu`. Identify the real repository and the exact annual-report or institutional record. If no record identity can be recovered, replace the current negative with a clearly labelled synthetic scope test and do not count it as independent.

**Positive test:** an official institutional record must identify a Family-linked person/entity or target-specific historical connection in context. A generic clerical or seminary record is not sufficient.

### CTJH

Resolve `CTJH.0001.001.0295_2` against the originating collection. Reconcile the local excerpt with its source path, hash, page and access history. The phrase “the family” must be distinguished from The Family/Hamilton-Byrne.

**Positive test:** an independently attributable passage identifies the target entity or an exact Family-linked institutional context. Otherwise retain `P2-NEG-003` as provenance-deficient/synthetic boundary material.

### VPOL / Operation Forest

Use the exact search variants and false-positive rules in `P3-A17` and `P3-A18`. Record every unrelated result separately. Prefer stable series/item/file metadata over broad web results.

**Positive test:** an official police/archive record names Operation Forest, a target person/site/entity, or a target-specific exhibit/brief in a traceable institutional context. A reported testimony or generic Victoria Police record does not pass.

### VPRS

Resolve each VPRS lead separately:

- VPRS 17369/P0001/2990, 6616, 8037 and 6676 for Newhaven Kew;
- VPRS 267/P0002/194845 for the civil-case entity;
- VPRS 18069/P0002 and exact VH items for St Paul's/Phillip Island.

**Positive test:** the item-level record must supply a target-specific institutional/person/entity connection. VPRS 18069 remains a Phillip Island stream and cannot be converted into a Kew hospital positive by the word “Newhaven”.

### Police and Royal Commission exhibits

Work backward from a stable case, submission or exhibit identifier. Capture the index metadata first; only then, if approved, inspect the narrow exhibit. Preserve the submitting party, exhibit number, date, source agency and context.

**Positive test:** the official exhibit chain independently identifies the Family-linked subject or institutional connection. An exhibit title, a downloaded filename or a secondary citation alone is not enough.

## 5. Stop and downgrade rules

Stop the candidate and mark `UNRESOLVED_PROVENANCE` if any of these occurs:

- redirect to an unexpected domain or a placeholder domain;
- source identity cannot be tied to the cited item;
- only a generic “family” phrase is present;
- the result is a duplicate of an existing control or secondary claim;
- the document is inaccessible and no stable metadata establishes the target connection;
- Kew/East Kew and Phillip Island cannot be distinguished;
- the item contains allegations but no finding and the proposed classification would imply a finding;
- access would require bypass, credential sharing or restricted-record circumvention;
- the action would modify the live queue/database or reacquire a quarantined sidecar.

## 6. Closure outcomes

The recovery exercise has three valid outcomes:

1. **Blocker closed:** at least one candidate satisfies every acceptance test and is independently rechecked.
2. **Blocker narrowed:** stable institutional metadata is recovered, but contents or target-specific context remain inaccessible.
3. **Blocker retained:** no candidate passes; the absence of a verified positive is reported without inferring that no such record exists.

Until outcome 1 is documented, the classifier may be tested only with the existing target positives and explicitly labelled synthetic/negative boundaries. It must not be described as validated for Family-linked institutional positives.

## 7. Controlling files

- Existing controls: `02_CONTROLS\phase2_positive_controls_20261202.json`, `phase2_negative_controls_20261202.json`
- Existing mocked validation: `02_CONTROLS\phase2_mocked_v7_validation_20261202.json`
- Classification exceptions: `phase2_classification_exceptions.csv`
- Top actions: `phase2_top25_research_actions.csv`
- Dependency graph: `phase2_documentary_dependency_graph.json`

**No recovery action in this plan has been executed.**
