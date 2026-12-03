# Whole-PC next-batch review and preparation

- **Checkpoint:** `2026-12-03`
- **Status:** **PREPARED — NOT APPROVED FOR MIGRATION**
- **Operation:** read-only classification and SHA-256 comparison
- **Source mutation:** none
- **Archive copies:** `0`
- **Canonical register rows or IDs allocated:** `0`
- **Migration manifest:** not created
- **Prepared map:** `13_ACQUISITION_LOGS/PROVENANCE/WHOLE_PC_NEXT_BATCH_REVIEW_MAP_2026-12-03.csv`

This review preserves the Phase 1 scope authority at
`C:\Users\PlayNexus\investigation-master-archive\PHASE1_SCOPE_REGISTER.csv`.
The map is a review aid, not a migration authorization. No filename was
interpreted as an identity, claim, event, or evidence classification.

## Investigation workspaces

### `investigation-hq`

The Phase 1 inventory contains **5,118** files: **359** provisional
candidates and **4,759** exclude-default files. The candidate set is an
application workspace consisting of source code, tests, operational
documentation, configuration examples, logs, migration/readiness reports,
databases, and runtime artifacts.

The read-only SQLite probe found:

| Probe | Rows |
|---|---:|
| `files` | 3,230 |
| `evidence_records` | 0 |
| `sources` | 0 |
| `claims` | 0 |
| `investigations` | 24 |

The databases include live/test/backup/debug variants, and the workspace
contains credential configuration material and operational test output.
It is therefore retained as **software and process provenance**, not selected
as a source-only evidence batch. No HQ candidate is proposed in the map.

### Royal Commision

The Phase 1 inventory contains **3,570** files: **25** candidates and
**3,545** exclude-default files. The authoritative source remains the
separate repository at HEAD
`479f0db2bb933e7ab1f79e5a2bc2e58a2c509a37`.

The candidate set is repository documentation, application code, package
metadata, synthetic state data, and screenshots. The repository README
describes it as an educational/research workflow prototype, and the state
data labels its public-case rows as historical fixtures. It contains no
acquired Case Study 35 originals. It is retained as **software repository
provenance**; no Royal Commision candidate is proposed in the map.

## Bounded Downloads review

The read-only review selected **52** top-level files already present in the
Phase 1 Downloads inventory, limited to named Hamilton-Byrne/The Family,
Newhaven, Victorian/PROV, institutional-abuse, and EFTA candidates. It
hashed **147,615,101 bytes** without reading content into the archive.

| Result | Files |
|---|---:|
| SHA-256 verified | 52 |
| Exact hash already represented by canonical registers/manifests | 18 |
| No exact canonical hash match | 34 |
| Internal exact-hash groups inside the review set | 5 |
| Rows retained in the prepared future-source map | 18 |

The 18 exact matches are not copied again. They include already represented
Trove/Hamilton-Byrne public records, the existing Nova Religio and
Hamilton-Byrne records, the existing EFTA rendering, existing PROV parts,
existing extradition records, and existing derived/provenance outputs.

Of the 34 non-matching rows, **16** are named Newhaven research dossiers,
investigator logs, prompts, or other derived/user-generated material. Those
remain deferred and are not in the map. The remaining **18** are possible
public originals or public-record candidates and are recorded in the map.
At preparation time, every possible-public row remained `deferred-review` with
`NOT_APPROVED` as its destination; the subsequent bounded approval below is
recorded separately from this initial read-only classification.

The possible-public set consisted of:

- seven EFTA PDFs, including two alternate supplied renderings already
  documented in the Hamilton-Byrne/EFTA P0 workspace;
- eight PROV manifest PDFs, including one exact duplicate pair;
- one Newhaven memoir candidate; and
- two institutional-abuse/public-policy documents.

The initial map recorded hashes and source paths only. It did not establish
publication status, legal authenticity, relevance, or privacy clearance.

## Current Downloads boundary

Seventeen relevant top-level entries now visible in Downloads were not
present in the preserved Phase 1 inventory, including newly appearing EFTA
files and the `RoyalCommission_CaseStudy35_PDFs` directory. They are outside
the current scope authority and are not in the prepared map. A read-only
hash probe found that some of the new EFTA files exactly match existing
canonical EFTA records, but that does not make the new paths eligible for
migration. They require a later scope refresh or explicit supplemental
inventory.

## Case Study 35 boundary

`CASE35_DOCHUNTER_DISCOVERY` remains blocked and is not included in the
prepared map.

- The preserved Phase 1 inventory contains **7,621** rows for the workspace.
- The v7 consolidated readiness record says
  `resume_authorized=false`.
- The final 590-candidate validation performed **zero candidate-document
  fetches** and left the production database unchanged.
- The earlier mixed validation batch contains three retained HTML captures,
  but its per-file acquisition timestamps and independent acquisition records
  are not consolidated.
- Phase 4 has eight integrity-checked public-route captures, but they are
  route observations and derived captures, not an approved source-only
  migration.

No Case Study 35 source, retained HTML, sidecar, database, report, or
download was copied by this review. The existing blocked status and all
source-workspace provenance remain authoritative.

## Preparation-time proposed next gate

At the time this preparation report was written there was no approved next
migration batch. Before a row in the prepared map could become selected, the
following gates were required:

1. approve a bounded path list and assign a batch identifier;
2. record source URL, retrieval/acquisition record, and source context for
   each public candidate;
3. complete privacy and sensitivity review for EFTA and institutional
   material;
4. resolve PROV identifiers and the duplicate pair without collapsing
   provenance;
5. build a dedicated supplemental inventory and reviewed migration manifest;
6. copy only hash-verified selected rows; then update coverage/registers
   append-only and run both existing validators in isolated output.

## Approved bounded follow-on batch

The gate was subsequently completed for **one** low-risk public-policy
candidate only:

- `DL-PREP-002` — `Easy English Senate inquiry  violence abuse and neglectfinal.pdf`
- official Australian Parliament static URL recorded in the acquisition log
- SHA-256 and size matched the prepared map; no exact canonical hash duplicate
- privacy review found no MIP labels, encryption, attachments, or JavaScript;
  one public `aph.gov.au` contact pattern was noted without reproducing its value
- dedicated inventory: `WHOLE_PC_PUBLIC_POLICY_INVENTORY.csv`
- batch: `BATCH_I_WHOLE_PC_PUBLIC_POLICY`
- destination: `07_DOCUMENT_ARCHIVE/01_ORIGINALS/WHOLE_PC/PUBLIC_POLICY/`
- result: one additive copy, destination SHA-256 verified

The EFTA, PROV, Newhaven, and all newer out-of-scope Downloads candidates
remain deferred. No source file was deleted, moved, renamed, or overwritten,
and no person, organisation, location, relationship, event, claim,
evidence-item, or case IDs were allocated.
