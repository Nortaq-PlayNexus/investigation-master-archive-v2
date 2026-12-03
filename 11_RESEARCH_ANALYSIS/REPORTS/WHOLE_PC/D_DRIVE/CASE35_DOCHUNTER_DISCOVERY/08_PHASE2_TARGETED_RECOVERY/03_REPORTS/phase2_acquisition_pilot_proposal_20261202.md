# Phase 2 acquisition pilot proposal — not executed

Generated: 2026-12-02T12:00:00Z  
Classifier baseline: `case35-relevance-gate-2026-12-02.v7`

## Status

This is a proposal only. No pilot request, document fetch, queue insertion, download, file replacement, deletion, or database write was executed. `mass_acquisition_authorized=false` and `pilot_executed=false`.

## Proposed bounded pilot

| Pilot item | Why selected | Preconditions | Proposed output |
|---|---|---|---|
| One official metadata page for `VPRS 17369/P0001/2990` | Tests the highest-value Kew proprietorship route | Explicit approval; PROV access terms confirmed; no binary file retrieval unless separately approved | Metadata/access decision only |
| One metadata-only resolution for `FOI-00071607` | Resolves agency/series/title before any request | Identify custodian and public metadata; no document bytes | Identifier-resolution note |
| One public scholarly landing/repository metadata record for each inaccessible academic item | Preserves lawful alternatives without bypassing 403/paywall | Use Crossref/OpenAlex/CSU metadata only; no PDF request in pilot | Citation/availability status |

## Exclusions

- No Phase 1 queue or live database changes.
- No mass search expansion or bulk acquisition.
- No reacquisition of the 75 missing sidecars.
- No reconstruction of missing content.
- No access-bypass, credential sharing, or restricted-record circumvention.
- No merging of Newhaven Kew with St Paul's/Phillip Island.

## Approval gates

1. Confirm the Phase 1 protected-input hashes and paused checkpoint remain unchanged.
2. Obtain explicit written approval naming the exact pilot URLs/identifiers and allowed response types.
3. Run in a new isolated output directory under this Phase 2 root.
4. Record per-item request time, HTTP status, final URL, content type, bytes, SHA-256 and disposition.
5. Stop on redirect, access restriction, unexpected file type, or identity ambiguity.
6. Re-run integrity checks and leave `resume_authorized=false` unless separately changed by the operator.

## Expected result if approved

The pilot would produce a small metadata/provenance record, not a corpus. It would not authorize resuming the paused worker or any mass acquisition.
