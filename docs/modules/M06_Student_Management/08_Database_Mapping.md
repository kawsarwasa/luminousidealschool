# M06 — Student Management: Database Mapping
- M06-08 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ২০টি Database Table Design (৭টি Existing M06, ৬টি New M06 ও ৭টি Reused Shared), ১৫টি Additional Column, ৪টি Constraint Definition Change, Permanent Student Identity ও Sequence, Guardian Relationship History, Historical Enrollment ও Effective Period, Historical Roll Ownership, Subject Assignment, Document ও Status History, Import Batch ও Row Persistence, Canonical Operation Receipt ও Idempotency, ৮৮টি Input ও ৫৬টি Output Mapping, ৩২টি Database Constraint, ২০টি Index Candidate, ৩৬টি Database Rule, ৪০টি Acceptance Test, ১২টি Dependency Decision, ERD, Atomic Transaction, Revision, Migration Sequence, Data Security, Shared Infrastructure এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-08 Documentation Push করে যাচাই করো। এরপর M06-09 UI/UX Wireframe-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Business rules](06_Business_Rules.md), [Integration](07_Module_Integration.md), [Master SRS](../../master/School_Management_Master_Plan.md), [M04 DB](../M04_School_Configuration/08_Database_Mapping.md), [M05 DB](../M05_User_Permission_Management/08_Database_Mapping.md).
- 20 table designs = 7 existing M06 + 6 new M06 + 7 reused shared. 13 M06-owned. 15 added columns on existing M06 tables, 4 constraint changes, 88 input/56 output mappings, 32 constraints, 20 index candidates, 36 rules, 40 tests, 12 decisions. No physical migration or code.

## Common columns and tenant integrity
UUID application-generated PK id; school_id UUID required FK schools; created_at/updated_at TIMESTAMPTZ required default now(), updated by service; created_by/updated_by nullable users FK where applicable. Tenant-safe composite (school_id,id) unique target + composite FK or equivalent DB-enforced integrity. Not repeated in registry. All non-null unless marked nullable/conditional; default values per registry. Append-only historical rows protected. No duplicate shared tables.

## Database object registry
| ID | Table | Classification | Columns and purpose |
|---|---|---|---|
| ST-DB-001 | students | Existing + extend | student_code VARCHAR(40) required immutable; name_bn/name_en VARCHAR(200) required; date_of_birth DATE required; birth_registration_no VARCHAR(32) NULL; gender VARCHAR(20) required; blood_group VARCHAR(8) NULL; religion VARCHAR(60) NULL; photo_id UUID NULL FK media_files; present_address TEXT required; permanent_address TEXT NULL; admission_date DATE required; previous_school VARCHAR(200) NULL; status VARCHAR(20) default active; NEW revision BIGINT default 1 |
| ST-DB-002 | guardians | Existing + extend | name VARCHAR(200) required; occupation VARCHAR(120) NULL; phone VARCHAR(32) NULL; address TEXT NULL; NEW revision BIGINT default 1 |
| ST-DB-003 | student_guardians | Existing + extend | student_id UUID FK students; guardian_id UUID FK guardians; relationship VARCHAR(30); is_primary BOOLEAN default false; is_emergency_contact BOOLEAN default false; NEW emergency_phone VARCHAR(32) NULL; linked_at TIMESTAMPTZ required; unlinked_at TIMESTAMPTZ NULL |
| ST-DB-004 | student_enrollments | Existing + extend | student_id UUID FK students; class_section_id UUID FK class_sections; academic_year_id UUID FK academic_years; roll_no INTEGER required; status VARCHAR(20) default active; effective_from DATE required; effective_to DATE NULL; NEW previous_enrollment_id UUID NULL self-FK |
| ST-DB-005 | student_subjects | Existing + extend | enrollment_id UUID FK student_enrollments; class_subject_id UUID FK class_subjects; subject_type VARCHAR(20) required; NEW effective_from DATE required; effective_to DATE NULL; voided_at TIMESTAMPTZ NULL |
| ST-DB-006 | student_documents | Existing + extend | student_id UUID FK students; document_type VARCHAR(40); file_id UUID FK media_files; NEW supersedes_document_id UUID NULL self-FK; archived_at TIMESTAMPTZ NULL |
| ST-DB-007 | student_status_history | Existing + extend | student_id UUID FK students; old_status VARCHAR(20) NULL; new_status VARCHAR(20); effective_date DATE; changed_by UUID FK users required; NEW enrollment_id UUID NULL FK student_enrollments; reason VARCHAR(1000) conditional; change_revision BIGINT required; supersedes_history_id UUID NULL self-FK |
| ST-DB-008 | student_code_sequences | New | last_allocated NUMERIC(37,0) required default 0; unique school |
| ST-DB-009 | student_roll_reservations | New | class_section_id UUID FK class_sections; student_id UUID FK students; roll_no INTEGER; reserved_at TIMESTAMPTZ; unique school/class-section/roll |
| ST-DB-010 | student_identity_reviews | New | operation_reference UUID; source_module VARCHAR(12); candidate_student_id UUID conditional FK students; resolved_student_id UUID NULL FK students; match_type VARCHAR(30); decision VARCHAR(30) default pending; review_reason VARCHAR(1000) conditional; evidence_file_id UUID NULL FK media_files; input_fingerprint VARCHAR(128) protected; reviewed_by UUID NULL FK users; reviewed_at TIMESTAMPTZ NULL |
| ST-DB-011 | student_import_batches | New | source_file_id UUID NULL FK media_files; template_version VARCHAR(40); status VARCHAR(20) default uploaded; revision BIGINT default 1; total_rows INTEGER NULL until validated; validation_fingerprint VARCHAR(128) NULL protected; expires_at TIMESTAMPTZ; committed_at TIMESTAMPTZ NULL; confirmed_by UUID NULL FK users; safe_result_summary JSONB NULL |
| ST-DB-012 | student_import_rows | New | batch_id UUID FK student_import_batches; source_row_no INTEGER; staged_data JSONB NULL protected temporary; validation_state VARCHAR(20); validation_findings JSONB NULL sanitized; identity_review_id UUID NULL FK student_identity_reviews; committed_student_id UUID NULL FK students; committed_enrollment_id UUID NULL FK student_enrollments; committed_outcome VARCHAR(30) NULL; unique batch/row |
| ST-DB-013 | student_operation_receipts | New | source_module VARCHAR(12); operation_type VARCHAR(40); operation_reference UUID; request_fingerprint VARCHAR(128) protected; student_id UUID NULL FK students; enrollment_id UUID NULL FK student_enrollments; committed_at TIMESTAMPTZ; safe_result_summary JSONB; unique school/source/operation_type/reference |
| ST-DB-014 | media_files | Shared | Reuse private files/photos schema |
| ST-DB-015 | user_profiles | Shared | Reuse M05 account link UP-DB-002 |
| ST-DB-016 | school_security_policies | Shared | Reuse UP-DB-015 authorization_revision |
| ST-DB-017 | account_provisioning_requests | Shared | Reuse UP-DB-018 actual provisioning outcome |
| ST-DB-018 | critical_events | Shared | Reuse UP-DB-019 append-only sanitized audit |
| ST-DB-019 | event_outbox | Shared | Reuse SC-DB-021 / UP-DB-020 |
| ST-DB-020 | event_deliveries | Shared | Reuse SC-DB-022 / UP-DB-021 |
External references outside count: schools, users, academic_years, school_mediums, classes, class_sections, class_subjects, admission_applications, admission_enrollments, exam_candidates, promotion_records. Ownership per M06-07.

## ERD and relationship register
- schools 1:N M06-owned tables; students 1:N student_guardians, student_enrollments, student_documents, student_status_history, student_roll_reservations; guardians 1:N student_guardians; academic_years/class_sections 1:N student_enrollments; class_sections 1:N student_roll_reservations; student_enrollments 1:N student_subjects and conditional status_history; class_subjects 1:N student_subjects; media_files 1:N student_documents; student_import_batches 1:N student_import_rows; students 1:0..1 user_profiles.
- Self-FK predecessor enrollment, superseded document/history; candidate/resolved student and evidence refs in reviews; import row references review/student/enrollment; receipts optional student/enrollment refs. Code sequence school-wise service relation, not direct student FK. All exact FKs in registry.
```mermaid
erDiagram
    students ||--o{ student_guardians : links
    guardians ||--o{ student_guardians : shares
    students ||--o{ student_enrollments : has
    student_enrollments ||--o{ student_subjects : assigns
    students ||--o{ student_documents : owns
    students ||--o{ student_status_history : records
    student_enrollments o|--o{ student_status_history : targets
    students ||--o{ student_roll_reservations : owns
    class_sections ||--o{ student_roll_reservations : scopes
    academic_years ||--o{ student_enrollments : scopes
    class_sections ||--o{ student_enrollments : places
    class_subjects ||--o{ student_subjects : configures
    media_files ||--o{ student_documents : references
    student_import_batches ||--o{ student_import_rows : contains
    students ||--o| user_profiles : links
```

## Identity, guardians and history
Student code immutable ST- prefix minimum six digits, max40, school-wise atomic locked sequence; validate legacy collision and exhaustion; no COUNT+1. Sequence may have gaps. Birth registration remains text; normalized nonblank uniqueness activated after exact approved normalization and cleanup/review. No duplicate normalization column. Name/DOB possible duplicate review, no merge by phone. Review decisions pending/reuse_existing/verified_separate/cancelled/correction_required; input fingerprint binds operation and identity, changed input invalidates review; evidence private, no raw identity duplication. 
Guardian phone not unique. Current relationships unlinked_at NULL; historical versions preserve linked_at/unlinked_at, primary/emergency designation, separate student-specific emergency_phone. Primary swap atomic, active student exactly one valid primary contact; shared master revision and authority reviewed. No duplicated parent name or age columns. 
Enrollment effective_from inclusive/to exclusive; previous_enrollment_id same student, no cycle; at most one valid effective placement per student/year, no overlap, no normal zero duration; corrections preserve referenced history. Future effective derived state, not stored enum. Profile/enrollment statuses per M06-06. Historical resolver uses period + status history as-of, not current status alone. Cancelled invalid record excluded from valid roster; replaced historical placement not additional student count. Date before withdrawal resolves previous active status. After withdrawal historical context may display but not active roster. No authorization boundary via view alone. 
Roll reservation means durable ownership, not admission seat reservation. Unique school/class_section/roll, same owner composite FK/equivalent; never another student, auto highest committed+1, unused gap manual allowed; returning same student only current/dependency review. Capacity and seat reservations coordinated with M10/M11/M12.
Subject assignment effective intervals, no overlap, controlled void only for erroneous assignment, normal removal closes period. M12 combination; preserve historical exam/result snapshots. Documents private media, created_at/by upload metadata; archive and replacement chain, no cross-student replacement. Status history enrollment_id NULL profile else specific enrollment; reason, effective date/revision and supersedes reference, append-only; same-day order by change_revision, old_status nullable initial. Correct by new row, not rewrite. Exact correction resolution/constraints to verify at implementation.

## Import and operation persistence
Batch lifecycle uploaded/validating/review required/ready/committing/committed/failed/expired/cancelled per M06-06. Row pending until validated, then mutually exclusive valid/error/review required. Distinct source rows, max2000, XLSX 10 MB. Counts derived, no editable duplicate counters; total_rows nullable until validated. Fingerprint/revision binds preview; all-or-nothing, recheck current identity, capacity/roll/subjects/authorization before final commit. Failure diagnostic may be stored separately but no partial business records/receipt/event. Committed refs and safe outcome retained; raw staged_data and source file cleaned as applicable after completion/expiry, 24-hour temporary staging. Repeated committed batch returns original authorized result. 
Receipt unique school/source_module/operation_type/operation_reference; fingerprint mismatch conflict; only committed success stored atomically. Same reference concurrent attempts no duplicate effect. Existing admission_enrollments (unique application) and promotion_records authoritative owner refs, no duplicate admission/promotion master, canonical shared M10/M11 conversion; import batch already idempotent, no mandatory redundant receipt. Receipt replay current authority checked. Protected fingerprints not exposed; no raw sensitive data in safe summaries.

## Additional column register
| ID | Table | Column |
|---|---|---|
| ST-COL-001 | students | revision |
| ST-COL-002 | guardians | revision |
| ST-COL-003 | student_guardians | emergency_phone |
| ST-COL-004 | student_guardians | linked_at |
| ST-COL-005 | student_guardians | unlinked_at |
| ST-COL-006 | student_enrollments | previous_enrollment_id |
| ST-COL-007 | student_subjects | effective_from |
| ST-COL-008 | student_subjects | effective_to |
| ST-COL-009 | student_subjects | voided_at |
| ST-COL-010 | student_documents | supersedes_document_id |
| ST-COL-011 | student_documents | archived_at |
| ST-COL-012 | student_status_history | enrollment_id |
| ST-COL-013 | student_status_history | reason |
| ST-COL-014 | student_status_history | change_revision |
| ST-COL-015 | student_status_history | supersedes_history_id |

## Existing constraint definition changes
| ID | Original | Replacement |
|---|---|---|
| ST-CHG-001 | Unique student/guardian/relationship | Current uniqueness and historical interval protection |
| ST-CHG-002 | One active enrollment per student/year | Non-overlapping effective placement intervals |
| ST-CHG-003 | Unique active roll in class_section | Durable roll ownership and non-overlapping roll usage |
| ST-CHG-004 | Unique enrollment/class_subject | Non-overlapping subject assignment history |
PostgreSQL range/exclusion or equivalent DB enforced protection; exact extension and migration verification Phase 01. Not weaker integrity. 

## Complete input mapping
| Input ID | Storage/handling |
|---|---|
| ST-001 | students.name_bn |
| ST-002 | students.name_en |
| ST-003 | students.date_of_birth |
| ST-004 | students.birth_registration_no |
| ST-005 | students.gender |
| ST-006 | students.blood_group |
| ST-007 | students.religion |
| ST-008 | students.photo_id → media_files |
| ST-009 | guardians.name + father relationship |
| ST-010 | guardians.occupation via father relationship |
| ST-011 | guardians.name + mother relationship |
| ST-012 | guardians.occupation via mother relationship |
| ST-013 | guardians.phone |
| ST-014 | students.present_address |
| ST-015 | students.permanent_address |
| ST-016 | class_sections.class_id |
| ST-017 | class_sections.section_id |
| ST-018 | student_enrollments.academic_year_id |
| ST-019 | students.admission_date |
| ST-020 | students.previous_school |
| ST-021 | guardians.name |
| ST-022 | student_guardians.relationship |
| ST-023 | student_guardians.emergency_phone |
| ST-024 | class_sections.medium_id |
| ST-025 | class_sections.shift_id |
| ST-026 | class_sections.group_id |
| ST-027 | student_subjects.class_subject_id |
| ST-028 | student_enrollments.roll_no + roll reservation |
| ST-029 | student_documents + media_files |
| ST-030 | students.status + status history |
| ST-X-001 | Guardian mode transient |
| ST-X-002 | guardians.id |
| ST-X-003 | student_guardians.id |
| ST-X-004 | guardians.occupation |
| ST-X-005 | student_guardians.is_primary |
| ST-X-006 | student_guardians.is_emergency_contact |
| ST-X-007 | Address copy transient |
| ST-X-008 | Trusted source/workflow, applicable receipt |
| ST-X-009 | student_identity_reviews.candidate_student_id |
| ST-X-010 | student_identity_reviews.decision |
| ST-X-011 | Review reason/status reason/sanitized audit |
| ST-X-012 | Applicable effective date |
| ST-X-013 | Roll mode transient |
| ST-X-014 | Profile/enrollment target resolver |
| ST-X-015 | student_enrollments.status |
| ST-X-016 | student_documents.document_type |
| ST-X-017 | student_documents.id |
| ST-X-018 | Import batch source_file_id → media_files |
| ST-X-019 | student_import_rows.id |
| ST-X-020 | Confirmation transient |
| ST-X-021 | Report format transient |
| ST-X-022 | Guardian change context transient |
| ST-X-023 | Age reference date request |
| ST-FLT-001 | Authorized code/name/contextual roll query |
| ST-FLT-002 | academic_years |
| ST-FLT-003 | school_mediums |
| ST-FLT-004 | classes |
| ST-FLT-005 | class_sections.section_id |
| ST-FLT-006 | class_sections.shift_id |
| ST-FLT-007 | class_sections.group_id |
| ST-FLT-008 | students.gender |
| ST-FLT-009 | students.status |
| ST-FLT-010 | student_enrollments/status history |
| ST-FLT-011 | students.id |
| ST-FLT-012 | student_enrollments.id |
| ST-FLT-013 | Authorized guardian lookup |
| ST-FLT-014 | student_import_batches.id |
| ST-FLT-015 | student_import_rows.validation_state |
| ST-FLT-016 | Approved report registry |
| ST-FLT-017 | Effective date query |
| ST-FLT-018 | Pagination |
| ST-FLT-019 | Allowlisted sort |
| ST-A-001 | Trusted school_id |
| ST-A-002 | M05 actor |
| ST-A-003 | students.id |
| ST-A-004 | students.student_code + sequence |
| ST-A-005 | DOB/reference date derived |
| ST-A-006 | class_sections.id |
| ST-A-007 | class_subjects → student_subjects |
| ST-A-008 | M05 user_profiles/users |
| ST-A-009 | Profile/enrollment/history |
| ST-A-010 | student_import_batches.id |
| ST-A-011 | student_import_rows aggregate |
| ST-A-012 | Student/guardian/batch and applicable dependency revisions |
| ST-A-013 | created_at |
| ST-A-014 | updated_at |
| ST-A-015 | Canonical admission/promotion reference and applicable receipt |
| ST-A-016 | Owning module dependency services |
Conditional academic dimensions resolve class_section, not duplicate fields; filters/age/transient controls not permanent columns.

## Complete output mapping
| Output ID | Principal ST-DB numbers / source |
|---|---|
| ST-OUT-001 | 001/004/007 |
| ST-OUT-002 | 001–005/008–010/013 |
| ST-OUT-003 | 001–007/014/015 |
| ST-OUT-004 | 002/003 |
| ST-OUT-005 | 004/007/009 |
| ST-OUT-006 | 004/005 |
| ST-OUT-007 | 001/006/014 |
| ST-OUT-008 | 011/014 |
| ST-OUT-009 | 010/011/012 |
| ST-OUT-010 | 004/005/007 + M21 |
| ST-OUT-011 | Applicable dataset + M04/M05 |
| ST-SUM-001 | 001 distinct authorized profiles |
| ST-SUM-002 | 001 active |
| ST-SUM-003 | 001 approved non-active |
| ST-SUM-004 | 004/007 effective active |
| ST-SUM-005 | Authorized filtered query |
| ST-SUM-006 | 002/003 distinct current guardians |
| ST-SUM-007 | 005 effective subjects |
| ST-SUM-008 | 006 current authorized documents |
| ST-SUM-009 | 012 total data rows |
| ST-SUM-010 | 012 valid rows |
| ST-SUM-011 | 012 error rows |
| ST-SUM-012 | 012 unresolved review rows |
| ST-TBL-001 | 001/004/007 |
| ST-TBL-002 | 002/003 |
| ST-TBL-003 | 004/007 + M12 |
| ST-TBL-004 | 005 + M12 |
| ST-TBL-005 | 006/014 |
| ST-TBL-006 | 011/012 |
| ST-TBL-007 | 010/012 |
| ST-TBL-008 | 011/012 + committed refs |
| ST-TBL-009 | 004/005/007 |
| ST-TBL-010 | 007 |
| ST-TBL-011 | M21 authorized result + 004 |
| ST-TBL-012 | Selected report dataset |
| ST-AO-001 | 001/008 |
| ST-AO-002 | 001 DOB-derived age |
| ST-AO-003 | 004 + M04/M12 |
| ST-AO-004 | 005 |
| ST-AO-005 | 015/017 + M05 users |
| ST-AO-006 | 001/004/007 |
| ST-AO-007 | 004/009 |
| ST-AO-008 | 010 |
| ST-AO-009 | 002/003 + dependency service |
| ST-AO-010 | 004/005/009 + dependency service |
| ST-AO-011 | 001/004/007/016 |
| ST-AO-012 | 006/014 |
| ST-AO-013 | 011/012 |
| ST-AO-014 | 011/012 |
| ST-AO-015 | Common timestamps |
| ST-AO-016 | Authorized report service |
| ST-RPT-001 | 001/004/007 |
| ST-RPT-002 | 001/004/007 + M12 |
| ST-RPT-003 | 001–005 + authorized media |
| ST-RPT-004 | 004/005/007 |
| ST-RPT-005 | 010/011/012 |
All outputs current M05 authorization and field-specific projection; applicable M04 template/report and external context. Counts distinct, no source unavailable treated as zero. 

## Constraints
| ID | Requirement | Enforcement |
|---|---|---|
| ST-DC-001 | UUID PK | DB |
| ST-DC-002 | Valid school_id | DB |
| ST-DC-003 | Cross-school FK prohibited | Composite FK |
| ST-DC-004 | Unique school/student code | Unique |
| ST-DC-005 | Immutable code | Protected write/DB guard |
| ST-DC-006 | Normalized nonblank birth registration unique | Conditional unique; normalization pending |
| ST-DC-007 | Valid DOB/admission date | DB + service |
| ST-DC-008 | Approved profile status | Check |
| ST-DC-009 | Positive student/guardian revision | Check |
| ST-DC-010 | One code sequence per school | Unique |
| ST-DC-011 | Nonnegative sequence | Check |
| ST-DC-012 | Valid guardian reference | FK |
| ST-DC-013 | Unique current relationship | Partial unique |
| ST-DC-014 | Valid non-overlapping relationship period | Check/exclusion |
| ST-DC-015 | At most one current primary | Partial unique |
| ST-DC-016 | Active profile exactly one valid primary contact | Transaction-level |
| ST-DC-017 | Approved enrollment status | Check |
| ST-DC-018 | Valid effective period | Check |
| ST-DC-019 | No overlapping valid placement per student/year | Exclusion |
| ST-DC-020 | Year matches class-section | Composite FK/equivalent |
| ST-DC-021 | Predecessor same student/no cycle | DB + service |
| ST-DC-022 | Positive integer roll | Check |
| ST-DC-023 | Unique historical roll owner per class-section | Unique |
| ST-DC-024 | Enrollment roll matches reservation owner | Composite FK |
| ST-DC-025 | Non-overlapping effective roll use | Exclusion |
| ST-DC-026 | Valid subject assignment context | FK + service |
| ST-DC-027 | Valid non-overlapping subject period | Check/exclusion |
| ST-DC-028 | Replacement document same student/no cycle | DB + service |
| ST-DC-029 | Valid ordered append-only status history target | DB + service |
| ST-DC-030 | Unique import source row per batch | Unique |
| ST-DC-031 | Valid batch/row state and committed refs | Check + service |
| ST-DC-032 | Unique canonical committed receipt | Unique |
Capacity aggregate requires coordinated lock/service, not simple row check. All references current and tenant-safe; protect referenced history. 

## Index candidates
| ID | Table | Fields |
|---|---|---|
| ST-IDX-001 | students | school_id, student_code |
| ST-IDX-002 | students | school_id, status |
| ST-IDX-003 | students | school_id, normalized name search |
| ST-IDX-004 | students | school_id, normalized registration |
| ST-IDX-005 | students | school_id, admission_date |
| ST-IDX-006 | guardians | school_id, phone |
| ST-IDX-007 | student_guardians | school_id, student_id, unlinked_at |
| ST-IDX-008 | student_guardians | school_id, guardian_id, unlinked_at |
| ST-IDX-009 | student_enrollments | school_id, academic_year_id, status |
| ST-IDX-010 | student_enrollments | school_id, class_section_id, roll_no |
| ST-IDX-011 | student_enrollments | school_id, student_id, effective_from |
| ST-IDX-012 | student_enrollments | school_id, class_section_id, effective_from/to |
| ST-IDX-013 | student_subjects | enrollment_id, effective_from/to |
| ST-IDX-014 | student_subjects | class_subject_id, enrollment_id |
| ST-IDX-015 | student_documents | school_id, student_id, archived_at |
| ST-IDX-016 | student_status_history | student_id, enrollment_id, effective_date, change_revision |
| ST-IDX-017 | student_roll_reservations | school_id, class_section_id, roll_no |
| ST-IDX-018 | student_identity_reviews | school_id, operation_reference, decision |
| ST-IDX-019 | student_import_batches | school_id, status, expires_at |
| ST-IDX-020 | student_import_rows | batch_id, validation_state, source_row_no |
Reuse supporting unique/FK indexes where adequate; no unnecessary duplicate physical index; query plan, Unicode/Bangla name search and trigram compatibility to test.

## Transactions and revision
Authorize/current revisions, validate canonical operation and identity, lock affected sequence/student/guardian/academic context; validate capacity and reserve final roll; save profile/relationships/enrollment/subjects/history and applicable admission confirmation; audit/receipt/outbox same transaction; commit then dispatch, rollback no partial result. All-or-nothing import, safe failed state separately; no committed rows on failure. Deterministic cross-module lock order to finalize (M05 security guard, identity, guardian, sequence, class-section/capacity, roll uniqueness, batch, application, promotion reference); avoid deadlock, current checks under coordination. Student aggregate revision increases for applicable profile/enrollment/relationship/subject/status changes; guardian separate, batch separate, M05 authorization revision separate, M04 configuration version separate. Shared guardian stale guard must include guardian revision. Security-affecting change coordinates current M05 revision atomically, not reliant on eventual event. 
Private file binary outside DB; secure staged attach and cleanup/reconcile. Temporary upload/import/report expiry 24h; permanent identity/history/roll owner/issued document retention according to approved policy, not arbitrary deletion. Safe audit/event IDs and sanitized metadata; no passwords/raw secret/public URL. Shared media staging/scanning/delivery/cleanup Phase 01, no shared schema change.

## Database rules
| ID | Requirement |
|---|---|
| ST-DR-001 | All M06-owned tables tenant scoped |
| ST-DR-002 | UUID PK and tenant-safe FK |
| ST-DR-003 | No duplicate student master |
| ST-DR-004 | Permanent code immutable |
| ST-DR-005 | Atomic school-wise sequence |
| ST-DR-006 | Legacy migration conflict validation |
| ST-DR-007 | Authorized birth registration conflict review |
| ST-DR-008 | No guardian phone uniqueness |
| ST-DR-009 | Parents from actual relationship |
| ST-DR-010 | Active profile exactly one valid primary |
| ST-DR-011 | Preserve guardian relationship versions |
| ST-DR-012 | Emergency phone not shared overwrite |
| ST-DR-013 | Separate profile/enrollment status |
| ST-DR-014 | Non-overlapping enrollment periods |
| ST-DR-015 | Exclusive effective end date |
| ST-DR-016 | No invalid zero-duration normal placement |
| ST-DR-017 | Historical correction authorized |
| ST-DR-018 | Academic combination from class_section |
| ST-DR-019 | Coordinated capacity/reservation validation |
| ST-DR-020 | Historical roll owner not replaced |
| ST-DR-021 | Auto roll highest committed reservation + 1 |
| ST-DR-022 | Academic/exam roll separate |
| ST-DR-023 | Enrollment-specific subject history |
| ST-DR-024 | No silent exam/result overwrite |
| ST-DR-025 | Private binary storage |
| ST-DR-026 | Document replacement/archive refs |
| ST-DR-027 | Append-only versioned status history |
| ST-DR-028 | Unique batch/source row |
| ST-DR-029 | Protected temporary import staging |
| ST-DR-030 | All-or-nothing import |
| ST-DR-031 | Receipt prevents duplicate effect |
| ST-DR-032 | Stale revision blocks save |
| ST-DR-033 | Coordinated M05 current authorization/eligibility |
| ST-DR-034 | Shared audit/outbox same transaction |
| ST-DR-035 | No duplicated age/count/filter master data |
| ST-DR-036 | Shared schema/history/original design retained |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-DT-001 | Object coverage | 20 designs |
| ST-DT-002 | Input coverage | 88 mapped |
| ST-DT-003 | Output coverage | 56 mapped |
| ST-DT-004 | Cross-school FK | Rejected |
| ST-DT-005 | Duplicate student code | Rejected |
| ST-DT-006 | Concurrent code allocation | Unique |
| ST-DT-007 | Direct code edit | Rejected |
| ST-DT-008 | Legacy collision | Blocked/reviewed |
| ST-DT-009 | Duplicate normalized registration | Blocked pending correction |
| ST-DT-010 | Shared phone | Multiple valid identities allowed |
| ST-DT-011 | Duplicate current guardian relationship | Rejected |
| ST-DT-012 | Two current primary guardians | Rejected |
| ST-DT-013 | Active without valid primary | Commit rejected |
| ST-DT-014 | Guardian version change | History preserved |
| ST-DT-015 | Emergency phone update | Shared phone unchanged |
| ST-DT-016 | Invalid year/class combination | Rejected |
| ST-DT-017 | Overlapping placement | Rejected |
| ST-DT-018 | Zero-duration normal placement | Rejected |
| ST-DT-019 | Historical as-of | Correct record |
| ST-DT-020 | Future effective placement | No premature eligibility |
| ST-DT-021 | Duplicate active roll | Rejected |
| ST-DT-022 | Historical roll to another student | Rejected |
| ST-DT-023 | Roll owner mismatch | FK/integrity failure |
| ST-DT-024 | Concurrent final seat | No violation |
| ST-DT-025 | Concurrent auto roll | Unique |
| ST-DT-026 | Invalid subject combination | Rejected |
| ST-DT-027 | Overlapping subject assignment | Rejected |
| ST-DT-028 | Historical subject replacement | Preserved |
| ST-DT-029 | Cross-student replacement document | Rejected |
| ST-DT-030 | History target mismatch | Rejected |
| ST-DT-031 | Direct history rewrite | Blocked |
| ST-DT-032 | Duplicate import row | Rejected |
| ST-DT-033 | Import failure | Full rollback |
| ST-DT-034 | Repeated committed batch | No duplicate |
| ST-DT-035 | Duplicate canonical operation | Original authorized outcome |
| ST-DT-036 | Same reference changed payload | Conflict |
| ST-DT-037 | Stale student/guardian/batch revision | Blocked |
| ST-DT-038 | Concurrent authorization revocation | Coordinated/denied |
| ST-DT-039 | Rollback and outbox | No effective event |
| ST-DT-040 | Historical result/shared schema/design | Preserved |
220 cumulative planned tests (180+40), 274 rule IDs (238+36), zero runtime tests; 10 project-wide design tests separate.

## Dependency decisions
| ID | Topic | Resolution |
|---|---|---|
| ST-DDF-001 | Identity allocation | School-wise sequence |
| ST-DDF-002 | Duplicate review | Protected reviews and normalized uniqueness |
| ST-DDF-003 | Guardian history | Relationship versions/emergency phone |
| ST-DDF-004 | Historical enrollment | Effective periods/predecessor |
| ST-DDF-005 | Historical roll | Durable unique ownership |
| ST-DDF-006 | Subject history | Effective period/controlled void |
| ST-DDF-007 | Document replacement | Self-reference/archive timestamp |
| ST-DDF-008 | Status history | Target-aware append-only |
| ST-DDF-009 | Import persistence | Batch and row tables |
| ST-DDF-010 | Canonical idempotency | Receipts and existing owner records |
| ST-DDF-011 | Authorization/revision | Aggregate revision and M05 coordinated guard |
| ST-DDF-012 | Shared infrastructure/unresolved | Reuse existing; future contracts retained |
76 cumulative finding/decision entries, overlapping not distinct defects. Carry forward exact birth registration normalization/format, gender/relationship lists STEP 00.06; admission reservations M10/M11; capacity M12; exam/subject snapshots M20/M21; printable document snapshots M16/M22/M23; promotion transaction M27; institutional retention; PostgreSQL exclusion/lock order Phase 01; exact permission codes STEP 00.07. No new external schema invented.

## Migration dependency sequence (design only)
1. Core schools/custom users/tenant/shared media; custom user before initial migration.
2. M04/M05 year/medium/security/audit/events foundation.
3. M12 classes/class-sections/subjects/class-subjects.
4. M06 identity students/guardians/sequence/reviews.
5. M06 relationships, roll reservations, enrollment, subjects, status history.
6. M06 documents/import batches/rows/receipts.
7. Resolve M05 student FK dependencies (user_profiles and account_provisioning_requests) and later admission/exam/promotion refs via staged migrations.
8. Verify tenant isolation, constraints, concurrency/history/idempotency/rollback and security before use.
Original effective CSS cascade authoritative, DP-001–015/DP-TC-001–010 retained. Safe validation messages, no raw SQL/stack trace. M06-09 proposal authorized only. No actual table/migration/source/asset or runtime test.
