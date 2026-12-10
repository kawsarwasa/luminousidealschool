# M07-04 — Input Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

R required, O optional, C conditional; repeating row requiredness applies only within entered rows. All types/limits beyond explicit master baseline are proposed; M06 reused values retain accepted requirements. Server validates, client feedback not sole enforcement.

## Baseline logical fields
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| TC-IN-001 | Bangla name | text | R | staff.name_bn | P02 | Nonblank max200 |
| TC-IN-002 | English name | text | R | staff.name_en | P02 | Nonblank max200 |
| TC-IN-003 | DOB | date | O/C | staff.dob | P02 | Valid date not future |
| TC-IN-004 | Gender | select | O/C | staff.gender | P02 | Approved value list pending |
| TC-IN-005 | Photo | image | O/C | staff.photo_id | P02,P03 | Private validated JPEG/PNG/WebP max5MB proposed |
| TC-IN-006 | Phone | text | R | staff.phone | P02 | Valid contact max32 preserve leading zero |
| TC-IN-007 | Email | email | O | staff.email | P02 | Valid max254; not login identity |
| TC-IN-008 | Address | textarea | O | staff.address | P02 | Proposed max2000 chars |
| TC-IN-009 | Designation | FK | R | staff.designation_id / M09 appointment | P02,P10 | Teacher-compatible active designation; approved appointment authority |
| TC-IN-010 | Employment type | FK | R | staff.employment_type_id | P02,P10 | Enabled M09 reference |
| TC-IN-011 | Joining date | date | R | staff.joining_date | P02 | Valid initial service date; historical correction via HR |
| TC-IN-012 | NID | text | C | staff.nid | P02 | Restricted max32; B-02: trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits for supplied NID; blank NULL |
| TC-IN-013 | MPO index | text | C | teachers.mpo_index | P02 | Max40; applicability institution policy |
| TC-IN-014 | NTRCA registration | text | C | teachers.ntrca_registration | P02 | Max40; applicability institution policy |
| TC-IN-015 | Qualification degree | text | C row | staff_qualifications.degree | P02,P04 | Nonblank max160 if row exists |
| TC-IN-016 | Qualification institution | text | C row | staff_qualifications.institution | P02,P04 | Nonblank max200 if row exists |
| TC-IN-017 | Qualification subject | text | C row | staff_qualifications.subject | P02,P04 | Max160 nullable |
| TC-IN-018 | Passing year | integer | C row | staff_qualifications.passing_year | P02,P04 | Valid year; exact historical limits pending |
| TC-IN-019 | Qualification result | text | C row | staff_qualifications.result | P02,P04 | Max80; no invented grading scale |
| TC-IN-020 | Experience employer | text | O group | staff_experiences.institution | P02,P04 | Required max200 within row |
| TC-IN-021 | Experience designation | text | O group | staff_experiences.designation | P02,P04 | Required max120 within row |
| TC-IN-022 | Experience start | date | O group | staff_experiences.start_date | P02,P04 | Required within row |
| TC-IN-023 | Experience end | date | O group | staff_experiences.end_date | P02,P04 | Nullable; >= start if set |
| TC-IN-024 | Subject expertise | multi FK | R | teacher_expertise.subject_id | P02,P05 | Distinct valid subjects; no implicit permission |
| TC-IN-025 | Assigned class-section | FK | C | teacher_assignments.class_section_id | P06 | M12 enabled valid year/context |
| TC-IN-026 | Assigned subject | FK | C | teacher_assignments.class_subject_id | P06 | Combination matches selected class-section |
| TC-IN-027 | Assignment academic year | FK | C | class_sections.academic_year_id | P06 | Derived/validated; no duplicate year column |
| TC-IN-028 | Class teacher assignment | FK | C | class_teacher_assignments.class_section_id | P06 | One effective teacher unless approved exception |
| TC-IN-029 | Availability day | select | C | teacher_availability.weekday | P07 | M04 zero-based Monday=0 through Sunday=6; reject values outside 0..6 |
| TC-IN-030 | Availability start | time | C | teacher_availability.start_time | P07 | Valid local time |
| TC-IN-031 | Availability end | time | C | teacher_availability.end_time | P07 | End strictly after start |
| TC-IN-032 | Availability type | select | C | teacher_availability.availability_type | P07 | B-05: available/unavailable only; no row means UNKNOWN |
| TC-IN-033 | Maximum daily periods | integer | O | teachers.max_daily_periods | P07 | Positive SMALLINT; null not automatically unlimited |
| TC-IN-034 | Maximum weekly periods | integer | O | teachers.max_weekly_periods | P07 | Positive SMALLINT; daily <= weekly; missing limit without approved default yields UNKNOWN (B-05) |
| TC-IN-035 | Documents | file | O | staff_documents.file_id | P02,P09 | Private validated PDF/JPEG/PNG max10MB/file proposed |
| TC-IN-036 | Staff status | select | R | staff.status (HR controlled) | P02,P10 | Initial/derived state per HR workflow, no direct bypass |

## Additional controls
| ID | Field | Type | Applicability | Storage / handling | Pages | Validation |
| --- | --- | --- | --- | --- | --- | --- |
| TC-X-001 | Existing staff reference | UUID | C | staff.id | P02 | Verified same-school identity; no type conversion until approved |
| TC-X-002 | Duplicate review decision | select | C | Shared protected staff_identity_reviews (B-02 candidate) | P02 | Evidence-bound, reuse/correct/cancel; no auto merge |
| TC-X-003 | Review/change reason | text | C | audit or appropriate record | P02,P06,P07,P09,P10 | Required for protected changes; proposed max1000 |
| TC-X-004 | Effective from | date | C | teacher_assignments/class_teacher_assignments.effective_from | P06 | Within applicable academic year |
| TC-X-005 | Effective to | date | C | teacher_assignments/class_teacher_assignments.effective_to | P06 | Exclusive end proposed; > start |
| TC-X-006 | Qualification reference | UUID | C | staff_qualifications.id | P04 | Same teacher's staff record |
| TC-X-007 | Experience reference | UUID | C | staff_experiences.id | P04 | Same staff record |
| TC-X-008 | Availability year | FK | C | teacher_availability.academic_year_id | P07 | Valid M04 year |
| TC-X-009 | Document type | select | C | staff_documents.document_type | P09 | Approved registry max40 |
| TC-X-010 | Document reference | UUID | C | staff_documents.id | P09 | Same staff, current authorization |
| TC-X-011 | Target routine slot | reference | C | M14 published slot reference | P07,P08 | Current version and valid interval |
| TC-X-012 | Report format | select | C | transient | P11 | PDF/XLSX/print as applicable |
| TC-X-013 | Confirm action | bool | C | transient | P02,P06,P07,P09,P11 | Not authority; revalidate |

## Filter controls
| ID | Control | Pages | Validation/source |
| --- | --- | --- | --- |
| TC-FLT-001 | Search | P01,P11 | Code/name authorized; max200 |
| TC-FLT-002 | Designation | P01,P11 | M09 designation |
| TC-FLT-003 | Employment type | P01,P11 | M09 type |
| TC-FLT-004 | Staff status | P01,P11 | Effective M09 state |
| TC-FLT-005 | Academic year | P01,P06,P07,P08,P11 | M04 explicit year, default active only if none |
| TC-FLT-006 | Medium | P01,P06,P11 | M04/M12 applicable context |
| TC-FLT-007 | Class-section | P01,P06,P11 | M12 year-specific |
| TC-FLT-008 | Expertise subject | P01,P05,P11 | M12 subjects, independent from actual assignment |
| TC-FLT-009 | Assigned subject | P01,P06,P11 | M12 class-subject, paired grant |
| TC-FLT-010 | Reference date | P03,P06,P07,P10,P11 | Institution-local date, explicit historical date |
| TC-FLT-011 | Teacher reference | P03,P04,P05,P06,P07,P08,P09,P10,P11 | Authorized teacher ID |
| TC-FLT-012 | Report type | P11 | Approved report registry |
| TC-FLT-013 | Pagination/sort | P01,P04,P06,P09,P10,P11 | Default25; allowlisted sort plus stable ID |

## Automatic protected fields
| ID | Control | Pages | Source |
| --- | --- | --- | --- |
| TC-A-001 | Institution/actor | All | M05 trusted context; not editable |
| TC-A-002 | Teacher/staff ID and code | P02,P03 | staff/teachers; code after commit |
| TC-A-003 | Service duration | P03,P10 | M09 history and reference date |
| TC-A-004 | Assignment scope | P06,P08 | M12 and teacher_assignments |
| TC-A-005 | Current account link | P03 | M05 user_profiles.staff_id |
| TC-A-006 | Workload | P07,P08 | Published routine, leave separate |
| TC-A-007 | Substitute eligibility result | P07,P08 | M07/M09/M14/M15 current data |
| TC-A-008 | Revision and dependencies | P02,P04,P05,P06,P07,P09,P10 | Server revisions, current auth; storage pending |
| TC-A-009 | Audit timestamps | All | Server timestamps; restricted metadata |

## Validation test register
| Test ID | Field | Expected |
| --- | --- | --- |
| TC-IT-001 | TC-IN-001 | Nonblank max200; invalid/unauthorized submission fails without partial mutation |
| TC-IT-002 | TC-IN-002 | Nonblank max200; invalid/unauthorized submission fails without partial mutation |
| TC-IT-003 | TC-IN-003 | Valid date not future; invalid/unauthorized submission fails without partial mutation |
| TC-IT-004 | TC-IN-004 | Approved value list pending; invalid/unauthorized submission fails without partial mutation |
| TC-IT-005 | TC-IN-005 | Private validated JPEG/PNG/WebP max5MB proposed; invalid/unauthorized submission fails without partial mutation |
| TC-IT-006 | TC-IN-006 | Valid contact max32 preserve leading zero; invalid/unauthorized submission fails without partial mutation |
| TC-IT-007 | TC-IN-007 | Valid max254; not login identity; invalid/unauthorized submission fails without partial mutation |
| TC-IT-008 | TC-IN-008 | Proposed max2000 chars; invalid/unauthorized submission fails without partial mutation |
| TC-IT-009 | TC-IN-009 | Teacher-compatible active designation; approved appointment authority; invalid/unauthorized submission fails without partial mutation |
| TC-IT-010 | TC-IN-010 | Enabled M09 reference; invalid/unauthorized submission fails without partial mutation |
| TC-IT-011 | TC-IN-011 | Valid initial service date; historical correction via HR; invalid/unauthorized submission fails without partial mutation |
| TC-IT-012 | TC-IN-012 | Restricted max32; B-02: trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits for supplied NID; blank NULL; invalid/unauthorized submission fails without partial mutation |
| TC-IT-013 | TC-IN-013 | Max40; applicability institution policy; invalid/unauthorized submission fails without partial mutation |
| TC-IT-014 | TC-IN-014 | Max40; applicability institution policy; invalid/unauthorized submission fails without partial mutation |
| TC-IT-015 | TC-IN-015 | Nonblank max160 if row exists; invalid/unauthorized submission fails without partial mutation |
| TC-IT-016 | TC-IN-016 | Nonblank max200 if row exists; invalid/unauthorized submission fails without partial mutation |
| TC-IT-017 | TC-IN-017 | Max160 nullable; invalid/unauthorized submission fails without partial mutation |
| TC-IT-018 | TC-IN-018 | Valid year; exact historical limits pending; invalid/unauthorized submission fails without partial mutation |
| TC-IT-019 | TC-IN-019 | Max80; no invented grading scale; invalid/unauthorized submission fails without partial mutation |
| TC-IT-020 | TC-IN-020 | Required max200 within row; invalid/unauthorized submission fails without partial mutation |
| TC-IT-021 | TC-IN-021 | Required max120 within row; invalid/unauthorized submission fails without partial mutation |
| TC-IT-022 | TC-IN-022 | Required within row; invalid/unauthorized submission fails without partial mutation |
| TC-IT-023 | TC-IN-023 | Nullable; >= start if set; invalid/unauthorized submission fails without partial mutation |
| TC-IT-024 | TC-IN-024 | Distinct valid subjects; no implicit permission; invalid/unauthorized submission fails without partial mutation |
| TC-IT-025 | TC-IN-025 | M12 enabled valid year/context; invalid/unauthorized submission fails without partial mutation |
| TC-IT-026 | TC-IN-026 | Combination matches selected class-section; invalid/unauthorized submission fails without partial mutation |
| TC-IT-027 | TC-IN-027 | Derived/validated; no duplicate year column; invalid/unauthorized submission fails without partial mutation |
| TC-IT-028 | TC-IN-028 | One effective teacher unless approved exception; invalid/unauthorized submission fails without partial mutation |
| TC-IT-029 | TC-IN-029 | M04 zero-based Monday=0 through Sunday=6; reject values outside 0..6; invalid/unauthorized submission fails without partial mutation |
| TC-IT-030 | TC-IN-030 | Valid local time; invalid/unauthorized submission fails without partial mutation |
| TC-IT-031 | TC-IN-031 | End strictly after start; invalid/unauthorized submission fails without partial mutation |
| TC-IT-032 | TC-IN-032 | B-05: available/unavailable only; no row means UNKNOWN; invalid/unauthorized submission fails without partial mutation |
| TC-IT-033 | TC-IN-033 | Positive SMALLINT; null not automatically unlimited; invalid/unauthorized submission fails without partial mutation |
| TC-IT-034 | TC-IN-034 | Positive SMALLINT; daily <= weekly; missing limit without approved default yields UNKNOWN (B-05); invalid/unauthorized submission fails without partial mutation |
| TC-IT-035 | TC-IN-035 | Private validated PDF/JPEG/PNG max10MB/file proposed; invalid/unauthorized submission fails without partial mutation |
| TC-IT-036 | TC-IN-036 | Initial/derived state per HR workflow, no direct bypass; invalid/unauthorized submission fails without partial mutation |
| TC-IT-037 | TC-X-001 | Verified same-school identity; no type conversion until approved; invalid/unauthorized submission fails without partial mutation |
| TC-IT-038 | TC-X-002 | Evidence-bound, reuse/correct/cancel; no auto merge; invalid/unauthorized submission fails without partial mutation |
| TC-IT-039 | TC-X-003 | Required for protected changes; proposed max1000; invalid/unauthorized submission fails without partial mutation |
| TC-IT-040 | TC-X-004 | Within applicable academic year; invalid/unauthorized submission fails without partial mutation |
| TC-IT-041 | TC-X-005 | Exclusive end proposed; > start; invalid/unauthorized submission fails without partial mutation |
| TC-IT-042 | TC-X-006 | Same teacher's staff record; invalid/unauthorized submission fails without partial mutation |
| TC-IT-043 | TC-X-007 | Same staff record; invalid/unauthorized submission fails without partial mutation |
| TC-IT-044 | TC-X-008 | Valid M04 year; invalid/unauthorized submission fails without partial mutation |
| TC-IT-045 | TC-X-009 | Approved registry max40; invalid/unauthorized submission fails without partial mutation |
| TC-IT-046 | TC-X-010 | Same staff, current authorization; invalid/unauthorized submission fails without partial mutation |
| TC-IT-047 | TC-X-011 | Current version and valid interval; invalid/unauthorized submission fails without partial mutation |
| TC-IT-048 | TC-X-012 | PDF/XLSX/print as applicable; invalid/unauthorized submission fails without partial mutation |
| TC-IT-049 | TC-X-013 | Not authority; revalidate; invalid/unauthorized submission fails without partial mutation |

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 supplemental control register
| ID | Field | Type | Applicability | Storage | Pages | Validation | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-NX-001 | Availability effective from/to | date pair | C | teacher_availability effective_from/to | P07 | Within year, exclusive end>start; required for changes | B-05 |
| TC-NX-002 | Workload policy effective from/to | date pair | C | teacher_workload_policies | P07 | Within year; nonoverlap; explicit date | B-05 |
| TC-NX-003 | Staff operation reference | UUID | A | staff_operation_receipts | P02 | Server-bound operation; same payload replay only | B-03 |
| TC-NX-004 | Identity review evidence | file reference | C | staff_identity_reviews.evidence_file_id | P02 | Private validated reference, scoped | B-02 |

## R2 full field-to-section-to-storage register
| Input/control ID | Field | Section placement | Storage/handling | Validation/source |
| --- | --- | --- | --- | --- |
| TC-IN-001 | Bangla name | TC-P02-S02 | staff.name_bn | Nonblank max200 |
| TC-IN-002 | English name | TC-P02-S02 | staff.name_en | Nonblank max200 |
| TC-IN-003 | DOB | TC-P02-S02 | staff.dob | Valid date not future |
| TC-IN-004 | Gender | TC-P02-S02 | staff.gender | Approved value list pending |
| TC-IN-005 | Photo | TC-P02-S06, TC-P03-S01 | staff.photo_id | Private validated JPEG/PNG/WebP max5MB proposed |
| TC-IN-006 | Phone | TC-P02-S02 | staff.phone | Valid contact max32 preserve leading zero |
| TC-IN-007 | Email | TC-P02-S02 | staff.email | Valid max254; not login identity |
| TC-IN-008 | Address | TC-P02-S02 | staff.address | Proposed max2000 chars |
| TC-IN-009 | Designation | TC-P02-S03, TC-P10-S02 | staff.designation_id / M09 appointment | Teacher-compatible active designation; approved appointment authority |
| TC-IN-010 | Employment type | TC-P02-S03, TC-P10-S02 | staff.employment_type_id | Enabled M09 reference |
| TC-IN-011 | Joining date | TC-P02-S03 | staff.joining_date | Valid initial service date; historical correction via HR |
| TC-IN-012 | NID | TC-P02-S03 | staff.nid | Restricted max32; B-02: trim outer whitespace, normalize Bangla digits to ASCII, reject embedded separators/non-digits for supplied NID; blank NULL |
| TC-IN-013 | MPO index | TC-P02-S03 | teachers.mpo_index | Max40; applicability institution policy |
| TC-IN-014 | NTRCA registration | TC-P02-S03 | teachers.ntrca_registration | Max40; applicability institution policy |
| TC-IN-015 | Qualification degree | TC-P02-S04, TC-P04-S02 | staff_qualifications.degree | Nonblank max160 if row exists |
| TC-IN-016 | Qualification institution | TC-P02-S04, TC-P04-S02 | staff_qualifications.institution | Nonblank max200 if row exists |
| TC-IN-017 | Qualification subject | TC-P02-S04, TC-P04-S02 | staff_qualifications.subject | Max160 nullable |
| TC-IN-018 | Passing year | TC-P02-S04, TC-P04-S02 | staff_qualifications.passing_year | Valid year; exact historical limits pending |
| TC-IN-019 | Qualification result | TC-P02-S04, TC-P04-S02 | staff_qualifications.result | Max80; no invented grading scale |
| TC-IN-020 | Experience employer | TC-P02-S04, TC-P04-S03 | staff_experiences.institution | Required max200 within row |
| TC-IN-021 | Experience designation | TC-P02-S04, TC-P04-S03 | staff_experiences.designation | Required max120 within row |
| TC-IN-022 | Experience start | TC-P02-S04, TC-P04-S03 | staff_experiences.start_date | Required within row |
| TC-IN-023 | Experience end | TC-P02-S04, TC-P04-S03 | staff_experiences.end_date | Nullable; >= start if set |
| TC-IN-024 | Subject expertise | TC-P02-S05, TC-P05-S02 | teacher_expertise.subject_id | Distinct valid subjects; no implicit permission |
| TC-IN-025 | Assigned class-section | TC-P06-S02 | teacher_assignments.class_section_id | M12 enabled valid year/context |
| TC-IN-026 | Assigned subject | TC-P06-S02 | teacher_assignments.class_subject_id | Combination matches selected class-section |
| TC-IN-027 | Assignment academic year | TC-P06-S02 | class_sections.academic_year_id | Derived/validated; no duplicate year column |
| TC-IN-028 | Class teacher assignment | TC-P06-S03 | class_teacher_assignments.class_section_id | One effective teacher unless approved exception |
| TC-IN-029 | Availability day | TC-P07-S02 | teacher_availability.weekday | M04 zero-based Monday=0 through Sunday=6; reject values outside 0..6 |
| TC-IN-030 | Availability start | TC-P07-S02 | teacher_availability.start_time | Valid local time |
| TC-IN-031 | Availability end | TC-P07-S02 | teacher_availability.end_time | End strictly after start |
| TC-IN-032 | Availability type | TC-P07-S02 | teacher_availability.availability_type | B-05: available/unavailable only; no row means UNKNOWN |
| TC-IN-033 | Maximum daily periods | TC-P07-S03 | teachers.max_daily_periods | Positive SMALLINT; null not automatically unlimited |
| TC-IN-034 | Maximum weekly periods | TC-P07-S03 | teachers.max_weekly_periods | Positive SMALLINT; daily <= weekly; missing limit without approved default yields UNKNOWN (B-05) |
| TC-IN-035 | Documents | TC-P02-S06, TC-P09-S02 | staff_documents.file_id | Private validated PDF/JPEG/PNG max10MB/file proposed |
| TC-IN-036 | Staff status | TC-P02-S03, TC-P10-S02 | staff.status (HR controlled) | Initial/derived state per HR workflow, no direct bypass |
| TC-X-001 | Existing staff reference | TC-P02-S01 | staff.id | Verified same-school identity; no type conversion until approved |
| TC-X-002 | Duplicate review decision | TC-P02-S07 | Shared protected staff_identity_reviews (B-02 candidate) | Evidence-bound, reuse/correct/cancel; no auto merge |
| TC-X-003 | Review/change reason | TC-P02-S07, TC-P06-S05, TC-P07-S06, TC-P09-S04, TC-P10-S05 | audit or appropriate record | Required for protected changes; proposed max1000 |
| TC-X-004 | Effective from | TC-P06-S02 | teacher_assignments/class_teacher_assignments.effective_from | Within applicable academic year |
| TC-X-005 | Effective to | TC-P06-S02 | teacher_assignments/class_teacher_assignments.effective_to | Exclusive end proposed; > start |
| TC-X-006 | Qualification reference | TC-P04-S02 | staff_qualifications.id | Same teacher's staff record |
| TC-X-007 | Experience reference | TC-P04-S03 | staff_experiences.id | Same staff record |
| TC-X-008 | Availability year | TC-P07-S02 | teacher_availability.academic_year_id | Valid M04 year |
| TC-X-009 | Document type | TC-P09-S02 | staff_documents.document_type | Approved registry max40 |
| TC-X-010 | Document reference | TC-P09-S02 | staff_documents.id | Same staff, current authorization |
| TC-X-011 | Target routine slot | TC-P07-S04, TC-P08-S01 | M14 published slot reference | Current version and valid interval |
| TC-X-012 | Report format | TC-P11-S04 | transient | PDF/XLSX/print as applicable |
| TC-X-013 | Confirm action | TC-P02-S07, TC-P06-S05, TC-P07-S06, TC-P09-S04, TC-P11-S03 | transient | Not authority; revalidate |
| TC-NX-001 | Availability effective from/to | TC-P07-S02 | teacher_availability effective_from/to | Within year, exclusive end>start; required for changes |
| TC-NX-002 | Workload policy effective from/to | TC-P07-S03 | teacher_workload_policies | Within year; nonoverlap; explicit date |
| TC-NX-003 | Staff operation reference | TC-P02-S07 | staff_operation_receipts | Server-bound operation; same payload replay only |
| TC-NX-004 | Identity review evidence | TC-P02-S06 | staff_identity_reviews.evidence_file_id | Private validated reference, scoped |
| TC-FLT-001 | Search | TC-P01-S03, TC-P11-S02 | Transient authorized query | Code/name authorized; max200 |
| TC-FLT-002 | Designation | TC-P01-S03, TC-P11-S02 | Transient authorized query | M09 designation |
| TC-FLT-003 | Employment type | TC-P01-S03, TC-P11-S02 | Transient authorized query | M09 type |
| TC-FLT-004 | Staff status | TC-P01-S03, TC-P11-S02 | Transient authorized query | Effective M09 state |
| TC-FLT-005 | Academic year | TC-P01-S03, TC-P06-S01, TC-P07-S01, TC-P08-S01, TC-P11-S02 | Transient authorized query | M04 explicit year, default active only if none |
| TC-FLT-006 | Medium | TC-P01-S03, TC-P06-S01, TC-P11-S02 | Transient authorized query | M04/M12 applicable context |
| TC-FLT-007 | Class-section | TC-P01-S03, TC-P06-S01, TC-P11-S02 | Transient authorized query | M12 year-specific |
| TC-FLT-008 | Expertise subject | TC-P01-S03, TC-P05-S01, TC-P11-S02 | Transient authorized query | M12 subjects, independent from actual assignment |
| TC-FLT-009 | Assigned subject | TC-P01-S03, TC-P06-S01, TC-P11-S02 | Transient authorized query | M12 class-subject, paired grant |
| TC-FLT-010 | Reference date | TC-P03-S01, TC-P06-S01, TC-P07-S01, TC-P10-S01, TC-P11-S02 | Transient authorized query | Institution-local date, explicit historical date |
| TC-FLT-011 | Teacher reference | TC-P03-S01, TC-P04-S01, TC-P05-S01, TC-P06-S01, TC-P07-S01, TC-P08-S01, TC-P09-S01, TC-P10-S01, TC-P11-S02 | Transient authorized query | Authorized teacher ID |
| TC-FLT-012 | Report type | TC-P11-S01 | Transient authorized query | Approved report registry |
| TC-FLT-013 | Pagination/sort | TC-P01-S06, TC-P04-S04, TC-P06-S05, TC-P09-S04, TC-P10-S05, TC-P11-S05 | Transient authorized query | Default25; allowlisted sort plus stable ID |
| TC-A-001 | Institution/actor | Shared protected page context (not a visible editable input) | Server-derived / protected | M05 trusted context; not editable |
| TC-A-002 | Teacher/staff ID and code | TC-P02-S01, TC-P03-S01 | Server-derived / protected | staff/teachers; code after commit |
| TC-A-003 | Service duration | TC-P03-S04, TC-P10-S03 | Server-derived / protected | M09 history and reference date |
| TC-A-004 | Assignment scope | TC-P06-S01, TC-P08-S01 | Server-derived / protected | M12 and teacher_assignments |
| TC-A-005 | Current account link | TC-P03-S05 | Server-derived / protected | M05 user_profiles.staff_id |
| TC-A-006 | Workload | TC-P07-S04, TC-P08-S02 | Server-derived / protected | Published routine, leave separate |
| TC-A-007 | Substitute eligibility result | TC-P07-S04, TC-P08-S02 | Server-derived / protected | M07/M09/M14/M15 current data |
| TC-A-008 | Revision and dependencies | TC-P02-S01, TC-P04-S01, TC-P05-S01, TC-P06-S01, TC-P07-S01, TC-P09-S01, TC-P10-S01 | Server-derived / protected | Server revisions, current auth; storage pending |
| TC-A-009 | Audit timestamps | Shared protected page context (not a visible editable input) | Server-derived / protected | Server timestamps; restricted metadata |

## R2 dialog placement
| Dialog | Name | Page | Input IDs | Content | Guard |
| --- | --- | --- | --- | --- | --- |
| TC-MD-001 | Duplicate Staff Review | P02 | TC-IN-001, TC-IN-002, TC-IN-012, TC-X-001, TC-X-002, TC-X-003, TC-NX-004 | Candidate match, protected evidence, decision and reason; no auto merge | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-002 | Photo Upload/Replace | P02,P03 | TC-IN-005 | File, validated preview, replace reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-003 | Qualification Editor | P02,P04 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-X-006 | Degree, institution, subject, year, result, row reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-004 | Experience Editor | P02,P04 | TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-007 | Employer, designation, dates, row reference | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-005 | Expertise Edit | P05 | TC-IN-024, TC-X-003 | Subject selection, dependency impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-006 | Teaching Assignment | P06 | TC-IN-025, TC-IN-026, TC-IN-027, TC-X-003, TC-X-004, TC-X-005 | Year, class-section, class-subject, start/end, reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-007 | Class Teacher Assignment | P06 | TC-IN-028, TC-X-003, TC-X-004, TC-X-005 | Class-section, effective period, replacement impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-008 | Availability Editor | P07 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-X-003, TC-X-008, TC-NX-001 | Day/time/type, year, conflict results | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-009 | Workload Limits | P07 | TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-NX-002 | Optional daily/weekly limits, effective context, impact | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-010 | Substitute Screening | P07,P08 | TC-X-011 | Target slot, subject, eligible candidate criteria, M14 handoff only | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-011 | Document Editor | P02,P09 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010 | Type, validated file, replacement/archive reason | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |
| TC-MD-012 | Report Export | P03,P11 | TC-X-012, TC-X-013, TC-FLT-012 | Report context, format, current authorization | Current actor, target, scope, expected revision and applicable dependency snapshot; return focus to origin; failure retains safe input; successful write reloads authoritative context |

Protected controls A/NX-A remain server-owned, never client-editable. Validate presence, type, size, FK ownership, current revision and cross-field rules under lock. A missing optional input is NULL/not applicable, not invented. M05 role/permission is never granted by form field.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
