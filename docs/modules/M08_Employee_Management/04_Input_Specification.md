# M08-04 — Input Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

R required, O optional, C conditional; repeating row requiredness applies only within entered rows. All types/limits beyond explicit master baseline are proposed; M06 reused values retain accepted requirements. Server validates, client feedback not sole enforcement.

## Baseline logical fields
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| EM-IN-001 | Bangla name | text | R | staff.name_bn | P02 | Nonblank max200 |
| EM-IN-002 | English name | text | R | staff.name_en | P02 | Nonblank max200 |
| EM-IN-003 | Photo | image | O/C | staff.photo_id | P02,P03 | Private validated JPEG/PNG/WebP 5MB proposed |
| EM-IN-004 | DOB | date | O/C | staff.dob | P02 | Valid not future |
| EM-IN-005 | Gender | select | O/C | staff.gender | P02 | Approved enum pending |
| EM-IN-006 | NID | text | C | staff.nid | P02 | Protected text max32; B-02 trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits; blank NULL |
| EM-IN-007 | Phone | text | R | staff.phone | P02 | Valid max32, preserve leading zero |
| EM-IN-008 | Email | email | O | staff.email | P02 | Valid max254; not login identity |
| EM-IN-009 | Address | textarea | O | staff.address | P02 | Max2000 proposed |
| EM-IN-010 | Designation | FK | R | staff.designation_id / M09 appointment | P02,P07 | Valid employee-compatible M09 designation |
| EM-IN-011 | Department | FK | C | employees.department_id | P02,P07 | Valid department; B-06: match designation department if present; otherwise explicitly selected compatible enabled department or NULL |
| EM-IN-012 | Employment type | FK | R | staff.employment_type_id | P02,P07 | Valid M09 type |
| EM-IN-013 | Joining date | date | R | staff.joining_date | P02 | Valid initial service date |
| EM-IN-014 | Qualification degree | text | O row | staff_qualifications.degree | P02,P04 | Required max160 within row |
| EM-IN-015 | Qualification institution | text | O row | staff_qualifications.institution | P02,P04 | Required max200 within row |
| EM-IN-016 | Qualification subject | text | O row | staff_qualifications.subject | P02,P04 | Nullable max160 |
| EM-IN-017 | Passing year | integer | O row | staff_qualifications.passing_year | P02,P04 | Valid year; policy pending |
| EM-IN-018 | Qualification result | text | O row | staff_qualifications.result | P02,P04 | Nullable max80 |
| EM-IN-019 | Experience employer | text | O row | staff_experiences.institution | P02,P04 | Required max200 within row |
| EM-IN-020 | Experience designation | text | O row | staff_experiences.designation | P02,P04 | Required max120 within row |
| EM-IN-021 | Experience start | date | O row | staff_experiences.start_date | P02,P04 | Required within row |
| EM-IN-022 | Experience end | date | O row | staff_experiences.end_date | P02,P04 | Nullable; >= start |
| EM-IN-023 | Duty title | text | C | employee_duties.duty_title | P05 | Required max160 for duty |
| EM-IN-024 | Duty description | textarea | C | employee_duties.description | P05 | Nullable; max2000 proposed |
| EM-IN-025 | Duty start | date | C | employee_duties.start_date | P05 | Required for duty |
| EM-IN-026 | Duty end | date | C | employee_duties.end_date | P05 | Nullable; >= start |
| EM-IN-027 | Documents | file | O | staff_documents.file_id | P02,P06 | Private PDF/JPEG/PNG max10MB/file proposed |
| EM-IN-028 | Staff status | select | R | staff.status via HR | P02,P07 | Initial and effective state under M09; no bypass |

## Additional controls
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| EM-X-001 | Existing staff reference | UUID | C | staff.id | P02 | Verified same-school same-type identity only; opposite type blocked, no auto conversion (B-01) |
| EM-X-002 | Duplicate review decision | select | C | Shared protected staff_identity_reviews (B-02 candidate) | P02 | Bound to reviewed input |
| EM-X-003 | Change/review reason | text | C | audit or relevant record | P02,P05,P06,P07 | Required when applicable, max1000 proposed |
| EM-X-004 | Qualification row reference | UUID | C | staff_qualifications.id | P04 | Belongs to selected staff |
| EM-X-005 | Experience row reference | UUID | C | staff_experiences.id | P04 | Belongs to selected staff |
| EM-X-006 | Duty reference | UUID | C | employee_duties.id | P05 | Belongs to selected employee |
| EM-X-007 | Document type | select | C | staff_documents.document_type | P06 | Approved type max40 |
| EM-X-008 | Document reference | UUID | C | staff_documents.id | P06 | Belongs to selected staff |
| EM-X-009 | Report format | select | C | transient | P08 | PDF/XLSX/print |
| EM-X-010 | Confirm action | bool | C | transient | P02,P05,P06,P08 | Revalidate authority and state |

## Filter controls
| ID | Control | Pages | Validation/source |
| --- | --- | --- | --- |
| EM-FLT-001 | Search | P01,P08 | Authorized code/name max200 |
| EM-FLT-002 | Department | P01,P08 | M09 departments, nullable explicit |
| EM-FLT-003 | Designation | P01,P08 | M09 designation |
| EM-FLT-004 | Employment type | P01,P08 | M09 employment type |
| EM-FLT-005 | Staff status | P01,P08 | Effective HR state |
| EM-FLT-006 | Reference date | P03,P05,P07,P08 | Institution-local date or explicit authorized as-of |
| EM-FLT-007 | Employee reference | P03,P04,P05,P06,P07,P08 | Authorized employee ID |
| EM-FLT-008 | Duty state | P05,P08 | Effective/historical date-derived |
| EM-FLT-009 | Report type | P08 | Report registry |
| EM-FLT-010 | Pagination/sort | P01,P04,P05,P06,P07,P08 | Default25, stable sort |

## Automatic protected fields
| ID | Control | Pages | Source |
| --- | --- | --- | --- |
| EM-A-001 | Institution/actor | All | M05 trusted context |
| EM-A-002 | Employee/staff ID and code | P02,P03 | Shared staff identity; actual committed ID |
| EM-A-003 | Service duration | P03,P07 | M09 effective context |
| EM-A-004 | Effective appointment/status | P03,P07 | M09 source; not locally editable |
| EM-A-005 | Duty state | P05 | As-of period; no attendance inference |
| EM-A-006 | Account link/status | P03 | M05 actual state |
| EM-A-007 | Revision/dependency result | P02,P04,P05,P06,P07 | Server guard; proposed shared revision |
| EM-A-008 | Audit timestamps | All | Server metadata; restricted |

## Validation test register
| Test ID | Field | Expected |
| --- | --- | --- |
| EM-IT-001 | EM-IN-001 | Nonblank max200; invalid/unauthorized submission fails without partial mutation |
| EM-IT-002 | EM-IN-002 | Nonblank max200; invalid/unauthorized submission fails without partial mutation |
| EM-IT-003 | EM-IN-003 | Private validated JPEG/PNG/WebP 5MB proposed; invalid/unauthorized submission fails without partial mutation |
| EM-IT-004 | EM-IN-004 | Valid not future; invalid/unauthorized submission fails without partial mutation |
| EM-IT-005 | EM-IN-005 | Approved enum pending; invalid/unauthorized submission fails without partial mutation |
| EM-IT-006 | EM-IN-006 | Protected text max32; B-02 trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits; blank NULL; invalid/unauthorized submission fails without partial mutation |
| EM-IT-007 | EM-IN-007 | Valid max32, preserve leading zero; invalid/unauthorized submission fails without partial mutation |
| EM-IT-008 | EM-IN-008 | Valid max254; not login identity; invalid/unauthorized submission fails without partial mutation |
| EM-IT-009 | EM-IN-009 | Max2000 proposed; invalid/unauthorized submission fails without partial mutation |
| EM-IT-010 | EM-IN-010 | Valid employee-compatible M09 designation; invalid/unauthorized submission fails without partial mutation |
| EM-IT-011 | EM-IN-011 | Valid department; B-06: match designation department if present; otherwise explicitly selected compatible enabled department or NULL; invalid/unauthorized submission fails without partial mutation |
| EM-IT-012 | EM-IN-012 | Valid M09 type; invalid/unauthorized submission fails without partial mutation |
| EM-IT-013 | EM-IN-013 | Valid initial service date; invalid/unauthorized submission fails without partial mutation |
| EM-IT-014 | EM-IN-014 | Required max160 within row; invalid/unauthorized submission fails without partial mutation |
| EM-IT-015 | EM-IN-015 | Required max200 within row; invalid/unauthorized submission fails without partial mutation |
| EM-IT-016 | EM-IN-016 | Nullable max160; invalid/unauthorized submission fails without partial mutation |
| EM-IT-017 | EM-IN-017 | Valid year; policy pending; invalid/unauthorized submission fails without partial mutation |
| EM-IT-018 | EM-IN-018 | Nullable max80; invalid/unauthorized submission fails without partial mutation |
| EM-IT-019 | EM-IN-019 | Required max200 within row; invalid/unauthorized submission fails without partial mutation |
| EM-IT-020 | EM-IN-020 | Required max120 within row; invalid/unauthorized submission fails without partial mutation |
| EM-IT-021 | EM-IN-021 | Required within row; invalid/unauthorized submission fails without partial mutation |
| EM-IT-022 | EM-IN-022 | Nullable; >= start; invalid/unauthorized submission fails without partial mutation |
| EM-IT-023 | EM-IN-023 | Required max160 for duty; invalid/unauthorized submission fails without partial mutation |
| EM-IT-024 | EM-IN-024 | Nullable; max2000 proposed; invalid/unauthorized submission fails without partial mutation |
| EM-IT-025 | EM-IN-025 | Required for duty; invalid/unauthorized submission fails without partial mutation |
| EM-IT-026 | EM-IN-026 | Nullable; >= start; invalid/unauthorized submission fails without partial mutation |
| EM-IT-027 | EM-IN-027 | Private PDF/JPEG/PNG max10MB/file proposed; invalid/unauthorized submission fails without partial mutation |
| EM-IT-028 | EM-IN-028 | Initial and effective state under M09; no bypass; invalid/unauthorized submission fails without partial mutation |
| EM-IT-029 | EM-X-001 | Verified same-school same-type identity only; opposite type blocked, no auto conversion (B-01); invalid/unauthorized submission fails without partial mutation |
| EM-IT-030 | EM-X-002 | Bound to reviewed input; invalid/unauthorized submission fails without partial mutation |
| EM-IT-031 | EM-X-003 | Required when applicable, max1000 proposed; invalid/unauthorized submission fails without partial mutation |
| EM-IT-032 | EM-X-004 | Belongs to selected staff; invalid/unauthorized submission fails without partial mutation |
| EM-IT-033 | EM-X-005 | Belongs to selected staff; invalid/unauthorized submission fails without partial mutation |
| EM-IT-034 | EM-X-006 | Belongs to selected employee; invalid/unauthorized submission fails without partial mutation |
| EM-IT-035 | EM-X-007 | Approved type max40; invalid/unauthorized submission fails without partial mutation |
| EM-IT-036 | EM-X-008 | Belongs to selected staff; invalid/unauthorized submission fails without partial mutation |
| EM-IT-037 | EM-X-009 | PDF/XLSX/print; invalid/unauthorized submission fails without partial mutation |
| EM-IT-038 | EM-X-010 | Revalidate authority and state; invalid/unauthorized submission fails without partial mutation |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 supplemental control register
| ID | Field | Type | Applicability | Storage | Pages | Validation | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EM-NX-001 | Staff operation reference | UUID | A | staff_operation_receipts | P02 | Server-bound operation; retry idempotent | B-03 |
| EM-NX-002 | Identity review evidence | file reference | C | staff_identity_reviews.evidence_file_id | P02 | Private validated reference | B-02 |
| EM-NX-003 | Duty correction target | UUID | C | employee_duties.supersedes_duty_id | P05 | Same employee, current revision; no cycle | B-06 |

## R2 full field-to-section-to-storage register
| Input/control ID | Field | Section placement | Storage/handling | Validation/source |
| --- | --- | --- | --- | --- |
| EM-IN-001 | Bangla name | EM-P02-S02 | staff.name_bn | Nonblank max200 |
| EM-IN-002 | English name | EM-P02-S02 | staff.name_en | Nonblank max200 |
| EM-IN-003 | Photo | EM-P02-S05, EM-P03-S01 | staff.photo_id | Private validated JPEG/PNG/WebP 5MB proposed |
| EM-IN-004 | DOB | EM-P02-S02 | staff.dob | Valid not future |
| EM-IN-005 | Gender | EM-P02-S02 | staff.gender | Approved enum pending |
| EM-IN-006 | NID | EM-P02-S02 | staff.nid | Protected text max32; B-02 trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits; blank NULL |
| EM-IN-007 | Phone | EM-P02-S02 | staff.phone | Valid max32, preserve leading zero |
| EM-IN-008 | Email | EM-P02-S02 | staff.email | Valid max254; not login identity |
| EM-IN-009 | Address | EM-P02-S02 | staff.address | Max2000 proposed |
| EM-IN-010 | Designation | EM-P02-S03, EM-P07-S02 | staff.designation_id / M09 appointment | Valid employee-compatible M09 designation |
| EM-IN-011 | Department | EM-P02-S03, EM-P07-S02 | employees.department_id | Valid department; B-06: match designation department if present; otherwise explicitly selected compatible enabled department or NULL |
| EM-IN-012 | Employment type | EM-P02-S03, EM-P07-S02 | staff.employment_type_id | Valid M09 type |
| EM-IN-013 | Joining date | EM-P02-S03 | staff.joining_date | Valid initial service date |
| EM-IN-014 | Qualification degree | EM-P02-S04, EM-P04-S02 | staff_qualifications.degree | Required max160 within row |
| EM-IN-015 | Qualification institution | EM-P02-S04, EM-P04-S02 | staff_qualifications.institution | Required max200 within row |
| EM-IN-016 | Qualification subject | EM-P02-S04, EM-P04-S02 | staff_qualifications.subject | Nullable max160 |
| EM-IN-017 | Passing year | EM-P02-S04, EM-P04-S02 | staff_qualifications.passing_year | Valid year; policy pending |
| EM-IN-018 | Qualification result | EM-P02-S04, EM-P04-S02 | staff_qualifications.result | Nullable max80 |
| EM-IN-019 | Experience employer | EM-P02-S04, EM-P04-S03 | staff_experiences.institution | Required max200 within row |
| EM-IN-020 | Experience designation | EM-P02-S04, EM-P04-S03 | staff_experiences.designation | Required max120 within row |
| EM-IN-021 | Experience start | EM-P02-S04, EM-P04-S03 | staff_experiences.start_date | Required within row |
| EM-IN-022 | Experience end | EM-P02-S04, EM-P04-S03 | staff_experiences.end_date | Nullable; >= start |
| EM-IN-023 | Duty title | EM-P05-S02 | employee_duties.duty_title | Required max160 for duty |
| EM-IN-024 | Duty description | EM-P05-S02 | employee_duties.description | Nullable; max2000 proposed |
| EM-IN-025 | Duty start | EM-P05-S02 | employee_duties.start_date | Required for duty |
| EM-IN-026 | Duty end | EM-P05-S02 | employee_duties.end_date | Nullable; >= start |
| EM-IN-027 | Documents | EM-P02-S05, EM-P06-S02 | staff_documents.file_id | Private PDF/JPEG/PNG max10MB/file proposed |
| EM-IN-028 | Staff status | EM-P02-S03, EM-P07-S02 | staff.status via HR | Initial and effective state under M09; no bypass |
| EM-X-001 | Existing staff reference | EM-P02-S01 | staff.id | Verified same-school same-type identity only; opposite type blocked, no auto conversion (B-01) |
| EM-X-002 | Duplicate review decision | EM-P02-S06 | Shared protected staff_identity_reviews (B-02 candidate) | Bound to reviewed input |
| EM-X-003 | Change/review reason | EM-P02-S06, EM-P05-S04, EM-P06-S04, EM-P07-S04 | audit or relevant record | Required when applicable, max1000 proposed |
| EM-X-004 | Qualification row reference | EM-P04-S02 | staff_qualifications.id | Belongs to selected staff |
| EM-X-005 | Experience row reference | EM-P04-S03 | staff_experiences.id | Belongs to selected staff |
| EM-X-006 | Duty reference | EM-P05-S02 | employee_duties.id | Belongs to selected employee |
| EM-X-007 | Document type | EM-P06-S02 | staff_documents.document_type | Approved type max40 |
| EM-X-008 | Document reference | EM-P06-S02 | staff_documents.id | Belongs to selected staff |
| EM-X-009 | Report format | EM-P08-S04 | transient | PDF/XLSX/print |
| EM-X-010 | Confirm action | EM-P02-S06, EM-P05-S04, EM-P06-S04, EM-P08-S03 | transient | Revalidate authority and state |
| EM-NX-001 | Staff operation reference | EM-P02-S06 | staff_operation_receipts | Server-bound operation; retry idempotent |
| EM-NX-002 | Identity review evidence | EM-P02-S05 | staff_identity_reviews.evidence_file_id | Private validated reference |
| EM-NX-003 | Duty correction target | EM-P05-S02 | employee_duties.supersedes_duty_id | Same employee, current revision; no cycle |
| EM-FLT-001 | Search | EM-P01-S03, EM-P08-S02 | Transient authorized query | Authorized code/name max200 |
| EM-FLT-002 | Department | EM-P01-S03, EM-P08-S02 | Transient authorized query | M09 departments, nullable explicit |
| EM-FLT-003 | Designation | EM-P01-S03, EM-P08-S02 | Transient authorized query | M09 designation |
| EM-FLT-004 | Employment type | EM-P01-S03, EM-P08-S02 | Transient authorized query | M09 employment type |
| EM-FLT-005 | Staff status | EM-P01-S03, EM-P08-S02 | Transient authorized query | Effective HR state |
| EM-FLT-006 | Reference date | EM-P03-S01, EM-P05-S01, EM-P07-S01, EM-P08-S02 | Transient authorized query | Institution-local date or explicit authorized as-of |
| EM-FLT-007 | Employee reference | EM-P03-S01, EM-P04-S01, EM-P05-S01, EM-P06-S01, EM-P07-S01, EM-P08-S02 | Transient authorized query | Authorized employee ID |
| EM-FLT-008 | Duty state | EM-P05-S01, EM-P08-S02 | Transient authorized query | Effective/historical date-derived |
| EM-FLT-009 | Report type | EM-P08-S01 | Transient authorized query | Report registry |
| EM-FLT-010 | Pagination/sort | EM-P01-S06, EM-P04-S04, EM-P05-S04, EM-P06-S04, EM-P07-S04, EM-P08-S05 | Transient authorized query | Default25, stable sort |
| EM-A-001 | Institution/actor | Shared protected page context (not a visible editable input) | Server-derived / protected | M05 trusted context |
| EM-A-002 | Employee/staff ID and code | EM-P02-S01, EM-P03-S01 | Server-derived / protected | Shared staff identity; actual committed ID |
| EM-A-003 | Service duration | EM-P03-S04, EM-P07-S04 | Server-derived / protected | M09 effective context |
| EM-A-004 | Effective appointment/status | EM-P03-S05, EM-P07-S04 | Server-derived / protected | M09 source; not locally editable |
| EM-A-005 | Duty state | EM-P05-S01 | Server-derived / protected | As-of period; no attendance inference |
| EM-A-006 | Account link/status | EM-P03-S05 | Server-derived / protected | M05 actual state |
| EM-A-007 | Revision/dependency result | EM-P02-S01, EM-P04-S01, EM-P05-S01, EM-P06-S01, EM-P07-S01 | Server-derived / protected | Server guard; proposed shared revision |
| EM-A-008 | Audit timestamps | Shared protected page context (not a visible editable input) | Server-derived / protected | Server metadata; restricted |

## R2 dialog placement
| Dialog | Name | Page | Input IDs | Content | Guard |
| --- | --- | --- | --- | --- | --- |
| EM-MD-001 | Duplicate Staff Review | P02 | EM-IN-001, EM-IN-002, EM-IN-006, EM-X-001, EM-X-002, EM-X-003, EM-NX-002 | Shared protected match review; evidence/decision/reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-002 | Photo Upload | P02,P03 | EM-IN-003 | Private file/preview/replacement | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-003 | Qualification Editor | P02,P04 | EM-IN-014, EM-IN-015, EM-IN-016, EM-IN-017, EM-IN-018, EM-X-004 | Repeating row fields and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-004 | Experience Editor | P02,P04 | EM-IN-019, EM-IN-020, EM-IN-021, EM-IN-022, EM-X-005 | Employer/designation/dates and revision | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-005 | Duty Editor | P05 | EM-IN-023, EM-IN-024, EM-IN-025, EM-IN-026, EM-X-003, EM-X-006 | Title, description, dates, approved context | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-006 | End/Correct Duty | P05 | EM-IN-026, EM-X-003, EM-X-006, EM-NX-003 | Target, effective date, reason and impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-007 | Document Editor | P02,P06 | EM-IN-027, EM-X-003, EM-X-007, EM-X-008 | Type/file/replacement/archive reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| EM-MD-008 | Export Options | P03,P08 | EM-X-009, EM-X-010 | Report filters, format and authorization | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |

Protected controls A/NX-A remain server-owned, never client-editable. Validate presence, type, size, FK ownership, current revision and cross-field rules under lock. A missing optional input is NULL/not applicable, not invented. M05 role/permission is never granted by form field.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
