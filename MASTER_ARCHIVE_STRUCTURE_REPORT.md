# Master Archive Phase 1 — Repository Structure Report

- **Generated UTC:** `2026-12-02T20:27:17.220071+00:00`
- **Source repository:** `C:/Users/PlayNexus/investigation-master-archive-publish`
- **Source HEAD:** `1140ab7070513facb30747f45b27e7ff9eae4f00`
- **Source working tree clean at inventory time:** `True`
- **Files inventoried:** **4,134**
- **Declared/source bytes:** **1,551,698,547**
- **Working-tree bytes:** **637,564,308**
- **Git-tracked files:** **4,134**
- **LFS-tracked files:** **630**
- **LFS pointer files in the checkout:** **628**
- **Hash errors:** **0**
- **Migration status:** `NOT STARTED`
- **Source mutation:** `NONE`
- **Remote observed:** `https://github.com/Nortaq-PlayNexus/investigation-master-archive.git`

## Scope and finding

This is a read-only inventory of the existing private archive checkout. It
does not move, rename, delete, overwrite, or reinterpret any existing file.
The source archive already contains a preservation-oriented `MASTER_ARCHIVE`
tree with phase snapshots, raw evidence candidates, registers, reports,
security controls, validation outputs, dashboard material, configuration,
tools, and migration provenance. The new repository contains only the
structure scaffold at this stage.

The source checkout uses Git LFS for large phase archives and source
documents. Where the checkout contains an LFS pointer rather than hydrated
bytes, the inventory records the LFS object SHA-256 and declared source size,
and separately records the pointer's working-tree size. Those rows are not
treated as ordinary 134-byte documents.

## Existing top-level structure

| Top-level path | Files |
|---|---:|
| `MASTER_ARCHIVE` | 4,122 |
| `tools` | 9 |
| `.gitattributes` | 1 |
| `.gitignore` | 1 |
| `README.md` | 1 |

## File profile

| File type | Files |
|---|---:|
| `document-or-text` | 2,057 |
| `structured-data` | 1,421 |
| `image` | 437 |
| `other` | 210 |
| `archive-container` | 7 |
| `audio-video` | 1 |
| `executable-or-binary` | 1 |

### Extensions

| Extension | Files |
|---|---:|
| `.md` | 1,632 |
| `.csv` | 1,067 |
| `.jpg` | 408 |
| `.json` | 354 |
| `.pdf` | 181 |
| `.txt` | 150 |
| `.py` | 125 |
| `.html` | 58 |
| `.rtf` | 33 |
| `.png` | 29 |
| `.mmd` | 16 |
| `.ps1` | 16 |
| `.pyc` | 13 |
| `.bak` | 12 |
| `.zip` | 7 |
| `.js` | 7 |
| `.css` | 7 |
| `[no-extension]` | 3 |
| `.graphml` | 3 |
| `.dot` | 2 |
| `.sql` | 2 |
| `.doc` | 2 |
| `.sqlite` | 1 |
| `.db` | 1 |
| `.xml` | 1 |

## Archive layers

| Provisional layer | Files |
|---|---:|
| `repository-administration` | 1,347 |
| `derived-research-or-report` | 1,258 |
| `source-or-evidence` | 969 |
| `register-or-index` | 406 |
| `tool-or-script` | 143 |
| `generated-dashboard` | 4 |
| `security-and-control` | 4 |
| `audit-and-validation` | 2 |
| `configuration` | 1 |

These are archive-organisation labels, not investigative classifications.

## Provisional dispositions

| Disposition | Files |
|---|---:|
| `review-required` | 1,347 |
| `preserve-derived` | 1,262 |
| `preserve-central-candidate` | 969 |
| `preserve-register` | 406 |
| `preserve-tool` | 143 |
| `restricted-review` | 4 |
| `preserve-audit` | 2 |
| `preserve-configuration` | 1 |

## Registers and cross-reference systems

The existing archive contains the following register/index candidates. Header
fields are shown where safely readable; no register row was changed.

| Path | Candidate type | Header/schema hint |
|---|---|---|
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/claim_register.csv` | `claim-register` | `claim_id|claim_title|claim_summary|source_id|source_path|precise_page_or_paragraph|event_date|document_date|evidence_class|independent_source_count|confidence|contradicting_source|privacy_level|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/contradiction_register.csv` | `phase-register` | `contradiction_id|subject|source_a|source_a_path_or_ref|claim_a|source_b|source_b_path_or_ref|claim_b|assessment|evidence_class|status|resolution_action|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_manifest.csv` | `source-register` | `stable_id|source_id|original_relative_path|file_type|size_bytes|sha256|classification|timestamps|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_manifest_seed.csv` | `source-register` | `relative_path|size|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/PHASE13_UNRESOLVED_LEAD_REGISTER.csv` | `phase-register` | `lead_id|title|source_phase|source_refs|original_relative_path|page_or_paragraph|current_status|evidence_class|confidence|blocking_dependency|next_action|priority|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_render_manifest.csv` | `phase-register` | `page_group|source_pdf|pdf_page_index_1based|image_ref|rendered_copy_path|rendered_sha256|rendered_bytes|status` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase19/PROV_API_CAPTURE_MANIFEST.csv` | `phase-register` | `capture_id|retrieved_utc|url|local_path|content_type|sha256|classification` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|topic|claim_a|source_a|claim_b|source_b|classification|resolution_status|impact|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_COURT_CASE_REGISTER.csv` | `phase-register` | `case_id|case_name|court_or_forum|case_number|citation_or_record_id|relevant_dates|source_basis|evidence_class|current_status|relevance|missing_components|next_action|identity_caution` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|document_or_record|custodian_or_pathway|identifier_or_route|public_access_state|contact_or_action_state|approval_needed|known_limits|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_DOCUMENT_RECOVERY_REGISTER.csv` | `phase-register` | `doc_id|priority|document_or_component|target_workstream|evidence_of_existence|source_ids|existence_status|recovery_status|evidence_class|lawful_custodian_or_pathway|next_action|external_action|safety_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_SOURCE_REGISTER.csv` | `source-register` | `source_id|title|source_type|location_or_url|reviewed_date|evidence_class|status|integrity_reference|limitations|phase21_use` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-002_crossref_1995_1_vr_129.md` | `source-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/CHATGPT_RESEARCH_KNOWLEDGE_REGISTER.csv` | `phase-register` | `knowledge_id|topic|knowledge_summary|provenance|source_reference|evidence_class|phase22_status|verification_state|limitations|next_action|safety_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_RUMOUR_TO_EVIDENCE_REGISTER.csv` | `evidence-register` | `rumour_id|claim_or_narrative|claim_type|source_ids|evidence_class|phase22_status|what_is_supported|what_is_not_supported|verification_gap|next_action|safety_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_EVIDENCE_REGISTER.csv` | `evidence-register` | `evidence_id|proposition|source_paths|evidence_class|status|what_is_supported|what_is_not_supported|provenance_limits|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_SPREADSHEET_REGISTER.csv` | `phase-register` | `spreadsheet_id|download_name|sha256|size_bytes|recorded_title_or_content|creator_or_source|material_type|duplicate_family|investigative_use|evidence_class|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_FIRE_REGISTER.csv` | `phase-register` | `event_id|property_or_location|event_date|claim_or_observation|source_id|precise_locator|evidence_classification|status_code|confidence|establishes|does_not_establish|records_needed|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_PROPERTY_LEAD_REGISTER.csv` | `phase-register` | `lead_id|lead_type|subject|claim_or_question|source_id|precise_locator|evidence_classification|status_code|confidence|establishes|does_not_establish|unresolved_questions|next_action|existing_related_ids` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_SOURCE_REGISTER.csv` | `source-register` | `source_id|source_name|source_type|location_or_locator|date_or_period|retrieval_status|evidence_boundary|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_TITLE_HISTORY_REGISTER.csv` | `phase-register` | `record_id|title_reference|address_or_description|period|registered_proprietor_or_status|transfer_or_instrument|mortgage_or_caveat|source_id|precise_locator|evidence_classification|verification_status|confidence|notes|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_LEGAL_PROCEEDINGS_REGISTER.csv` | `phase-register` | `record_id|proceeding|citation_or_identifier|court_or_body|case_file_or_record|relevant_period|issue_or_claim|holding_or_outcome|evidence_classification|status_code|source_ids|verification_status|limitations|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_PEOPLE_ALIAS_REGISTER.csv` | `phase-register` | `person_id|name_or_designation|aliases_or_variants|role_or_context|source_ids|evidence_classification|status_code|identity_confidence|direct_link_evidence|contradictions_or_limits|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_PROPERTY_TITLE_REGISTER.csv` | `phase-register` | `property_id|property_or_title|address_or_description|period_or_date|owner_or_interest|document_or_instrument|source_ids|evidence_classification|status_code|confidence|established_limit|unresolved_connection|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_SOURCE_REGISTER.csv` | `source-register` | `source_id|title_or_description|source_type|location_or_locator|date_or_period|provenance_status|evidence_classification|can_support|cannot_support|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/IDENTITY_AND_ALIAS_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/LEGAL_PROCEEDINGS_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/MISSING_DOCUMENTS_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/NEW_LEADS_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_INVESTIGATIVE_ACTIVITY_REGISTER.csv` | `phase-register` | `activity_id|activity|source_and_locator|what_the_record_says|evidence_classification|original_document_needed|status|cannot_infer|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_PROPERTY_FINANCIAL_REGISTER.csv` | `phase-register` | `record_id|date_or_period|property_or_asset|title_or_identifier|person_or_entity|transaction_or_interest|amount_or_value|source_ids|evidence_classification|status|reconciliation_note|missing_document` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_SOURCE_REGISTER.csv` | `source-register` | `source_id|underlying_source_id|title_or_description|source_type|location_or_locator|date_or_period|provenance_status|evidence_classification|can_support|cannot_support|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|subject|claim_or_record_a|claim_or_record_b|source_ids|contradiction_type|current_assessment|evidence_classification|status_code|confidence|what_would_resolve|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/PHASE27_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/PHASE27_SOURCE_REGISTER.csv` | `source-register` | `source_id|underlying_source_id|title_or_description|source_type|location_or_locator|date_or_period|provenance_status|sha256|evidence_classification|status_code|confidence|can_support|cannot_support|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/CREESE_EXISTING_INVESTIGATION_CROSSREF.csv` | `phase-register` | `crossref_id|existing_workstream|existing_record_or_source|Creese_reference|relation_type|current_assessment|evidence_classification|status_code|not_merged_with|discriminating_document|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/CREESE_MISSING_DOCUMENTS_REGISTER.csv` | `phase-register` | `missing_id|priority|target_document_or_record|source_basis|current_availability|why_needed|evidence_classification|status_code|known_locator_or_identifier|lawful_route|what_it_could_resolve|limitations|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/EARLIER_PROCEEDINGS_REGISTER.csv` | `phase-register` | `record_id|proceeding_name|proceeding_number|court_or_body|claimant_or_subject|commencement_or_settlement_date|issue_or_claim|recorded_settlement_or_terms|source_locator|evidence_classification|status_code|verification_status|limitations|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/KAI_LAMA_SOURCE_REGISTER.csv` | `source-register` | `source_id|source_type|title_or_description|location_or_locator|date_or_period|what_it_records|evidence_classification|status_code|provenance_or_limit|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/OLINDA_TRANSFER_INSTRUMENT_REGISTER.csv` | `phase-register` | `instrument_id|property_label|instrument_or_event|document_date|registration_date|parties_or_interests|consideration|source_locator|evidence_classification|status_code|what_is_established|what_is_missing|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/PHASE30_HASH_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/PHASE30_SOURCE_REGISTER.csv` | `source-register` | `source_id|underlying_source_id|title_or_description|source_type|location_or_locator|date_or_period|provenance_status|sha256|evidence_classification|status_code|confidence|can_support|cannot_support|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_COURT_CROSS_REFERENCES.csv` | `phase-register` | `reference|case|year|court|relevance` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_DOCUMENT_REGISTER.csv` | `phase-register` | `document_id|document_title|document_date|source_institution|original_url|retrieval_url|retrieval_date|retrieval_status|evidence_classification|local_filename|sha256|page_count|relevant_page_or_paragraph|summary|limitations|new_leads` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_DOCUMENT_REGISTER.json` | `phase-register` | `phase|generated|documents` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_ENTITY_REGISTER.csv` | `phase-register` | `entity_id|name|identifier|type|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_PERSON_REGISTER.csv` | `phase-register` | `person_id|name|role|source|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_PROPERTY_REGISTER.csv` | `phase-register` | `property_id|address|title_reference|owner_history|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_SHA256_MANIFEST.csv` | `phase-register` | `filename|sha256|status` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/01_FERNY_CREEK/fern_creek_title_conflict_register.csv` | `phase-register` | `conflict_id|subject|conflicting_claims|source_ids|evidence_classifications|impact|resolution_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/02_ESTATE_PROCEEDINGS/SECI_2020_02646_document_register.csv` | `phase-register` | `doc_id|proceeding|document_type|date|parties|description|source_url|access_status|access_pathway|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/04_NEWHAVEN/trustee_register.csv` | `phase-register` | `record_id|entity|person_name|role|role_start|role_end|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/alias_property_transaction_cross_reference.csv` | `phase-register` | `crossref_id|alias_name|related_person_claim|entity_or_property|transaction_type|date_or_range|document_reference|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/alias_register.csv` | `phase-register` | `person_id|name_as_reported|alternate_names|relationship_context|claim|primary_record_type_sought|primary_record_found|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/christine_fleming_document_register.csv` | `phase-register` | `doc_id|person_or_name|document_type|date|repository_or_holder|description|related_entity_or_property|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/document_register.csv` | `phase-register` | `doc_id|person_or_name|document_type|date|repository_or_holder|description|related_entity_or_property|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/07_OVERSEAS_ASSETS/company_register.csv` | `phase-register` | `record_id|country|entity_name|entity_type|registration_number|status|registered_address|related_property|related_persons|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/07_OVERSEAS_ASSETS/property_register.csv` | `phase-register` | `record_id|country|location_or_address|property_type|reported_owner_or_controller|legal_owner|transaction_date|company_or_trust|trustee|beneficial_interest_claim|source_ids|evidence_classification|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/09_HISTORICAL_SOURCES/claim_register.csv` | `claim-register` | `claim_id|source_id|claim_summary|entities_or_properties|date_or_period|claim_type|corroboration_status|corroborating_evidence|notes|evidence_classification` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/12_PROVENANCE/sha256_manifest.csv` | `phase-register` | `relative_path|sha256|bytes|last_write_time` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/12_PROVENANCE/source_register.csv` | `source-register` | `source_id|title|source_type|url|source_org|publisher_or_host|retrieval_date|publication_date|document_date|file_format|access_status|access_limitations|notes|evidence_classification` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_33/12_PROVENANCE/source_register.csv` | `source-register` | `source_id|title|source_type|url|source_org|retrieval_date|access_status|evidence_classification|summary|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_33/PHASE_33_SHA256_MANIFEST.csv` | `phase-register` | `relative_path|size_bytes|last_write_utc|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/01_INVENTORY/source_lineage_register.csv` | `source-register` | `family_id|canonical_source|duplicate_or_mirror|source_class|independent_count|use_rule|paths_or_ids` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/PHASE_34_SHA256_MANIFEST.csv` | `phase-register` | `path|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/00_ADMIN/source_register.csv` | `source-register` | `source_id|source_name|source_class|local_locator|retrieval_or_access_date|relevant_pages_or_lines|what_it_supports|limitations|independence_group` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/01_VICTIM_ACCOUNTS/master_victim_account_register.csv` | `phase-register` | `account_id|source|publication_date|account_date|person_or_protected_identifier|event|location|institution|people_mentioned|chronological_period|related_accounts|predicted_records|investigation_status|source_dependencies|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/02_CHILDREN_AND_IDENTITY/institution_register.csv` | `phase-register` | `institution_id|institution_or_system|period|claim_or_role|source_ids|evidence_classification|predicted_records|access_status|privacy_guard` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/03_ABUSE_AND_EXPLOITATION/event_register.csv` | `phase-register` | `event_id|period|event_or_claim|location|affected_scope|source_ids|evidence_classification|confidence|expected_records|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/04_MEDICAL_AND_PSYCHIATRIC/institutional_interface_register.csv` | `phase-register` | `interface_id|institution_or_interface|period|reported_role|source_ids|evidence_classification|record_target|access_status|privacy_guard` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/04_MEDICAL_AND_PSYCHIATRIC/medical_claim_register.csv` | `claim-register` | `claim_id|claim|source_ids|source_class|evidentiary_status|record_needed|alternative_explanations|privacy_or_safety_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/05_PROPERTY_AND_FINANCE/finance_claim_register.csv` | `claim-register` | `finance_id|subject|period_or_date|metric_or_claim|amount_or_value|source_ids|evidence_classification|status|discriminating_record|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/proceeding_register.csv` | `phase-register` | `proceeding_id|proceeding_or_record|period|forum_or_holder|source_ids|evidence_classification|procedural_status|what_is_established|what_is_missing|non_inference` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/record_gap_register.csv` | `phase-register` | `gap_id|record_group|missing_record|why_discriminating|source_basis|lawful_route|status|privacy_or_safety_control` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/08_FINDINGS/cross_domain_bridge_register.csv` | `phase-register` | `bridge_id|left_domain|right_domain|bridge_proposition|source_ids|current_status|why_it_matters|record_needed` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/09_NEXT_PHASE/phase36_public_official_register.csv` | `phase-register` | `register_id|record_target|period|holder_or_forum|identifier_or_locator|official_url_or_local_source|status|evidence_classification|what_is_established|what_is_missing|non_inference` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/PHASE_35_SHA256_MANIFEST.csv` | `phase-register` | `path|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/00_ADMIN/source_register.csv` | `source-register` | `source_id|source_name|source_class|independence_group|raw_path|source_url|retrieval_date|relevant_scope|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/02_PROPERTY/fern_tree_instrument_register.csv` | `phase-register` | `instrument_id|property_reference|instrument_type|identifier|source_id|status|registered_parties|transaction_date|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/05_INSTITUTIONS/entity_register.csv` | `phase-register` | `entity_id|entity_name|identifier|source_id|entity_status|relationship_status|what_can_be_said|what_cannot_be_said|next_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/05_INSTITUTIONS/public_official_register.csv` | `phase-register` | `register_id|record_system|record_target|official_route|source_id_or_route|status|what_is_established|what_is_not_established|scope_control` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/06_EVIDENCE/master_claim_register.csv` | `evidence-register` | `claim_id|claim_text|evidence_class|source_ids|independence_group|status|confidence_control|limitation|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/06_EVIDENCE/master_source_register.csv` | `evidence-register` | `source_id|source_name|source_class|local_locator|independence_group|phase|status|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/00_ADMIN/source_register.csv` | `source-register` | `source_id|source_name|source_class|independence_group|local_locator|source_url|retrieval_date|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/02_TITLE/instrument_register.csv` | `phase-register` | `instrument_id|property_reference|instrument_type|instrument_number|execution_date|registration_date|transferor|transferee|consideration|source_id|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/05_PURCHASER/corporate_identity_register.csv` | `phase-register` | `entity_id|entity_name|identifier|source_ids|current_identity|transaction_role|relationship_status|limitation|next_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/07_EVIDENCE/entity_identity_register.csv` | `evidence-register` | `entity_id|entity_name|identifier|source_ids|identity_basis|role_or_relation|status|do_not_infer` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/07_EVIDENCE/financial_transaction_register.csv` | `evidence-register` | `transaction_id|entity|property_or_subject|period|transaction_type|amount_aud|source_id|evidence_class|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/07_EVIDENCE/master_claim_register.csv` | `evidence-register` | `claim_id|claim_text|evidence_class|source_ids|independence_group|status|confidence|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/07_EVIDENCE/master_source_register.csv` | `evidence-register` | `source_id|source_name|source_class|independence_group|local_locator|source_url_or_route|phase|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/07_EVIDENCE/property_instrument_register.csv` | `evidence-register` | `instrument_id|property_reference|instrument_type|identifier|source_id|status|registered_parties|registration_date|consideration|decisive_missing_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/01_PROPERTY/parcel_identity_register.csv` | `phase-register` | `parcel_id|public_identifier|identifier_type|description|area_m2|crs|relationship_to_address|evidence_status|source_ids|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/02_TITLE/title_gap_register.csv` | `phase-register` | `gap_id|priority|missing_record|identifier_or_period|why_it_matters|lawful_route|status|restriction|dependencies` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/02_TITLE/title_record_register.csv` | `phase-register` | `title_record_id|title_reference|record_date|record_type|registered_owner_or_party|consideration|source_ids|evidence_status|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/04_ENTITY_IDENTITY/entity_alias_test_register.csv` | `phase-register` | `test_id|hypothesis|records_tested|result|evidence_status|source_ids|reasoning|decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/05_FINANCIAL/statement_line_register.csv` | `phase-register` | `line_id|statement_section|report_pdf_page|printed_page|line_item|fy2026_reported_aud|fy2025_reported_aud|evidence_status|source_ids|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/06_TRANSACTION_RECONSTRUCTION/transaction_register.csv` | `phase-register` | `transaction_id|period|property_or_asset|purported_transferor|purported_transferee_or_counterparty|transaction_type|consideration_or_cashflow|evidence_status|source_ids|missing_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/07_CROSS_ENTITY/cross_entity_claim_register.csv` | `claim-register` | `bridge_id|left_node|right_node|claimed_relationship|test_result|evidence_status|source_ids|independence_group|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/09_EVIDENCE/document_gap_register.csv` | `evidence-register` | `gap_id|record_needed|identifier_or_period|authority_or_route|priority|status|why_decisive|restriction` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/09_EVIDENCE/master_claim_register.csv` | `evidence-register` | `claim_id|claim_text|evidence_class|source_ids|independence_group|status|confidence|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_38/09_EVIDENCE/master_source_register.csv` | `evidence-register` | `source_id|source_name|source_class|independence_group|local_locator|source_url_or_route|phase|provenance|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_39/02_REGISTERED_OWNERSHIP/phase39_instrument_register.csv` | `phase-register` | `instrument_id|parcel_or_title|instrument_date|instrument_number|instrument_type|parties|consideration|source_ids|instrument_status|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_39/02_REGISTERED_OWNERSHIP/phase39_title_record_register.csv` | `phase-register` | `title_record_id|parcel_or_title_reference|record_date|record_type|registered_owner_or_party|owner_category|consideration|source_ids|verification_status|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_39/07_FINANCIAL_RECONCILIATION/phase39_financial_test_register.csv` | `phase-register` | `test_id|test|inputs|calculation|result|status|source_ids|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_39/09_EVIDENCE/phase39_master_claim_register.csv` | `evidence-register` | `claim_id|claim_text|evidence_class|source_ids|independence_group|status|confidence|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_39/09_EVIDENCE/phase39_master_source_register.csv` | `evidence-register` | `source_id|source_name|source_class|independence_group|local_locator|source_url_or_route|provenance|status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/01_SOURCE_REGISTER/phase40_master_source_register.csv` | `source-register` | `source_id|source_name|source_class|independence_group|local_locator|combined_pdf_pages|source_filename|provenance|status|assurance|limitation|sha256` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/03_LFAC_2020_2024/phase40_lfac_statement_register.csv` | `phase-register` | `statement_id|reporting_period|statement_or_record|line_item|value_aud|combined_pdf_pages|source_id|evidence_status|assurance_or_quality|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/04_SPA_1968_2020/phase40_spa_history_register.csv` | `phase-register` | `event_id|date_or_period|event|parties_or_identifier|source_observation|evidence_status|source_ids|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/05_PROPERTY_PARCELS/phase40_parcel_register.csv` | `phase-register` | `parcel_id|description|identifier|source_observation|evidence_status|source_ids|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/06_ENTITY_IDENTITY/phase40_entity_identity_register.csv` | `phase-register` | `entity_id|entity_name|identifier_or_alias|role_in_evidence|relationship_status|evidence_status|source_ids|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/07_GOVERNANCE_AUDIT/phase40_governance_register.csv` | `phase-register` | `governance_id|entity_or_record|period_or_date|governance_observation|evidence_status|source_ids|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/08_ACCOUNTS_RECONSTRUCTION/phase40_account_line_register.csv` | `phase-register` | `line_id|entity|reporting_period|statement|line_item|value_aud|combined_pdf_pages|source_ids|evidence_status|limitation` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/09_FREE_EVIDENCE/phase40_free_evidence_register.csv` | `evidence-register` | `evidence_id|source_or_route|observation|evidence_status|independence_group|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/10_ANALYTICS/write_phase40_manifest.py` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/11_FINDINGS/phase40_claim_register.csv` | `claim-register` | `claim_id|claim_text|evidence_class|source_ids|independence_group|status|confidence|limitation|next_decisive_record` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase10/ALIAS_AND_NAME_VARIANT_REGISTER.csv` | `phase-register` | `name_variant|variant_type|person_entity|source|source_category|date|context|jurisdiction|evidence_connecting_to_E002|confidence|contradictory_evidence|false_match_check|verification_limitations|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase10/FALSE_MATCH_AND_IDENTITY_CONFLICT_REGISTER.csv` | `phase-register` | `conflict_id|subject_entity|name_or_record_a|name_or_record_b|source_a|source_b|conflict_type|description|evidence_assessment|confidence_or_status|resolution_status|verification_limitations|false_match_risk` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase10/SOURCE_REGISTER.csv` | `source-register` | `source_id|title_or_description|source_type|source_category|author_or_custodian|date|url_or_location|access_date_or_status|relevance_to_phase10|verification_status|limitations|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/affidavit_recovery/AFFIDAVIT_EXHIBIT_TRACE_REGISTER.csv` | `phase-register` | `trace_id|item|target_record|date_reported|source_basis|evidence_class|source_url_or_reference|retrieval_status|affiant_identity|affiant_capacity|exhibit_description|exhibit_numbers|contents_obtained|independent_copy_possible|custodian_lead|confidence|next_lawful_route|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_01/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_02/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_03/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_04/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_05/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_06/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_07/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_08/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_09/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_10/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_11/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_12/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_13/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_14/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_15/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_16/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_17/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_18/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_19/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_20/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_21/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_22/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_23/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_24/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_25/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_26/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_27/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_28/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_29/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/agents/agent_30/SOURCE_REGISTER.csv` | `source-register` | `source_id|title|url_or_path|source_type|access_date|evidence_class|relevance|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|subject|source_a|claim_a|source_b|claim_b|assessment|evidence_class|status|resolution_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|custodian_name|jurisdiction|custodian_type|likely_records|authority_basis|evidence_basis|access_route|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/DOCUMENT_RECOVERY_REGISTER.csv` | `phase-register` | `doc_id|document_title|description|date_or_period|known_from|expected_location_or_custodian|recovery_status|evidence_class|priority|related_leads|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/ENTITY_CROSS_REFERENCE.csv` | `phase-register` | `entity_id|entity_name|entity_type|role_in_operation|linked_documents|linked_leads|evidence_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/MASTER_LEAD_REGISTER.csv` | `phase-register` | `master_lead_id|lead_id|title|source_phase|priority|status|evidence_class|owner_agents|next_action|dependencies` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/MISSING_DOCUMENT_REGISTER.csv` | `phase-register` | `missing_id|missing_document|why_missing|significance|last_known_or_reported_reference|recovery_path|status|blocking_factors` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/resource_discovery/ALTERNATIVE_EVIDENCE_RECOVERY_REGISTER.csv` | `evidence-register` | `lead_id|lead_title|source_family|resource_ids|documentary_gap|why_alternative|search_strategy|access_route|current_status|evidence_potential|priority|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/omnisearch/resource_discovery/EXPANDED_RESOURCE_REGISTER.csv` | `source-register` | `resource_id|resource_name|custodian|official_url|resource_type|primary_streams|content_scope|relevant_date_coverage|full_text_search|page_images|digital_access|catalogue_or_index|registration_requirements|access_constraints|actual_search_conducted|search_terms_used|search_results_summary|next_search_pathway|relevance_to_outstanding_gaps|priority|verification_status` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_01/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `group|filename|relative_path|status|inspection_basis|ocr_transcription_available|requires_human_examination|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_02/WILLIAM_RECORD_SEARCH_REGISTER.csv` | `phase-register` | `search_id|repository_or_index|query_or_identifier|date_searched|result_summary|authoritative_source_found|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_03/POWER_OF_ATTORNEY_REFERENCE_REGISTER.csv` | `phase-register` | `ref_id|source|page_ref|exact_wording_or_note|date_stated|named_parties|purpose_stated|original_or_copy|referenced_elsewhere_in_s017|related_document_found|visual_verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_04/UK_DISPATCH_STATUS_REGISTER.csv` | `phase-register` | `item_id|item|group_context|listed|prepared|dispatched|postage_evidence_located|received|filed|examined|copied|stored|returned|present_location_known|evidence_basis|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_06/CODICIL_COMPARISON_REGISTER.csv` | `phase-register` | `comparison_id|codicil_a_page|codicil_b_page|element|classification|image_observation|text_observation|confidence|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_06/WILL_PAGE_COMPARISON_REGISTER.csv` | `phase-register` | `comparison_id|set_a_page|set_b_page|element|classification|image_observation|text_observation|confidence|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_07/AUSTRALIAN_CUSTODIAN_SEARCH_REGISTER.csv` | `phase-register` | `search_id|custodian|query_or_focus|date_searched|result|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_07/NARA_RECORD_GROUP_SEARCH_REGISTER.csv` | `phase-register` | `search_id|record_group|query_or_series_focus|date_searched|result|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_07/US_COURT_RECORD_SEARCH_REGISTER.csv` | `phase-register` | `search_id|custodian_or_system|identifier_or_query|record_type_sought|date_searched|result|access_status|source_ref|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_08/CASE_TEXT_RECOVERY_REGISTER.csv` | `phase-register` | `case_id|decision_name|neutral_citation|report_citation|court|date|authoritative_full_text_retrieved|source_quality|searches_performed|outcome_summary_if_known|relevant_paragraphs_or_basis|later_treatment_notes|access_barrier|next_route` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_09/BROADCAST_ARCHIVE_SEARCH_REGISTER.csv` | `phase-register` | `search_id|archive|query_terms|date_range|date_searched|results|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_09/NEWSPAPER_SEARCH_REGISTER.csv` | `phase-register` | `search_id|source|query_terms|date_range|date_searched|results|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_09/PARLIAMENTARY_RECORD_SEARCH_REGISTER.csv` | `phase-register` | `search_id|source|query_terms|date_range|date_searched|results|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_10/UNSUPPORTED_CLAIM_REGISTER.csv` | `claim-register` | `id|source_report_or_claim|issue|evidence_status|required_correction|severity` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/PHASE13_ACTION_AND_ACCESS_REGISTER.csv` | `phase-register` | `action_id|action|related_agent_or_workstream|action_type|status|blocking_reason|next_lawful_route|priority|request_status_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/PHASE13_CLAIM_REGISTER.csv` | `claim-register` | `claim_id|exact_wording_or_claim|source_id|document_reference|page_number|direct_or_indirect_evidence|transcription_or_visual_status|confidence|corroborating_sources|contradictory_sources|alternative_explanations|unresolved_questions|next_verification_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/PHASE13_CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|description|related_claims|evidence_status|confidence|alternative_explanations|next_verification_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/PHASE13_SOURCE_REGISTER.csv` | `source-register` | `source_id|source_code|reference_or_path|source_type|classification|page_count_or_units|ocr_transcription_availability|visual_or_access_status|sha256|bytes|exists_or_accessible|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_01/AGENT01_PAGE_BY_PAGE_REGISTER.csv` | `phase-register` | `page_group|image_ref|source_pdf|pdf_page|rendered_copy|visual_inspection_status|names_visible|dates_visible|signatures_legible|handwritten_annotations|stamps_seals|page_numbering|headings|attachments_references|apparent_corrections_alterations|uncertain_characters|sequence_completeness|examiner_questions` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_02/AGENT02_DEATH_RECORD_SEARCH_REGISTER.csv` | `phase-register` | `search_id|custodian|record_type|name_variant|date_range|date_searched|result_summary|record_found|authoritative|access_status|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_02/AGENT02_PROBATE_SEARCH_REGISTER.csv` | `phase-register` | `search_id|custodian|collection_or_index|query_or_name_variant|date_range|date_searched|identifier_used|result_summary|record_found|authoritative|access_status|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_03/AGENT03_DOCUMENT_REFERENCE_REGISTER.csv` | `phase-register` | `ref_id|source_document|page_group|quoted_or_paraphrased_reference|wording_status|attachment_or_enclosure_indicator|exhibit_number|related_correspondence_refs|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_04/AGENT04_UK_RECORD_SEARCH_REGISTER.csv` | `phase-register` | `search_id|custodian_or_index|query_terms|date_range|date_searched|result_summary|record_found|access_status|limitations` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_06/AGENT06_CLAUSE_DIFFERENCE_REGISTER.csv` | `phase-register` | `comparison_id|document_pair|clause_or_element|finding|classification|evidence_status` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_07/AGENT07_AFFIDAVIT_AND_EXHIBIT_RECOVERY_REGISTER.csv` | `phase-register` | `item_id|description|evidence_basis|category|status|source_id_refs|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_07/AGENT07_NARA_RECORD_GROUP_REGISTER.csv` | `phase-register` | `rg|name|potential_relevance|specific_focus|search_status|result|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_08/AGENT08_AUTHORITY_AND_ACCESS_REGISTER.csv` | `phase-register` | `case_ref_id|source_checked|access_type|full_text_obtained|result|date_checked|barrier_or_note` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_08/AGENT08_CASE_IDENTITY_REGISTER.csv` | `phase-register` | `case_ref_id|citation_or_reference|case_name_as_found|court|date|parties_or_subject_as_known|identity_confidence|relation_to_investigation|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_09/AGENT09_BROADCAST_CATALOGUE_REGISTER.csv` | `phase-register` | `search_id|archive_or_catalogue|query_terms|date_range|date_searched|catalogue_entries_identified|access_conditions|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_09/AGENT09_GOVERNMENT_RECORD_REGISTER.csv` | `phase-register` | `search_id|source|collection|query_terms|date_range|date_searched|results|access_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_09/AGENT09_NEWSPAPER_SEARCH_REGISTER.csv` | `phase-register` | `search_id|source|collection_or_database|query_terms|date_range|date_searched|full_text_accessed|result_summary|useful_items|access_barrier` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_09/AGENT09_WEB_ARCHIVE_REGISTER.csv` | `phase-register` | `search_id|archive|query_or_url_focus|date_searched|results|relevant_items|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_10/AGENT10_UNSUPPORTED_CLAIM_REGISTER.csv` | `claim-register` | `id|claim_or_finding|agent_source|issue|severity|required_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/PHASE14_ACCESS_AND_REQUEST_REGISTER.csv` | `phase-register` | `request_or_access_id|custodian_or_system|subject|type|status|date|next_action|responsible_agents` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/PHASE14_CLAIM_REGISTER.csv` | `claim-register` | `claim_id|exact_claim_wording|source_id|source_type|page_or_paragraph_reference|evidence_status|confidence_assessment|contradictory_evidence|outstanding_verification|date_added|responsible_agent` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/PHASE14_CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|topic|description|related_claim_ids|evidence_status|alternative_explanations|status|outstanding_verification|responsible_agents` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/PHASE14_SOURCE_REGISTER.csv` | `source-register` | `source_id|document_identifier|exact_title_or_description|custodian_or_publisher|original_or_copy_status|date|file_location_or_public_url|access_status|integrity_hash_sha256|visual_verification_status|provenance_limitations|source_type|notes|added_by_agent|date_added` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/PHASE14_VISUAL_VERIFICATION_REGISTER.csv` | `phase-register` | `item_id|document_id|page_or_group|image_ref|source_pdf|pdf_page|rendered_copy|visual_verification_status|examination_possible|transcription_comparison_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/AGENT_OUTPUT_REGISTER.csv` | `phase-register` | `agent|mission|output_folder|key_outputs|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/ARCHIVAL_CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|custodian|jurisdiction_or_domain|contact_or_location_note|reference_url|likely_records|known_status|next_action_draft_only` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|issue|competing_claims_or_observations|sources|question|assessment|status|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/GROK_CLAIM_REGISTER.csv` | `claim-register` | `claim_id|dossier_section|claim_summary|source_in_dossier|evidence_classification|verification_status|notes|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/MEDIA_AND_DOCUMENTARY_LEAD_REGISTER.csv` | `phase-register` | `lead_id|person_or_entity|role_reported|known_public_sources|potential_relevance|status|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/MISSING_DOCUMENT_REGISTER.csv` | `phase-register` | `missing_id|document|creator_or_holder_reported|date_reported|possible_custodians|evidence_of_existence|status|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/REQUEST_STATUS_REGISTER.csv` | `phase-register` | `request_id|custodian_or_system|subject|type|status|date|next_action|phase` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/SOURCE_REGISTER.csv` | `source-register` | `source_id|source|type|date|location_or_url|custody|notes|status` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase16a/PAGE_BY_PAGE_INSPECTION_REGISTER.csv` | `phase-register` | `global_page_index|source_file|part|page_number_in_part|existing_derivative_image_path|existing_derivative_sha256|phase14_render_present|embedded_text_available|ocr_status|ocr_engines_attempted|heuristic_handwriting_or_signature_candidate|heuristic_stamp_candidate|heuristic_table_candidate|human_review_required|visually_inspected_by_human|visual_verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase16a/VISUAL_UNCERTAINTY_REGISTER.csv` | `phase-register` | `source|part|page|flag|severity|message|requires_human_review` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/ARCHIVAL_CUSTODIAN_REGISTER.csv` | `phase-register` | `Custodian ID|Custodian|Jurisdiction|Relevant record domains|Known/possible references|Access pathway (lawful)|Status/notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/CHILD_IDENTITY_REGISTER.csv` | `phase-register` | `Person ID|Publicly disclosed name|Former name / alias|Child status|Relationship to group|Property association|Time period|Source references|Evidence classification|Independent corroboration|Privacy considerations|Outstanding questions` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/CHILD_IDENTITY_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/CONTRADICTION_REGISTER.csv` | `phase-register` | `ID|Topic|Claim/source A|Claim/source B or tension|Assessment|Impact|Status|Resolution path` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/DOCUMENT_RECOVERY_REGISTER.csv` | `phase-register` | `Doc ID|Record sought|Priority|Likely custodian(s)|Why needed|Known reference/status|Access barriers|Next lawful action|Classification if found` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/NAME_CHANGE_AND_ALIAS_REGISTER.csv` | `phase-register` | `Alias ID|Person ID|Name/alias|Type|Source references|Evidence classification|Notes/provenance` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/NEGATIVE_SEARCH_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/source_archive/SOURCE_ARCHIVE_REGISTER.csv` | `source-register` | `archive_id|document_title|author_or_issuer|custodian_or_publisher|publication_date|url|local_path|retrieval_or_generation_date|sha256|access_status|page_count_or_extent|notes|object_type` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase17/SURVIVOR_TESTIMONY_SOURCE_REGISTER.csv` | `source-register` | `ID|Person|Source/title|Publisher/custodian|Date/identifier|Location/URL|Evidence classification|Access/notes|Next action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/ARCHIVAL_CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|custodian|jurisdiction|record_types|verified_contact_or_portal_status|access_pathway|phase18_notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/COMPANY_AND_ASSOCIATION_REGISTER.csv` | `phase-register` | `entity_id|name|type|jurisdiction|key_dates|known_roles_or_links|source|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/DOCUMENT_RECOVERY_REGISTER.csv` | `phase-register` | `doc_id|document|priority|related_agent|custodian_possible|evidence_of_existence|recovery_status|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/EXTRADITION_EXHIBIT_RECOVERY_REGISTER.csv` | `phase-register` | `item_id|document_or_exhibit|described_in|date_reported|recovery_status|custodian_unconfirmed_or_possible|evidence_notes|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/KIBBY_DOCUMENT_CROSS_REFERENCE.csv` | `phase-register` | `ref_id|document_or_claim|source|date_or_context|what_is_established|what_is_not_established|cross_reference` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/KIBBY_EVIDENCE_GAP_REGISTER.csv` | `evidence-register` | `gap_id|issue|current_evidence|status|priority|next_lawful_step` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/NEGATIVE_SEARCH_REGISTER.csv` | `phase-register` | `id|date|target|location_or_method|result|opened_inspected|document_recovered|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/NEGATIVE_SEARCH_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/OVERSEAS_INVESTIGATION_REGISTER.csv` | `phase-register` | `country|reported_location_or_group|reported_years|claimed_melbourne_link|known_police_court_intervention|primary_records_identified|status|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/POLICE_RECORDS_NEGATIVE_SEARCH_REGISTER.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/SOURCE_PROVENANCE_REGISTER.csv` | `source-register` | `prov_id|source|type|location|date_inspected|reliability_note|phase18_use` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_ARCHIVAL_HOLDINGS_REGISTER.csv` | `phase-register` | `holding_id|custodian|identifier|title|record_form|record_dates|format|location|access_restriction|publication_status|source_id|evidence_level|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|claim_or_record_a|claim_or_record_b|issue|severity|resolution_or_status|source_ids|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_COURT_FILE_REGISTER.csv` | `phase-register` | `court_file_id|court_or_archive|identifier_or_case_number|description|source_or_basis|evidence_status|access_status|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|custodian|jurisdiction|record_types|official_pathway|phase19_observation|holding_status|access_pathway|external_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_DOCUMENT_RECOVERY_REGISTER.csv` | `phase-register` | `doc_id|document|priority|custodian_or_pathway|evidence_of_existence|recovery_status|source_ids|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_NEGATIVE_SEARCH_REGISTER.csv` | `phase-register` | `negative_id|date|target|method_or_location|query_or_action|result|document_recovered|limitation|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_REQUEST_COORDINATION_REGISTER.csv` | `phase-register` | `request_id|custodian|subject|existing_status|phase19_action|approval_required|duplicate_guard|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_SOURCE_REGISTER.csv` | `source-register` | `source_id|source|source_type|location_or_url|accessed_or_inspected_utc|sha256_or_reference|reliability_and_limitations|phase19_use` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_CONTRADICTION_REGISTER.csv` | `phase-register` | `contradiction_id|claim_or_record_a|claim_or_record_b|issue|severity|resolution_or_status|source_ids|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_CUSTODIAN_REGISTER.csv` | `phase-register` | `custodian_id|custodian|jurisdiction|record_types|official_pathway|current_phase20_observation|holding_status|access_pathway|external_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_DOCUMENT_COMPONENT_REGISTER.csv` | `phase-register` | `component_id|document_or_component|relationship|source_or_basis|existence_status|recovery_status|evidence_status|known_identifier|lawful_custodian_or_pathway|next_action|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_NEGATIVE_SEARCH_REGISTER.csv` | `phase-register` | `negative_id|date|target|method_or_location|query_or_action|result|document_recovered|limitation|next_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_OPERATION_FOREST_REGISTER.csv` | `phase-register` | `operation_id|record_or_component|period_or_date|basis_source|current_status|identity_or_relevance_assessment|custodian_or_pathway|next_action|external_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_SOLICITOR_IDENTITY_REGISTER.csv` | `phase-register` | `identity_id|document_or_person|candidate_or_identifier|basis_source|what_is_supported|what_is_not_supported|status|next_discriminating_record|action_guard` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_SOURCE_REGISTER.csv` | `source-register` | `source_id|source|source_type|location_or_url|reviewed_date|sha256_or_reference|reliability_and_limitations|phase20_use` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/survivor_literature_and_testimony_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase7/INTERNATIONAL_CONNECTIONS_EVIDENCE_REGISTER.md` | `evidence-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase7/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `global_page|pdf_part|pdf_page_number|scan_image_path|document_type_or_description_inferred|key_references_flags|ocr_vs_scan_comparison|unclear_text_or_ocr_noise|handwritten_amendments|names_and_dates_verification|property_references|england_or_originals_references|exact_page_reference|visual_verification_status|verification_basis|outstanding_action` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/AGENT_EXECUTION_REGISTER.csv` | `phase-register` | `agent_id|agent_name|assigned_task|start_status|completion_status|sources_inspected|sources_newly_discovered|documents_recovered|blocked_searches|output_paths|unresolved_questions|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/agents/agent_06/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `page_id|image_path|pdf_part|pdf_page_number|ocr_guide_description|key_elements_claimed|verification_method_used|verification_status|exact_notes|outstanding_action|image_file_present` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/MASTER_DISCOVERY_REGISTER.csv` | `phase-register` | `discovery_id|source_agent|discovery_type|title_or_item|summary|evidence_classification|verification_status|source_refs|output_path|recommended_action|notes` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/pre_modification_backups/master_claim_source_crossref.csv.bak` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase9/AFFIDAVIT_AND_EXHIBIT_REGISTER.csv` | `phase-register` | `record_id|document_title|author|author_role|date|exhibit_reference|description|source|access_status|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/reports/phase6/survivor_literature_and_testimony_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/reports/phase6/survivor_literature_and_testimony_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/reports/phase7/INTERNATIONAL_CONNECTIONS_EVIDENCE_REGISTER.md` | `evidence-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/reports/phase7/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `global_page|pdf_part|pdf_page_number|scan_image_path|document_type_or_description_inferred|key_references_flags|ocr_vs_scan_comparison|unclear_text_or_ocr_noise|handwritten_amendments|names_and_dates_verification|property_references|england_or_originals_references|exact_page_reference|visual_verification_status|verification_basis|outstanding_action` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/claim_source_crossref.md` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/S017_name_and_identity_register.csv` | `phase-register` | `id|role_or_context|name_as_extracted|page_references|source_basis|comparison_note|verification_status|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/S017_page_verification_register.csv` | `phase-register` | `global_page|pdf_part_file|pdf_page_number|court_or_document_pagination_observed|ocr_page_block_present|ocr_match_status|visual_verification_status|document_type_inferred|brief_description|duplicate_or_repeat_note|scan_image_path|verification_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/data/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/legal_outcomes_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/master_allegation_register.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/master_claim_source_crossref.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/master_entity_register.csv` | `phase-register` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/master_evidence_register.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/master_relationship_register.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv` | `phase-register` | `crossref_id|proceeding_id|subject|subject_id|allegation_or_charge_basis|recorded_outcome|outcome_type|source_ids|verification_status|distinction_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/phase4_visual_intelligence_app/survivor_testimony_register.csv` | `phase-register` | `testimony_id|public_identifier|source_id|source_type|date_or_period|location_context|topics_non_graphic|allegations_or_experiences_summary|corroboration_notes|contradictions_uncertainty|court_or_official_findings_relevance|privacy_note` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase6/survivor_literature_and_testimony_register.md` | `phase-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase7/INTERNATIONAL_CONNECTIONS_EVIDENCE_REGISTER.md` | `evidence-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase7/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `global_page|pdf_part|pdf_page_number|scan_image_path|document_type_or_description_inferred|key_references_flags|ocr_vs_scan_comparison|unclear_text_or_ocr_noise|handwritten_amendments|names_and_dates_verification|property_references|england_or_originals_references|exact_page_reference|visual_verification_status|verification_basis|outstanding_action` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase8/AGENT_EXECUTION_REGISTER.csv` | `phase-register` | `agent_id|agent_name|assigned_task|start_status|completion_status|sources_inspected|sources_newly_discovered|documents_recovered|blocked_searches|output_paths|unresolved_questions|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase8/agents/agent_06/S017_PAGE_VERIFICATION_REGISTER.csv` | `phase-register` | `page_id|image_path|pdf_part|pdf_page_number|ocr_guide_description|key_elements_claimed|verification_method_used|verification_status|exact_notes|outstanding_action|image_file_present` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase8/MASTER_DISCOVERY_REGISTER.csv` | `phase-register` | `discovery_id|source_agent|discovery_type|title_or_item|summary|evidence_classification|verification_status|source_refs|output_path|recommended_action|notes` |
| `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/reports/phase8/pre_modification_backups/master_claim_source_crossref.csv.bak` | `claim-register` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/03_REGISTERS/ALLEGATION_REGISTER.csv` | `claim-register` | `allegation_id|subject_entity_ids|subject_names|allegation_summary_non_graphic|alleged_conduct_category|approx_date_or_period|location|source_ids|source_type|person_or_source_making_claim_public|corroboration_status|contradictions_uncertainty|court_findings|criminal_proceedings_followed|evidence_classification|confidence_notes` |
| `MASTER_ARCHIVE/03_REGISTERS/CLAIM_SOURCE_CROSSREF.csv` | `claim-register` | `claim_id|claim|source_id|page_or_section|supporting_passage|claim_classification|corroboration|contradictions|confidence` |
| `MASTER_ARCHIVE/03_REGISTERS/DUPLICATE_CONFLICT_REGISTER.csv` | `duplicate-register` | `duplicate_group_id|sha256|occurrence_count|duplicate_status|conflict_status|source_path|destination_path|source_type|migration_status|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/ENTITY_REGISTER.csv` | `register-or-index` | `entity_id|name|entity_type|aliases|public_role_or_context|relationship_to_subject|status_basis|source_ids|notes|uncertainty_flags|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/03_REGISTERS/EVIDENCE_REGISTER.csv` | `evidence-register` | `evidence_id|source_id|phase_or_area|title_or_file|original_path|destination_path|source_type|sha256|evidence_classification|verification_status|associated_entities|associated_claims|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/EXCLUSION_REGISTER.csv` | `exclusion-register` | `exclusion_id|source_path|source_kind|phase_or_area|size_bytes|sha256|exclusion_status|reason|next_action` |
| `MASTER_ARCHIVE/03_REGISTERS/LEGACY_EVIDENCE_REGISTER.csv` | `evidence-register` | `evidence_id|record_type|title_or_claim|source_or_doc_ids|date|url_or_location|evidence_classification|verification_status|associated_entities|associated_events|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/LEGACY_REGISTER_MAP.csv` | `register-or-index` | `register_file|register_role|original_path|destination_path|status` |
| `MASTER_ARCHIVE/03_REGISTERS/PHASE_MASTER_REGISTER.csv` | `phase-register` | `phase_id|canonical_files|snapshot_files|external_candidate_files|migrated_verified_files|status|source_locations|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/README.md` | `register-or-index` | `header not read (LFS pointer or non-tabular)` |
| `MASTER_ARCHIVE/03_REGISTERS/RELATIONSHIP_REGISTER.csv` | `relationship-register` | `rel_id|from_entity_id|to_entity_id|relationship_type|start_date|end_date|description|status_basis|source_ids|notes|verification_status|last_reviewed` |
| `MASTER_ARCHIVE/03_REGISTERS/RESEARCH_RECOVERY_MANIFEST.csv` | `manifest` | `recovery_id|record_type|workspace|evidence_namespace|original_path|relative_path|size_bytes|modified_utc|sha256|hash_state|disposition|integration_status|traceability_register|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/SOURCE_REGISTER.csv` | `source-register` | `source_id|phase_or_area|file_name|original_path|source_type|sha256|size_bytes|destination_path|evidentiary_status|migration_status|provenance_status|notes` |
| `MASTER_ARCHIVE/03_REGISTERS/TIMELINE_REGISTER.json` | `event-or-timeline-register` | `generated|events|notes` |
| `MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/migration_manifest.csv` | `manifest` | `migration_id|source_path|source_type|relative_source_path|destination_path|size_bytes|source_sha256|destination_sha256|source_hash_status|status|classification|notes` |
| `MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/PHASE1_INVENTORY/PHASE1_ARTIFACT_MANIFEST.csv` | `phase-register` | `artifact_path|role|size_bytes|sha256` |
| `MASTER_ARCHIVE/11_ARCHIVE_MIGRATION/PHASE1_INVENTORY/PHASE1_SCOPE_REGISTER.csv` | `phase-register` | `source_id|root_path|exists|scan_mode|file_count|directory_count_best_effort|bytes|access_or_scan_errors|git_tracked_count|notes` |
| `tools/archive_audit/build_recovery_manifest.ps1` | `manifest` | `header not read (LFS pointer or non-tabular)` |

Cross-reference and semantic candidates identified by path/filename:

- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/claim_source_crossref.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/allegation_corroboration_matrix.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/claim_source_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/evidence_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_allegation_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_claim_source_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_evidence_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_relationship_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/claim_provenance.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/claim_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_dependencies.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_manifest.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_manifest_seed.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase16a/db/visual_evidence.sqlite`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase17/_search_sources.py`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_financial_relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_legal_outcome_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_network_claims.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_relationship_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_source_dependencies.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_source_integrity.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase7_sources_addendum.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/source_registry.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/updated_entity_relationships.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/entity_relationship_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/evidence_provenance_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_01_operation-forest.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_02_peter-kibby.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_03_anne-hamilton-byrne.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_04_william-eric-hamilton-byrne.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_05_s-ci-1994-04660.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_06_santiniketan-park-association.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_07_kai-lama.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_20261116_08_extradition.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_API_QUERY_BUILDER_20261116.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase19/prov_api/PROV_RECORD_20261116_SCI_1994_04660.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase20/victorianreports/VR_1995_1_VR_129_metadata.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/evidence/phase20/victorianreports/VR_1995_1_VR_129_truncated_view.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/journalist_package/EVIDENCE_INDEX.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/journalist_package/PRIVACY_AND_SOURCE_HANDLING.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/journalist_package/SOURCE_LIMITATIONS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_SOURCE_INTEGRITY_AUDIT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-001_vr_publisher_record.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-002_crossref_1995_1_vr_129.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-003_nla_print_catalogue.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-004_nla_westlaw_catalogue.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-005_austlii_registry.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-006_trove_record.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-007_prov_court_file_lead.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-008_vr_index_entry_10_feb_1994.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-009_kibby_primary_capture.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-010_s011_official_transcript.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-011_s009_extradition_provenance.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_RUMOUR_TO_EVIDENCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_EVIDENCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_CLAIMS_LEDGER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_RELATIONSHIP_NETWORK.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_RELATIONSHIP_NETWORK.dot`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_EVIDENCE_GRAPH.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_EVIDENCE_GRAPH.dot`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/EVIDENCE_GAPS_AND_PRIORITIES.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/OPERATION_FOREST_EVIDENCE_REVIEW.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/PHASE27_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/CREESE_EXISTING_INVESTIGATION_CROSSREF.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/KAI_LAMA_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/PHASE30_SOURCE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/SECTION_172_EVIDENCE_MATRIX.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/allegation_corroboration_matrix.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/claim_source_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/entity_relationship_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/evidence_provenance_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/entity_relationship_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/evidence_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/evidence_provenance_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_allegation_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_claim_source_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_evidence_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_relationship_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_financial_relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_network_claims.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_relationship_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_source_dependencies.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_source_integrity.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/source_registry.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/updated_entity_relationships.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_SOURCE_INTEGRITY_AUDIT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_SURVIVOR_EVIDENCE_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_COURT_CROSS_REFERENCES.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/03_CORPORATE_ENTITIES/entity_relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/03_CORPORATE_ENTITIES/fafette_audette_property_relationships.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/alias_property_transaction_cross_reference.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/09_HISTORICAL_SOURCES/bibliography.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/09_HISTORICAL_SOURCES/claim_register.csv`
- ... and 1,391 more; see the CSV/JSON inventory.

## Documents, reports, legal material, and evidence systems

- **PDF documents:** 181; see the inventory for each path, hash status,
  LFS status, and declared size.
- **CSV/JSON/JSONL/YAML structured files:** 1,421.
- **Derived reports, summaries, and research outputs:** 1,258.
- **Court/case/legal/inquest/government-reference candidates:** 264.
- **Evidence/source/provenance/manifest candidates:** identified through the
  register and path indexes above; they remain in their existing locations.

Legal and case-reference examples:

- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/legal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_criminal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_criminal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_legal_outcome_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/requests/PDR004_welfare_fraud_court_records.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/requests/PDR007_PDR008_Newhaven_inquest_regulatory.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/legal_accountability_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/dossiers/institutions/courts_prosecution_victoria.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/dossiers/institutions/legal_financial_infrastructure.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/dossiers/institutions/victoria_police_operation_forest.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/journalist_package/LEGAL_ACCOUNTABILITY_SUMMARY.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/kibby_proceedings_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/legal_outcomes_register.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_COURT_CASE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_CROSS_CASE_MATRIX.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/source_captures/SC21-007_prov_court_file_lead.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_CROSS_CASE_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_PROBATE_LEGAL_INTEGRATION.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_JUDGMENT_RETRIEVAL_PRIORITY.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_LEGAL_PROCEEDINGS_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_POLICE_INVESTIGATION_COMPARISON.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/LEGAL_PROCEEDINGS_REGISTER.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/CREESE_2022_JUDGMENT_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/EARLIER_PROCEEDINGS_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/legal_accountability_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/legal_accountability_explorer.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/legal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_criminal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_criminal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_legal_outcome_crossref.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_COURT_CROSS_REFERENCES.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/02_ESTATE_PROCEEDINGS/SECI_2020_02646_case_dossier.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/02_ESTATE_PROCEEDINGS/SECI_2020_02646_document_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/02_ESTATE_PROCEEDINGS/SECI_2020_02646_dossier.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/02_ESTATE_PROCEEDINGS/SECI_2020_02646_missing_records.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/02_RECONCILIATION/proceedings_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/institutional_action_timeline.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/legal_police_reconstruction.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/proceeding_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/06_LEGAL_AND_POLICE/record_gap_register.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/03_LEGAL/legal_record_acquisition.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/05_INSTITUTIONS/criminal_police_institutional_records.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/11_RAW_DOCUMENTS/P36-R009_SCV_Creese_Judgment.pdf`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/12_DERIVED_DOCUMENTS/P36-D003_court_observations.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/12_DERIVED_DOCUMENTS/P37-D002_Kibby_judgment_extracted.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_40/01_SOURCE_REGISTER/EXTRACTED_ORIGINALS/P40-S040_AustLIIAustLIISupreme_Court_of_Vict.pdf`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/legal_accountability_gap_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/legal_accountability_master_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/pass_3_legal_accountability.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase10/LEGAL_IDENTITY_AND_COURT_FINDINGS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase10/VICTORIA_POLICE_FOI_CORRESPONDENCE.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase11/affidavit_recovery/POLICE_AFFIDAVIT_SEARCH_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_04/UK_COURT_AND_ARCHIVE_SEARCHES.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_07/US_COURT_RECORD_SEARCH_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_08/AUTHORITATIVE_CASE_LAW_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_08/CASE_CITATION_CHAIN.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_08/CASE_TEXT_RECOVERY_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase13/agents/agent_08/UNRETRIEVED_LEGAL_TEXTS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_08/AGENT08_CASE_IDENTITY_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase14/agents/agent_08/AGENT08_LEGAL_DECISION_RECOVERY.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/SDNY_COURT_FILE_INVESTIGATION.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase15/TREATY_AND_LEGAL_FRAMEWORK_AUDIT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/POLICE_RECORDS_NEGATIVE_SEARCH_REGISTER.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/SDNY_COURT_FILE_REQUEST_DRAFT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/US_DOJ_FOIA_DRAFT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase18/VICTORIA_POLICE_KIBBY_REQUEST_DRAFT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase19/PHASE19_COURT_FILE_REGISTER.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase20/PHASE20_CROSS_CASE_COMPARISON.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/civil_proceedings_and_settlements.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/hamilton_byrne_criminal_proceedings_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/LEGAL_ACCOUNTABILITY_MASTER_UPDATE.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/peter_kibby_legal_history.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase6/welfare_fraud_legal_outcomes.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/COURT_DOCUMENTS_CROSS_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/COURT_SOURCE_METADATA_AUDIT.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/pre_modification_backups/legal_proceedings.csv.bak`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/S009_EXTRADITION_LEGAL_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/S014_CREESE_PROCEEDINGS_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/S016_KIBBY_PROCEEDINGS_ANALYSIS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase9/agents/agent_05/case_leads.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase9/agents/agent_12/NEW_CASE_NUMBER_AND_CITATION_LEADS.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase9/NEW_CASE_NUMBER_AND_CITATION_LEADS.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/HB-SEC-001_transcript_court_list_negative_search_digest_20261128.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/Extradition_HamiltonByrne_courtlistener.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-AU-001_County_Court_Victoria_case_information.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-AU-002_County_Court_Victoria_accessing_documents.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-AU-003_PROV_criminal_court_cases.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DK-001_CourtListener_RECAP_search_93_Cr_Misc_1.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DK-002_PACER_Case_Locator.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-001_CourtListener_Garcia.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-002_CourtListener_Molnar.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-003_CourtListener_Nezirovic.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-OP-001_CourtListener_reported_opinion_1801987.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-OP-004_CourtListener_F_Supp_831_volume_index.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-OP-006_CASE_LAW_constructed_candidate_0287-01.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-OP-008_CourtListener_reported_opinion_1801987_attachment.pdf`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-US-001_DOJ_OIP_FOIA.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-US-002_State_Department_FOIA.html`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/unresolved_legal_questions.md`
- `MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/legal_proceedings.csv`
- ... and 164 more; see the CSV/JSON inventory.

Report and research outputs:

- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/evidence_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/request_status.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase16a/s017/s017_validation_summary.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase17/_fix_reports.py`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase18/_build_phase18_reports.py`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_entity_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_relationship_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase5_research_gap_rankings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/prosecution_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/research_gap_ranking.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/research_gap_ranking.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/validation_report_phase3.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/validation_report_phase4.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/journalist_package/LEGAL_ACCOUNTABILITY_SUMMARY.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/kibby_proceedings_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_EXECUTIVE_SUMMARY.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase21/PHASE21_RESEARCH_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/CHATGPT_RESEARCH_KNOWLEDGE_RECOVERY_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_EXECUTIVE_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase22/PHASE22_NEW_LEADS_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_EXECUTIVE_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase23/PHASE23_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_JUDGMENT_RETRIEVAL_PRIORITY.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_TECCOMA_PROPERTY_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase24/PHASE24_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_CORONIAL_INVESTIGATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_EXECUTIVE_INVESTIGATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_PRIORITY_DOCUMENT_ACQUISITION.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase25/PHASE25_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase26/PHASE26_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/EVIDENCE_GAPS_AND_PRIORITIES.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/FINANCIAL_RECONCILIATION.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase27/PHASE27_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/ESTATE_FINANCIAL_RECONCILIATION.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase30/PHASE30_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/evidence_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_entity_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_relationship_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/phase5_research_gap_rankings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/prosecution_gaps.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/research_gap_ranking.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/validation_report_phase4.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_ARCHIVAL_DISCOVERY_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_COMPLETION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_PRIORITY_RESEARCH_GAPS.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE5_QA_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_31/PHASE_31_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_01/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_02/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_03/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_04/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_05/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_06/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_07/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_08/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_09/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/00_ADMIN/agent_10/report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/05_ALIASES/verification_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/08_OLINDA_LFAC/lfac_financial_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/08_OLINDA_LFAC/olinda_1445_2021_2025_transaction_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/09_HISTORICAL_SOURCES/discovery_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/10_NEW_DISCOVERIES/discovery_reports.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/broken_reference_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/duplicate_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/financial_consistency_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/identity_conflict_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/missing_source_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/title_reference_consistency_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/11_DATABASE/validation_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/confirmed_findings.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/contradictions.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/executive_summary.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/full_investigation_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/next_phase_recommendations.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/13_FINAL_REPORT/unresolved_questions.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_33/03_PRIORITY_LEADS/next_actions.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_33/13_FINAL_REPORT/phase_33_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_33/PHASE_33_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/02_RECONCILIATION/identity_hypotheses.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/02_RECONCILIATION/lead_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/02_RECONCILIATION/proceedings_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/02_RECONCILIATION/property_entity_crosswalk.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/04_PRIORITIES/priority_queue.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_34/PHASE_34_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/09_NEXT_PHASE/phase36_acnc_financial_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/09_NEXT_PHASE/phase36_property_finance_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/10_VALIDATION/integrity_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_35/PHASE_35_VALIDATION_REPORT.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/08_FINDINGS/phase36_integrated_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/09_NEXT_PHASE/phase37_priority_queue.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_36/10_VALIDATION/phase36_validation_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/01_PROPERTY/parcel_identity_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/04_FINANCIAL/cash_flow_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/04_FINANCIAL/disposal_reconciliation.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/05_PURCHASER/purchaser_identity_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/06_FINDINGS/phase37_integrated_report.md`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/08_VISUALISATION/financial_disposal_reconciliation.mmd`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/09_NEXT_PHASE/phase38_priority_queue.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_37/10_VALIDATION/phase37_validation_report.md`
- ... and 1,158 more; see the CSV/JSON inventory.

## Duplicate assessment

Exact duplicate groups were calculated from ordinary-file SHA-256 values and
LFS object SHA-256 values. Duplicate membership is evidence for reconciliation,
not permission to delete or collapse files.

- **Duplicate hash groups:** 424
- **Files in duplicate groups:** 2,583

| SHA-256 | Members | Example paths |
|---|---:|---|
| `1560a2a68ead126e6bcf6c2e79ee0471a289c37dd483c2f43d207717ebdf69bc` | 20 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/data_visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/data_visual_intelligence/geographic_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/geographic_explorer.json; ... (12 more) |
| `4f0df094ed2bca1af5e50c9401a549764f8a9f59b70ca0ca814f82e56b401f28` | 20 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/data_visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/data_visual_intelligence/timeline_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/timeline_explorer.json; ... (12 more) |
| `53d1db11cf62b931228eeae04593ca769319b38a8374144f441e9a765aa3f3e5` | 20 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/data_visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/data_visual_intelligence/entity_relationship_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/entity_relationship_explorer.json; ... (12 more) |
| `6994e26193f3bca6727c01c3096e351365f6e76111e179ab6956692eb035637b` | 20 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/data_visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/data_visual_intelligence/legal_accountability_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/legal_accountability_explorer.json; ... (12 more) |
| `7201a32ef1b9bfa1bba91acdddac3bee992297109d97b1c86f3edd876db7c5de` | 20 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/data_visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/data_visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/data_visual_intelligence/evidence_provenance_explorer.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/evidence_provenance_explorer.json; ... (12 more) |
| `3f970570f952012f440752b55a8af6aa93566fffe7f2b1847aa52694c9e547ef` | 16 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/extracted_text/DL_148_rtf_copy_raw.txt; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/148.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/sources/extracted_text/DL_148_rtf_copy_raw.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/sources/originals/148.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/extracted_text/DL_148_rtf_copy_raw.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/originals/148.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/extracted_text/DL_148_rtf_copy_raw.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/originals/148.rtf; ... (8 more) |
| `0de5eb93b0a4004d3806a52f2abf163ae755b28be85ed3c2f0d105fdcb6d266c` | 15 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/claim_source_crossref.csv; ... (7 more) |
| `2060942657e572e292bfab01bf262d26f62df9694f8950c87daac9047c4b8140` | 15 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/notes/contradictions.md; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/notes/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase3_backup_2026-11-15/notes/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/notes/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/contradictions.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/notes/contradictions.md; ... (7 more) |
| `5f59b2ce6a59496028b2faac942a5740a1eb0941eba06ded9d360ad91edc5ac2` | 15 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/locations.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase3_backup_2026-11-15/data/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/locations.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/locations.csv; ... (7 more) |
| `7ef8445f4860f90d015f5b54c1f494982b4eb1ddf311d6c3a4824651ca48a447` | 15 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase3_backup_2026-11-15/data/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/prosecution_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/prosecution_gaps.csv; ... (7 more) |
| `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 15 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/PHASE_32/12_PROVENANCE/working/creese_2022_vsc_153_austlii.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/Extradition_HamiltonByrne_courtlistener.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-001_CourtListener_Garcia.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-002_CourtListener_Molnar.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-DO-003_CourtListener_Nezirovic.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/HAMILTON_BYRNE_EXTRADITION_1993_PUBLIC_SOURCES/HB-OP-001_CourtListener_reported_opinion_1801987.html; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/tools/visual_evidence/tests/__init__.py; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/tools/visual_evidence/visual_evidence/adapters/__init__.py; ... (7 more) |
| `3c50b70dd7da63bfa5d126c7fe7ad361cda3d9f023fe498905dc3fcc54023dfd` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/entity_verification_audit_phase4.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/entity_verification_audit_phase4.csv; ... (6 more) |
| `52424c90379d1151ceb644f94c0666be87941dc26a67796a72044c2c436f4eb6` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/updated_entity_relationships.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/updated_entity_relationships.json; ... (6 more) |
| `8ccb41b738cbbe61e8da3d4787fe13f56e868555e05abb71410a85db50a90aab` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/research_gap_ranking.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/research_gap_ranking.json; ... (6 more) |
| `8da095d07efc07e3056b65fea49d7b531df397e03d893b00887ec5b0e1b2bf35` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/validation_report_phase4.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/validation_report_phase4.json; ... (6 more) |
| `aa7f44c5f52045337330d46a04646dc61dadb8d31f2a36ec76d063ed166e30a2` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase3_backup_2026-11-15/data/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/institutional_actions.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/institutional_actions.csv; ... (6 more) |
| `e918514a661a62ae0df9e6a25f2d64d81f6a1ded137a90b67fc485d685061c7b` | 14 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/phase4_visual_intelligence_app/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/updated_investigation_timeline.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/updated_investigation_timeline.json; ... (6 more) |
| `0213dc08df06631f89bb2deca3a9b85e4969fc57e588314dee122beef7354f07` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/extracted_text/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/extracted_text/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/extracted_text/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/extracted_text/PROV_9BF05092_Research_Notes.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Research_Notes.txt; ... (5 more) |
| `57f4fceb185a3a2faf0e4df14ac6d2b33c606af47c3adb264bfe0f20f040b7bb` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/lead_discovery_queue.json; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/lead_discovery_queue.json; ... (5 more) |
| `9e5f58a1d0992f9c53bddb5062dcf326f8211b1c20324d84cb3fb396b6419cd8` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/extracted_text/PROV_9BF05092_Complete_Archive_Text.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_Complete_Archive_Text.txt; ... (5 more) |
| `ad43b95b1f6bbfbaf9a1eebc059fba86e1998ef3d11f85ea48e0856afd96658f` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/sources/originals/153.rtf; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase9_backup_20261116_141431/sources/originals/153.rtf; MASTER_ARCHIVE/02_RAW_EVIDENCE/EXTERNAL_DOWNLOAD_CANDIDATES/EXT-003_153.rtf; ... (5 more) |
| `ae6d8deab8ac88e5dff13c690374f24c3a60a507e7c212c839d9272d23282236` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/claim_source_crossref.md; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/reports/phase8/pre_modification_backups/master_claim_source_crossref.csv.bak; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/claim_source_crossref.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/master_claim_source_crossref.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/claim_source_crossref.md; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase8_backup_20261116_131414/data/master_claim_source_crossref.csv; ... (5 more) |
| `c600a76f727cf989951d553af0e9d6525558f6d55a924ae2f19b4d51130579d5` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/extracted_text/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/extracted_text/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/extracted_text/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/extracted_text/PROV_9BF05092_RAW_OCR.txt; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/sources/originals/preserved_S017_pre_verification/PROV_9BF05092_RAW_OCR.txt; ... (5 more) |
| `cc89c1ca991415000af6dab27c1fb1eea2fd4b931fedc932e2610ec0fdac5444` | 13 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_full_backup_2026-11-15_pre_master/data/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/evidence_gaps.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/evidence_gaps.csv; ... (5 more) |
| `062c4178bedf22334fc39a2cd24d72e6b44ad4f31cf5902f741d3a41bc49e1e2` | 12 | MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/phase4_visual_intelligence_app/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/data/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase5_backup_2026-11-15/phase4_visual_intelligence_app/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/data/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase6_backup_20261116_124330/phase4_visual_intelligence_app/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/data/allegation_corroboration_matrix.csv; MASTER_ARCHIVE/01_PHASES/SNAPSHOTS/lake-eildon-the-family_phase7_backup_20261116_125923/phase4_visual_intelligence_app/allegation_corroboration_matrix.csv; ... (4 more) |

## Unclassified and review-required material

The following rows are provisionally review-required because their path does
not establish a safe archive layer or because they are top-level control
material. This label is not `NOT ESTABLISHED` and is not an investigative
conclusion.

- **Review-required rows:** 1,347
- **Sensitive-topic path flags:** 2,103
- **Archive containers not opened:** 7
- **Generated/presentation flags:** 4

- `.gitattributes`
- `.gitignore`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/_phase6_baseline_filelist_tmp.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/_tmp_file_inventory.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/allegation_corroboration_matrix.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/entities.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/entity_verification_audit_phase4.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/final_validation.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/full_investigation_starting_audit.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/institutional_actions.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/institutional_network.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/lead_discovery_queue.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/lead_discovery_queue.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/legal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/locations.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_criminal_proceedings.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_research_queue.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/master_timeline.json`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/claim_provenance.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/document_index.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/new_leads.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/s017_page_image_hashes.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/source_dependencies.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase12/uk_2012_document_dispatch_and_return.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/PHASE13_INPUT_INTEGRITY.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G01.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G08_12.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G17_21.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G26.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G32_37.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G44_51.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_contact_sheets/contact_G53.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G01_P1_p01.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G02_P1_p02.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G03_P1_p03.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G04_P1_p04.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G05_P1_p05.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G06_P1_p06.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G07_P1_p07.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G08_P1_p08.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G09_P1_p09.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G10_P1_p10.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G11_P1_p11.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G12_P1_p12.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G13_P1_p13.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G14_P1_p14.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G15_P1_p15.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G16_P1_p16.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G17_P1_p17.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G18_P1_p18.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G19_P1_p19.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G20_P1_p20.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G21_P1_p21.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G22_P1_p22.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G23_P1_p23.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G24_P1_p24.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G25_P1_p25.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G26_P2_p01.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G27_P2_p02.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G28_P2_p03.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G29_P2_p04.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G30_P2_p05.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G31_P2_p06.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G32_P2_p07.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G33_P2_p08.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G34_P2_p09.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G35_P2_p10.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G36_P2_p11.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G37_P2_p12.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G38_P2_p13.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G39_P2_p14.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G40_P2_p15.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G41_P2_p16.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G42_P2_p17.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G43_P2_p18.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G44_P2_p19.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G45_P2_p20.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G46_P2_p21.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G47_P2_p22.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G48_P2_p23.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G49_P2_p24.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G50_P2_p25.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G51_P3_p01.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G52_P3_p02.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G53_P3_p03.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G54_P3_p04.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G55_P3_p05.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G56_P3_p06.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase13/s017_thumbnails/G57_P3_p07.jpg`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/PHASE14_BASELINE_RECHECK.csv`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G01_P1_p01_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G08_P1_p08_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G09_P1_p09_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G10_P1_p10_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G11_P1_p11_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G12_P1_p12_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G17_P1_p17_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G18_P1_p18_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G19_P1_p19_rendered.png`
- `MASTER_ARCHIVE/01_PHASES/CANONICAL_WORKSPACE/data/phase14/s017_rendered/G20_P1_p20_rendered.png`
- ... and 1,247 more; see the CSV/JSON inventory.

## Proposed destination architecture

The new private repository has been created with the following structure-only
scaffold. No source files have been migrated:

```text
00_ADMINISTRATION
01_MASTER_INDEX
02_PEOPLE
03_ORGANISATIONS
04_LOCATIONS_PROPERTIES
05_RELATIONSHIPS_NETWORKS
06_CASES_EVENTS
07_DOCUMENT_ARCHIVE
08_LEGAL_RECORDS
09_GOVERNMENT_RECORDS
10_MEDIA_ARCHIVE
11_RESEARCH_ANALYSIS
12_EVIDENCE_CROSS_REFERENCES
13_ACQUISITION_LOGS
14_AUDITS_VALIDATION
15_EXPORTS_REPORTS
99_QUARANTINE
```

The detailed directory contracts are in `ARCHITECTURE.md` and each
top-level `README.md`. The central document archive is the only intended
canonical document location; entity profiles reference document IDs instead
of duplicating files.

## Phase 1 limitations

- File relevance and entity identity were not inferred from filenames.
- Existing classifications were not changed.
- Source content was not copied into the new repository.
- LFS pointers were not hydrated; their declared sizes and object hashes were
  retained.
- Archive containers were not opened or restructured.
- No claims, relationships, people, organisations, locations, or cases were
  newly asserted.
- A later migration requires a reviewed map, source-by-source provenance,
  privacy review, and hash reconciliation.

## Required review decisions

1. Confirm the proposed directory contracts and permanent-ID policy.
2. Approve which existing records qualify for each master register.
3. Approve privacy and local-only handling for sensitive material.
4. Approve Git LFS/external storage boundaries for original evidence.
5. Review duplicate groups and unresolved/unclassified rows.
6. Only then authorize a controlled migration map and register population.
