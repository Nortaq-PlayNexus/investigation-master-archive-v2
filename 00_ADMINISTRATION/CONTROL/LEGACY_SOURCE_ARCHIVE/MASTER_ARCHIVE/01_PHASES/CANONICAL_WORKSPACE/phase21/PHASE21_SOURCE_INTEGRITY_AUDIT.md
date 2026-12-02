# Phase 21 Source Integrity Audit

Date: 2026-11-17

## Audit Method

Each Phase 21 source was checked for identity, provenance, completeness, access state, and permitted evidentiary use. New source captures are descriptive records of public responses and local files; they do not silently convert metadata into primary documents. The final hash manifest covers all Phase 21 files except the manifest itself.

## Results

| source | identity | provenance | completeness | classification | audit result |
|---|---|---|---|---|---|
| SC21-001 | Exact title, citation, DOI, pages, date | Official Victorian Reports response | Metadata plus truncated view | P3 | Suitable for citation/access status only |
| SC21-002 | Exact DOI and title | Crossref API | Bibliographic fields only | P3 | Corroborative metadata only |
| SC21-003 | Victorian Reports serial | NLA public catalogue | Holding record only | P3 | Lawful library lead; no article scan |
| SC21-004 | Victorian Reports online resource | NLA librarian catalogue | Access description only | P3 | Onsite route; no target copy viewed |
| SC21-005 | Victorian Reports dataset | ARDC/AustLII registry | Dataset description only | P3 | Registry lead; direct route blocked |
| SC21-006 | Trove work and versions | NLA discovery system | Dynamic work page; no text | P3/L | Discovery lead only |
| SC21-007 | Exact PROV court-file identifier | PROV official catalogue/API | Physical metadata only | P3 | Strong lead; volume not acquired |
| SC21-008 | Exact 10 February entry | Official publisher metadata | Metadata only | P3 | Resolved as unrelated Farrow case |
| SC21-009 | Kibby judgment | Local user-provided PDF and extraction | 21-page judgment extraction | P1 capture | Primary local capture; live provenance caveat |
| SC21-010 | Parliamentary hearing | Official transcript PDF and extraction | Full local extraction | P3 | Direct testimony; not police/court records |
| SC21-011 | SDNY extradition opinion | Secondary-host/user-provided reported text | Opinion text reported; package absent | S2/L | Procedural lead; not certified case file |

## Local File Controls

- The local Kibby extraction JSON records 21 pages and identifies the source PDF; the source note records the user-provided/AustLII provenance limitation.
- The local S011 extraction records source PDF SHA-256 `2bf72a8ab8034db8ec6f849cfc336c500b1694e0e3d11a0d4586fca7a27d0607`.
- The older S011 source note still says partial extraction, but the local PDF and full extraction are present. Phase 21 records this as a provenance-register discrepancy and does not modify the prior source note.
- Existing S014 materials are used only for the settlement/no-merits limitation; they are not treated as proof of allegations.

## Integrity Limitations

- Web captures are summarized in source-capture notes rather than copied into prior evidence directories.
- No network route was bypassed and no protected or subscriber content was accessed.
- A SHA-256 manifest cannot authenticate the original publisher or court provenance; it authenticates the local Phase 21 files only.
- Final baseline and CSV validation results are recorded in the completion matrix after verification.
