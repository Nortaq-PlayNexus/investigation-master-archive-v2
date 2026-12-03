# rhowardstone/Epstein-research-data v6 EFTA cross-check

- **Repository:** <https://github.com/rhowardstone/Epstein-research-data>
- **Repository commit reviewed:** `251ebd718ac8a7a9fb747e3351a38e3aa32e8ec9`
- **Release:** [`v6`](https://github.com/rhowardstone/Epstein-research-data/releases/tag/v6), published `2026-11-22`
- **Scope:** targeted read-only cross-check for `EFTA00129247` and `EFTA00129253`
- **No full repository import:** the release databases were downloaded to a temporary working directory, queried, and discarded from the archive source set

## Relevant release asset

| Asset | Release size | Release SHA-256 | Query result |
|---|---:|---|---|
| `handwriting_transcriptions.db.gz` | 5,293,585 bytes | `fa06d622c500dd2659efea4a194d3e85931e6a80dcdb48180f7fb931d25928b7` | six human-transcription rows for the `EFTA00129247` document |
| `transcripts.db.gz` | 2,646,190 bytes | `9da7afbd0d0a072b8fff48a4e81e9d76a0a35fb6680bf54d3d9f75b348ca8155` | no matching audio/video transcript rows |

The asset metadata and digests were obtained from the GitHub v6 release API.
The downloaded compressed bytes matched those release digests.

## Targeted query

The `handwriting_transcriptions` database was queried with:

```sql
SELECT *
FROM transcriptions
WHERE doc_efta = 'EFTA00129247'
ORDER BY doc_page;
```

Result: six rows, IDs `24483`–`24488`, covering Bates pages
`EFTA00129247`–`EFTA00129252`. Each row is marked `source=human`, contributor
`E.J. Kohn`, and points to the same forum URL:
<https://epsteinforums.org/viewtopic.php?t=681>.

The corresponding query for `EFTA00129253` returned no separate handwriting
transcription rows. The existing archived raw derivative
`99_QUARANTINE/SENSITIVE_LOCAL_ONLY/NXIVM_EFTA/api/EFTA00129247.human_transcriptions.json`
is an exact parsed-record match to the six v6 rows; its file SHA-256 is
`87fdb907b584c1fe089637a76fb61cbb3be09cc1d76b170b3eb704811406343b`.

## Handling and limitation

This repository is a structured-data derivative and is not independent
corroboration of the underlying EFTA submission. The transcription rows
confirm only that a reader-contributed transcription record exists for the
acquired page set. They do not authenticate the handwriting, author, identity,
allegation, or reported event. No new claim, person, relationship, or evidence
classification was created from this cross-check.
