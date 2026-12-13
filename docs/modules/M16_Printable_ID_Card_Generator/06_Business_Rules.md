# M16-06 — Business Rules | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| ID-BR-001 | ID-F-001 | M05 scoped access | Unauthorized layout not listed |
| ID-BR-002 | ID-F-002 | Allowed types student/staff; no device fields | RFID input rejected as out of scope |
| ID-BR-003 | ID-F-003 | Approved layout immutable | Original issued card still references old template |
| ID-BR-004 | ID-F-004 | No new use, existing issued records retained | Existing card can still be reprinted |
| ID-BR-005 | ID-F-005 | Physical sizes/print rules proposed; no arbitrary HTML/script | Unsafe template content rejected |
| ID-BR-006 | ID-F-006 | M04 authoritative, original logo protected | Missing logo shown as readiness issue if required |
| ID-BR-007 | ID-F-007 | No real PII in sample defaults | Sample marked as preview, not issued |
| ID-BR-008 | ID-F-008 | Minimum approved fields only; no NID/salary/guardian secrets | Cross-school holder denied |
| ID-BR-009 | ID-F-009 | Validate layout schema and print bounds; no auto approval | Invalid field placeholder blocks submit |
| ID-BR-010 | ID-F-010 | M05 authorized reviewer; exact immutable approved version | Edit after submit invalidates review |
| ID-BR-011 | ID-F-011 | M06 authoritative identity and effective enrollment | Other class unauthorized record absent |
| ID-BR-012 | ID-F-012 | M07/M08/M09 effective designation; no duplicate staff master | Inactive or unverified holder flagged |
| ID-BR-013 | ID-F-013 | Exactly one holder; required photo policy unresolved until approved | Both student and staff ID rejected |
| ID-BR-014 | ID-F-014 | Current fields resolved from sources; no document number allocation on preview | Preview repeated does not create issue row |
| ID-BR-015 | ID-F-015 | Unique document no; dates valid; atomic idempotency | Same operation returns same document no |
| ID-BR-016 | ID-F-016 | Never re-read current identity for historical render | Changed student name does not alter issued content |
| ID-BR-017 | ID-F-017 | Scope enforced at each access; no public raw file URL | Unauthorized download denied |
| ID-BR-018 | ID-F-018 | Exact selection + revision fingerprint; no silent skip | Duplicate holder identified |
| ID-BR-019 | ID-F-019 | Recheck all holders; atomicity/partial policy to approve before implementation | Stale eligibility prevents unsafe issuance |
| ID-BR-020 | ID-F-020 | Only authorized results; retry without duplicates | Failed render not misreported as successful print |
| ID-BR-021 | ID-F-021 | No editing snapshot or document no | Old class/designation preserved |
| ID-BR-022 | ID-F-022 | No new identity data or new doc no | Profile update does not alter reprint |
| ID-BR-023 | ID-F-023 | Original immutable; exact replacement state policy pending | Old record remains readable; no overwritten snapshot |
| ID-BR-024 | I-01 | Propose standard CR80 85.60×53.98 mm, landscape/portrait allowed by approved layout, single-sided template baseline; use mm units with minimum safe margin 2 mm (proposal). Student fields: school/logo, name, student code, class/section, photo if template requires; staff: school/logo, name, staff code, designation, optional photo. Document no and issue/expiry if applicable. NID, address, phone, guardian private details, salary excluded. Required photo missing blocks issue; never invent photo. | Wrong holder type or NID placeholder denied; content outside safe bounds blocks approval. |
| ID-BR-025 | I-02 | Use school-scoped sequential document code proposal ID-YYYY-###### (immutable), allocate under lock only on issue; number never reused. Exactly one holder; approved template version, dates and authoritative eligible holder captured. Bulk preview lists failures; confirm only fully valid selected batch, atomic DB issue; artifact render retry separate, no new card on retry. Controlled replacement issues new number and marks old superseded using audit lineage, not deleting. Reprint same bytes if available, otherwise pinned snapshot and verified renderer, no current data. | Repeat operation same issue; changed name does not alter old card; invalid member prevents bulk issuance. |
| ID-BR-026 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| ID-BR-027 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| ID-BR-028 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| ID-BR-029 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| ID-BR-030 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| ID-BR-031 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| ID-BR-032 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| ID-BR-033 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| I-01 | Propose standard CR80 85.60×53.98 mm, landscape/portrait allowed by approved layout, single-sided template baseline; use mm units with minimum safe margin 2 mm (proposal). Student fields: school/logo, name, student code, class/section, photo if template requires; staff: school/logo, name, staff code, designation, optional photo. Document no and issue/expiry if applicable. NID, address, phone, guardian private details, salary excluded. Required photo missing blocks issue; never invent photo. | Wrong holder type or NID placeholder denied; content outside safe bounds blocks approval. | Exact print calibration and Bengali font verified Phase06; alternative sizes/duplex not assumed. |
| I-02 | Use school-scoped sequential document code proposal ID-YYYY-###### (immutable), allocate under lock only on issue; number never reused. Exactly one holder; approved template version, dates and authoritative eligible holder captured. Bulk preview lists failures; confirm only fully valid selected batch, atomic DB issue; artifact render retry separate, no new card on retry. Controlled replacement issues new number and marks old superseded using audit lineage, not deleting. Reprint same bytes if available, otherwise pinned snapshot and verified renderer, no current data. | Repeat operation same issue; changed name does not alter old card; invalid member prevents bulk issuance. | Sequence, replacement lineage, artifact retry schema in 00.06; no QR/RFID or public lookup. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| ID-T-001 | ID-F-001 | Unauthorized layout not listed | Planned; execute at relevant implementation phase |
| ID-T-002 | ID-F-002 | RFID input rejected as out of scope | Planned; execute at relevant implementation phase |
| ID-T-003 | ID-F-003 | Original issued card still references old template | Planned; execute at relevant implementation phase |
| ID-T-004 | ID-F-004 | Existing card can still be reprinted | Planned; execute at relevant implementation phase |
| ID-T-005 | ID-F-005 | Unsafe template content rejected | Planned; execute at relevant implementation phase |
| ID-T-006 | ID-F-006 | Missing logo shown as readiness issue if required | Planned; execute at relevant implementation phase |
| ID-T-007 | ID-F-007 | Sample marked as preview, not issued | Planned; execute at relevant implementation phase |
| ID-T-008 | ID-F-008 | Cross-school holder denied | Planned; execute at relevant implementation phase |
| ID-T-009 | ID-F-009 | Invalid field placeholder blocks submit | Planned; execute at relevant implementation phase |
| ID-T-010 | ID-F-010 | Edit after submit invalidates review | Planned; execute at relevant implementation phase |
| ID-T-011 | ID-F-011 | Other class unauthorized record absent | Planned; execute at relevant implementation phase |
| ID-T-012 | ID-F-012 | Inactive or unverified holder flagged | Planned; execute at relevant implementation phase |
| ID-T-013 | ID-F-013 | Both student and staff ID rejected | Planned; execute at relevant implementation phase |
| ID-T-014 | ID-F-014 | Preview repeated does not create issue row | Planned; execute at relevant implementation phase |
| ID-T-015 | ID-F-015 | Same operation returns same document no | Planned; execute at relevant implementation phase |
| ID-T-016 | ID-F-016 | Changed student name does not alter issued content | Planned; execute at relevant implementation phase |
| ID-T-017 | ID-F-017 | Unauthorized download denied | Planned; execute at relevant implementation phase |
| ID-T-018 | ID-F-018 | Duplicate holder identified | Planned; execute at relevant implementation phase |
| ID-T-019 | ID-F-019 | Stale eligibility prevents unsafe issuance | Planned; execute at relevant implementation phase |
| ID-T-020 | ID-F-020 | Failed render not misreported as successful print | Planned; execute at relevant implementation phase |
| ID-T-021 | ID-F-021 | Old class/designation preserved | Planned; execute at relevant implementation phase |
| ID-T-022 | ID-F-022 | Profile update does not alter reprint | Planned; execute at relevant implementation phase |
| ID-T-023 | ID-F-023 | Old record remains readable; no overwritten snapshot | Planned; execute at relevant implementation phase |
| ID-T-024 | I-01 | Wrong holder type or NID placeholder denied; content outside safe bounds blocks approval. | Planned |
| ID-T-025 | I-02 | Repeat operation same issue; changed name does not alter old card; invalid member prevents bulk issuance. | Planned |
| ID-T-026 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| ID-T-027 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| ID-T-028 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| ID-T-029 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| ID-T-030 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| ID-T-031 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| ID-T-032 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| ID-T-033 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

