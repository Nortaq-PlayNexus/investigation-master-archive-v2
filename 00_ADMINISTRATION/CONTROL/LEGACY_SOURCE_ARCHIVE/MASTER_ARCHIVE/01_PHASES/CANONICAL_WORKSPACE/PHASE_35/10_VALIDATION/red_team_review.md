# PHASE 35 RECONSTRUCTION RED TEAM REVIEW

## Main overclaim risks

- Treating a settlement judgment as a merits finding.
- Treating parliamentary testimony or a documentary press kit as underlying police, medical or court evidence.
- Counting S001 and its retellings as independent survivor accounts.
- Treating catalogue metadata as recovered record content.
- Merging Ferny Creek, Olinda, LFAC and estate layers without title or accounting records.
- Treating an extradition probable-cause ruling or reported fine as proof of Australian criminal guilt.
- Treating a missing or zero-result record as evidence that an event did not occur.
- Treating similar names as identity matches.

## Controls

- Source IDs map to source families in `00_ADMIN/source_register.csv`.
- The graph labels reported associations and hypotheses instead of presenting them as verified edges.
- Protected persons and private family relationships are anonymised or omitted.
- Prior malformed CSVs are excluded from clean graph or numeric analysis.
- The Phase 36 queue requires a precise lawful route before acquisition.

## Residual risk

The reconstruction remains dependent on public accounts, secondary summaries, a settlement-approval judgment, copy probate material and catalogue metadata. Structural validation cannot cure source incompleteness or source dependence.
