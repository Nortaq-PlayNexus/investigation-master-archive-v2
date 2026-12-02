# Phase 9 — Agent 04: Birth-document and documentary-evidence researcher

**Scope:** Hypotheses on what kinds of exhibits likely comprised the "numerous attached exhibits" to the 9 July 1993 Australian package referenced in S009, based strictly on S009 and verified/reported project records. **No specific exhibit numbers, contents, document identities, or inventories are asserted or invented.** No master/shared registers edited.

## Sources read
- `sources/S009_extradition_1993.md`; `reports/phase8/S009_EXTRADITION_LEGAL_ANALYSIS.md`
- `data/legal_proceedings.csv` (LP001–LP004); `data/master_claim_source_crossref.csv`; `data/timeline_events.csv`
- `reports/phase8/agents/agent_05/REPORT.md`; `reports/phase7/OPERATION_FOREST_ARCHIVAL_STATUS.md`; `reports/phase7/HAMILTON_BYRNE_RECORDS_STATUS.md`
- `data/primary_document_requests.csv` (incl. PDR001–PDR002, PDR006, PDR011–PDR012)

## What S009 establishes (basis only)
S009 records that on 9 July 1993 the U.S. Attorney presented ~400 pages furnished by the Government of Australia, including **affidavits by an Australian police officer and an Australian solicitor together with numerous attached exhibits** (S009 pars. 19, 38–39; Phase 8 analysis). The opinion states the **general composition and evidentiary role** but **does not reproduce or itemize** affidavits/exhibits. Charges described: **"conspiracy to commit perjury involving false documents and common law conspiracy to defraud"** with alleged factual basis **"falsification of birth certificates to retain children fraudulently brought into a cult under the guise of being natural children of the Byrnes"** (pars. 23–24). Treaty/offence framing also noted forgery/perjury/defeating course of justice and potentially other categories (not detailed as exhibit content). Procedural significance: materials supported probable cause/bail revocation; **not** a merits adjudication of guilt (pars. 33–36, 41–43, 46–47).

## Allegation → plausible documentary categories (hypotheses, labeled)
Mapped in `exhibit_hypotheses.csv` (H001–H008). Categories inferred from S009’s stated allegations/composition:
- **Birth-focused (directly grounded in S009 allegation):** birth registration entries/certificates allegedly falsified or falsely obtained (H001); statutory declarations/affidavits in support of registration allegedly false/perjurious (H002).
- **Exhibit container/context (grounded in S009 composition statement):** police affidavit + investigative exhibit schedule/index if any (H006); solicitor affidavit/legal annexures (H007) — categories of the packet, contents unknown.
- **Contextual/speculative inferences (not expressly named in S009):** adoption/guardianship/placement records (H003), hospital/midwifery/birth-notification records (H004), identity/everyday records reflecting assumed parentage (H005), property/financial/organisational records relevant to "conspiracy to defraud" aspect (H008). These are **plausible evidentiary categories only**, not confirmed exhibit inventory.

All rows marked `hypothesis_not_confirmed`; classifications distinguish S009-grounded inference from contextual/speculative inference.

## Possible custodians and matchability to surviving AU records (non-exhaustive, contingent)
| Custodian / record set | Potential relevance | Matchability notes |
|---|---|---|
| Registry of Births, Deaths and Marriages Victoria (BDM Vic) | Birth registrations/certificates, supporting lodgements (H001–H002) | **Potentially matchable in principle** if lawful identifiers/date ranges exist, but access to child-related records is tightly controlled; retention of supporting declarations varies. |
| Victorian courts/prosecution files (PDR001; AU proceedings LP003/LP004 reported/unverified) | Copies of declarations/certificates or evidentiary material used in AU matters | **Possible** if files survive and are accessible; primary AU criminal records not recovered in workspace (Phase 7). |
| Victoria Police / Operation Forest materials via PROV or agency holdings (PDR006, PDR011; Phase 7/8 status: no primary operational records recovered, no confirmed catalogue IDs) | Seized/copied documents, statements, indexes, or evidence bundles possibly overlapping 1993 packet | **Theoretically matchable** but currently unlocated/unverified; investigative files may be restricted/exempt and child-sensitive. |
| Child welfare/Children’s Court/adoption/departmental archives (PDR011–PDR012) | Placement/adoption/wardship records (H003) | **Highly restricted**; match to extradition exhibits unknown and access typically statute/court-order limited. |
| US extradition court file (SDNY 93 Cr Misc 1 VLB) / US-AU requesting materials (PDR002 partial for opinion only) | Exhibit lists/annexures to AU affidavits (H006–H007) | **Most direct conceptual source** for exhibit categories if lawfully accessible; not in workspace; cross-jurisdictional/procedural limits apply. |
| Health providers, schools, civil agencies (Commonwealth/state) | Birth-notification/identity records (H004–H005) | **Dispersed, privacy-sensitive, retention-limited**; any match would require provenance from surviving investigative/court files. |

No surviving AU record in workspace has been matched to any exhibit; `OPERATION_FOREST_ARCHIVAL_STATUS.md` and Agent 05 confirm no primary operational records/warrants/inventories/statements recovered and no confirmed PROV/NAA identifiers.

## Legal, privacy, and restriction sensitivities
- **Child identity and welfare records:** birth, adoption, guardianship, wardship, child-protection, and Children’s Court materials are highly sensitive; access commonly restricted by statute, court order, suppression/non-publication, or privacy regimes. Do not seek or infer confidential/private survivor/adoption identities.
- **Law-enforcement/investigative materials:** Operation Forest and related police/prosecution files may be exempt/restricted (investigations, third-party personal information, children). PROV/NAA access is item-specific (open/closed/restricted).
- **Court records:** extradition packet and AU criminal files subject to court/registry processes (not general FOI in many cases) and possible access limitations.
- **Evidentiary caution:** S009 extradition findings are probable-cause/procedural, not guilt findings; secondary AU outcome reporting (LP003/LP004) is unverified by primary record in workspace (PDR001 outstanding). Hypotheses must not be treated as confirmed exhibit inventory or proof of underlying allegations.

## Deliverables
- `reports/phase9/agents/agent_04/REPORT.md`
- `reports/phase9/agents/agent_04/exhibit_hypotheses.csv` (8 hypotheses: H001–H008)
