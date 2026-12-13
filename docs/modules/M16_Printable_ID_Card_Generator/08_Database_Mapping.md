# M16-08 — Database Mapping | Printable ID Card Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Normative master column register
Logical baseline copied from Master SRS/DB (routine lines 1913 onward, ID replacement approved, question/paper families through M19). Inherited school-scoped UUID PK and audit columns follow approved master common convention; exact physical changes deferred. FK tenant equality, referenced history PROTECT/RESTRICT. No migrations.

| Table | Column | Type | Nullability | Default | FK target |
| --- | --- | --- | --- | --- | --- |
| id_card_templates | name | VARCHAR(120) | NOT NULL | — | — |
| id_card_templates | holder_type | VARCHAR(20) | NOT NULL | — | — |
| id_card_templates | version | INTEGER | NOT NULL | — | — |
| id_card_templates | layout_json | JSONB | NOT NULL | — | — |
| id_card_templates | status | VARCHAR(20) | NOT NULL | draft | — |
| issued_id_cards | student_id | UUID | NULL | — | students.id |
| issued_id_cards | staff_id | UUID | NULL | — | staff.id |
| issued_id_cards | template_id | UUID | NOT NULL | — | id_card_templates.id |
| issued_id_cards | document_no | VARCHAR(40) | NOT NULL | — | — |
| issued_id_cards | issue_date | DATE | NOT NULL | — | — |
| issued_id_cards | expiry_date | DATE | NULL | — | — |
| issued_id_cards | snapshot | JSONB | NOT NULL | — | — |
| issued_id_cards | file_id | UUID | NULL | — | media_files.id |
| issued_id_cards | status | VARCHAR(20) | NOT NULL | issued | — |

## Constraint and index register
| Table | Master/derived constraint | Index candidate (proposal; no duplicate unique index) |
| --- | --- | --- |
| id_card_templates | U(school_id,name,version); approved immutable; student/staff only | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |
| issued_id_cards | Exactly one holder; U(school_id,document_no); immutable snapshot; expiry>=issue date | FK and scope/status/date access paths; verify query plans in 00.06; unique key as specified |

## Input-to-storage mapping
| ID | Field | Authority/storage | Rule |
| --- | --- | --- | --- |
| ID-IN-001 | template name | id_card_templates.name | Nonblank <=120; school-scoped |
| ID-IN-002 | holder type | id_card_templates.holder_type | student/staff only |
| ID-IN-003 | source template | id_card_templates.id | Exact version; authorized clone |
| ID-IN-004 | dimensions and orientation | id_card_templates.layout_json | Proposed CR80 85.60×53.98 mm; safe bounds |
| ID-IN-005 | placeholder set | id_card_templates.layout_json | Allowlisted minimum fields; no sensitive fields |
| ID-IN-006 | layout coordinates and styles | id_card_templates.layout_json | Typed bounded JSON, no executable code |
| ID-IN-007 | school logo and branding | M04 read / issued snapshot | Authorized pinned media; original design preserved |
| ID-IN-008 | preview sample/holder | query only | Synthetic or exact authorized holder; no persistence |
| ID-IN-009 | review decision | shared approval record (mapping gap) | Approve/return; exact layout fingerprint |
| ID-IN-010 | student reference | issued_id_cards.student_id | Exactly one of student/staff; M06 eligible holder |
| ID-IN-011 | staff reference | issued_id_cards.staff_id | Canonical staff identity; M07/08/09 eligibility |
| ID-IN-012 | holder search context | query only | Year/class/section or department/type; scoped |
| ID-IN-013 | required field readiness | derived from layout/holder | Missing required field blocks issuance |
| ID-IN-014 | approved template ID | issued_id_cards.template_id | Exact version; holder type match; approved/current eligibility |
| ID-IN-015 | issue date | issued_id_cards.issue_date | Explicit school date; not after expiry |
| ID-IN-016 | expiry date | issued_id_cards.expiry_date | >= issue date |
| ID-IN-017 | document number | issued_id_cards.document_no | Unique school-scoped immutable number |
| ID-IN-018 | snapshot | issued_id_cards.snapshot | Pinned allowed fields, media/template/renderer refs |
| ID-IN-019 | file ref | issued_id_cards.file_id | Private authorized artifact, checksum gap |
| ID-IN-020 | bulk holder IDs | operation input (mapping gap) | Unique exact holders; valid preview and permission |
| ID-IN-021 | preview fingerprint | operation receipt (mapping gap) | Exact selection/template/dates/source revision |
| ID-IN-022 | issued record ID | issued_id_cards.id | Authorized exact record; no current profile substitution |
| ID-IN-023 | replacement reason | shared audit / lineage gap | Mandatory for replacement; old ID linked |
| ID-CTX-001 | school context | M05 actor/session; not client-authoritative | Server-derived school ID; deny cross-school access |
| ID-CTX-002 | expected revision | shared concurrency contract; storage mapping gap if absent | Required mutable action; stale -> conflict, no write |
| ID-CTX-003 | operation ID | shared idempotency receipt; canonical contract | Required issue/generate/apply/publish or retryable operation; same key/different payload -> conflict |
| ID-CTX-004 | decision/reason | shared approval/audit where applicable | Nonblank reason for return, archive, cancel, correction; scoped authority |

## Relationship register
| From | Column | To | Integrity |
| --- | --- | --- | --- |
| issued_id_cards | student_id | students.id | Same school; historical/reference protection |
| issued_id_cards | staff_id | staff.id | Same school; historical/reference protection |
| issued_id_cards | template_id | id_card_templates.id | Same school; historical/reference protection |
| issued_id_cards | file_id | media_files.id | Same school; historical/reference protection |

## Unresolved physical design (not silently implemented)
Template approval revision, card-number allocation, replacement lineage and idempotent bulk receipt, artifact checksum/retry state; no RFID objects.

Changes must be proposed in STEP 00.06 with impact on earlier modules and exact DDL/test strategy. Existing shared objects must be reused. No invented approved columns for mapping gaps.
