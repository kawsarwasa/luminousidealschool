> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M20-04 — Examination Management: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EX-IN-001 | EX-P-01 | exam type name | text 100 | C | exam_types.name | trim, unique school, referenced type cannot delete | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-002 | EX-P-01 | exam name | text 160 | R | exams.name | unique year/name | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-003 | EX-P-01 | academic year | UUID FK | R | exams.academic_year_id | M04 authorized year | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-004 | EX-P-01 | exam type | UUID FK | R | exams.exam_type_id | existing type | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-005 | EX-P-01 | start date | date | R | exams.start_date | within year policy | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-006 | EX-P-01 | end date | date | R | exams.end_date | not before start | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-007 | EX-P-01 | classes | multi UUID | R | exam_classes.class_id | valid M12 class per year | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-008 | EX-P-01 | medium | UUID FK | R | exam_classes.medium_id | enabled M04 medium | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-009 | EX-P-01 | group | UUID FK | C | exam_classes.group_id | M12 applicability | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-010 | EX-P-01 | subjects | multi UUID | R | exam_subjects.subject_id | eligible class combination | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-011 | EX-P-01 | full marks | Decimal(8,2) | R | exam_subjects.full_marks | positive, component sum exact | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-012 | EX-P-01 | component type | text 40 | R | exam_components.component_type | configured unique type | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-013 | EX-P-01 | component maxima | Decimal(8,2) repeating | R | exam_components.full_marks | 0 or positive per explicit rule, sum full marks | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-014 | EX-P-01 | component pass | Decimal(8,2) | C | exam_components.pass_marks | 0 to maximum, null only if rule permits | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-015 | EX-P-01 | required component | boolean | R | exam_components.is_required | configured no implicit omission | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-016 | EX-P-01 | pass profile | UUID FK | R | exam_subjects.rule_profile_version_id | approved version | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-017 | EX-P-01 | grading version | UUID FK | R | exam_subjects.grading_scale_version_id | approved M04 version | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-018 | EX-P-01 | syllabus version | UUID FK | C | exam_syllabuses.syllabus_id (M13) | same year/class/subject/medium, explicit combination | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-019 | EX-P-01 | duration | integer minutes | R | exam_subjects.duration_minutes | positive | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-020 | EX-P-01 | instructions | text | O | exam_subjects.instructions | plain safe text | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-021 | EX-P-01 | Context filters: academic year / exam type / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-001, EX-F-002, EX-F-003, EX-F-004, EX-F-005, EX-F-006 |
| EX-IN-022 | EX-P-02 | exam subject | UUID FK | R | exam_schedules.exam_subject_id | authorized exact scope | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-023 | EX-P-02 | exam date | date | R | exam_schedules.exam_date | within exam date range and approved calendar | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-024 | EX-P-02 | start time | time | R | exam_schedules.start_time | local school time | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-025 | EX-P-02 | end time | time | R/A | exam_schedules.end_time | start + configured duration; end after start | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-026 | EX-P-02 | session label | text 40 | O | exam_schedules.session_label | label not session identity | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-027 | EX-P-02 | shift context | UUID FK | C | M12 class_sections.shift_id (derived) | not duplicate storage | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-028 | EX-P-02 | schedule constraints | typed selection | C | proposed immutable job input; schema gap G02 | explicit calendar/rooms/locks, no invented job fields | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-029 | EX-P-02 | revision reason | text | C | M05 approval/audit; G01 | required on correction | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-030 | EX-P-02 | Context filters: year / exam / class / date / shift | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-007, EX-F-008, EX-F-009, EX-F-010, EX-F-011 |
| EX-IN-031 | EX-P-03 | exam class | UUID FK | R | exam_candidates.exam_class_id | matches exam academic context | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-032 | EX-P-03 | enrollments | multi UUID | R | exam_candidates.enrollment_id | historical M06 enrollment within scope | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-033 | EX-P-03 | exam roll | text 40 | A/C | exam_candidates.exam_roll | unique exam_class; preserve leading zero | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-034 | EX-P-03 | eligibility | enum | R | exam_candidates.eligibility_status | approved rule; reason on exception | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-035 | EX-P-03 | candidate subjects | multi UUID | R | candidate_subjects.exam_subject_id | exact same class and actual enrollment subjects | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-036 | EX-P-03 | Context filters: year / exam / class / section / eligibility | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-012, EX-F-013, EX-F-014, EX-F-015, EX-F-016 |
| EX-IN-037 | EX-P-04 | exam subject | UUID FK | R | exam_paper_assignments.exam_subject_id | matches approved paper context | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-038 | EX-P-04 | paper version | UUID FK | C | exam_paper_assignments.paper_id | M18 approved, no key access implied | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-039 | EX-P-04 | schedule | UUID FK | R | exam_duties.exam_schedule_id | valid revision | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-040 | EX-P-04 | classroom | UUID FK | C | exam_duties.classroom_id; M12/M24 | capacity and no overlap; no phantom room allocation | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-041 | EX-P-04 | teacher | UUID FK | C | exam_duties.teacher_id | active eligible teacher | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-042 | EX-P-04 | duty type | text 30 | R | exam_duties.duty_type | approved allowlist, no time overlap | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-043 | EX-P-04 | Context filters: year / exam / subject / room / duty date | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-017, EX-F-018, EX-F-019, EX-F-020 |
| EX-IN-044 | EX-P-05 | candidate subject | UUID FK | R | marks.candidate_subject_id | authorized teacher + same exam context | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-045 | EX-P-05 | component | UUID FK | R | marks.exam_component_id | same exam subject | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-046 | EX-P-05 | obtained mark | Decimal(8,2) | C | marks.obtained_marks | 0..full, null for missing/absent/withheld as policy | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-047 | EX-P-05 | assessment status | enum | R | marks.status; candidate_subjects.assessment_status derived by service | typed state, zero distinct | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-048 | EX-P-05 | remarks | text | O | marks.remarks | restricted safe text | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-049 | EX-P-05 | spreadsheet | private file FK | C | marks_import_batches.file_id | approved xlsx template; size/type limits; no formulas executed | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-050 | EX-P-05 | import batch | UUID FK | A/C | marks_import_batches.id | preview exact rows, retry idempotent | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-051 | EX-P-05 | Context filters: year / exam / class / section / subject / component | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-021, EX-F-022, EX-F-023, EX-F-024, EX-F-025 |
| EX-IN-052 | EX-P-06 | marks revision fingerprint | hex 64 | A | marks_approvals.marks_snapshot_hash | canonical approved snapshot, G03 | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-053 | EX-P-06 | review decision | enum | R | marks_approvals.decision | M05 scoped reviewer; no self approval unless authorized | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-054 | EX-P-06 | review comments | text | C | marks_approvals.comments | reason on reject | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-055 | EX-P-06 | correction reason | text | C | marks_change_history.reason | required for approved correction | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-056 | EX-P-06 | expected revision | opaque token | A | proposed revision metadata; G03 | server compares before apply | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-057 | EX-P-06 | Context filters: year / exam / subject / class / approval status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-026, EX-F-027, EX-F-028, EX-F-029, EX-F-030, EX-F-031 |
| EX-IN-058 | EX-P-07 | report scope | context | R | authorized source query | year/exam/class/subject/status; no raw unrestricted ID | EX-F-032, EX-F-033, EX-F-034 |
| EX-IN-059 | EX-P-07 | format | enum | C | render request only | PDF/XLSX approved; private export | EX-F-032, EX-F-033, EX-F-034 |
| EX-IN-060 | EX-P-07 | as-of revision | opaque token | A | source snapshot | display approved or draft state explicitly | EX-F-032, EX-F-033, EX-F-034 |
| EX-IN-061 | EX-P-07 | Context filters: year / exam / class / subject / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | EX-F-032, EX-F-033, EX-F-034 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| EX-DLG-001 | EX-P-01 | EX-F-001 | Manage exam types | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-002 | EX-P-01 | EX-F-002 | Create exam draft | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-003 | EX-P-01 | EX-F-003 | Map classes and subjects | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-004 | EX-P-01 | EX-F-004 | Configure components and rules | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-005 | EX-P-01 | EX-F-005 | Link syllabus | EX-IN-001, EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010, EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-018, EX-IN-019, EX-IN-020, EX-IN-021 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-006 | EX-P-02 | EX-F-007 | Edit manual schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-007 | EX-P-02 | EX-F-008 | Generate schedule proposal | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-008 | EX-P-02 | EX-F-010 | Publish approved timetable | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-009 | EX-P-02 | EX-F-011 | Correct schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029, EX-IN-030 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-010 | EX-P-03 | EX-F-013 | Create candidate roster | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-011 | EX-P-03 | EX-F-014 | Assign exam rolls | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-012 | EX-P-03 | EX-F-015 | Map candidate subjects | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-013 | EX-P-03 | EX-F-016 | Review eligibility changes | EX-IN-031, EX-IN-032, EX-IN-033, EX-IN-034, EX-IN-035, EX-IN-036 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-014 | EX-P-04 | EX-F-017 | Assign approved paper | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-015 | EX-P-04 | EX-F-018 | Allocate rooms | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-016 | EX-P-04 | EX-F-019 | Assign examination duties | EX-IN-037, EX-IN-038, EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042, EX-IN-043 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-017 | EX-P-05 | EX-F-021 | Enter individual marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-018 | EX-P-05 | EX-F-022 | Enter bulk marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-019 | EX-P-05 | EX-F-023 | Import marks spreadsheet | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-020 | EX-P-05 | EX-F-024 | Set assessment status | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048, EX-IN-049, EX-IN-050, EX-IN-051 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-021 | EX-P-06 | EX-F-026 | Verify marks batch | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-022 | EX-P-06 | EX-F-027 | Submit marks for approval | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-023 | EX-P-06 | EX-F-028 | Approve or reject marks | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-024 | EX-P-06 | EX-F-029 | Request marks correction | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-025 | EX-P-06 | EX-F-030 | Apply approved correction | EX-IN-052, EX-IN-053, EX-IN-054, EX-IN-055, EX-IN-056, EX-IN-057 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| EX-DLG-026 | EX-P-07 | EX-F-034 | Export permitted reports | EX-IN-058, EX-IN-059, EX-IN-060, EX-IN-061 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |



## Original Master field ID crosswalk
The baseline EX-001–024 and MK-001–012 remain external normative IDs. New IN IDs are proposed UI-control aliases, not replacements; repeating component fields distinguish each configured component. Student and roll are protected derived displays.

| Master ID | Proposed control(s) | Meaning |
| --- | --- | --- |
| EX-001 | EX-IN-002 | Exam name |
| EX-002 | EX-IN-004 | Exam type |
| EX-003 | EX-IN-003 | Year |
| EX-004 | EX-IN-007 | Class selection |
| EX-005 | EX-IN-010 | Subject selection |
| EX-006 | EX-IN-005 | Start date |
| EX-007 | EX-IN-006 | End date |
| EX-008 | EX-IN-011 | Full marks |
| EX-009 | EX-IN-012 + EX-IN-013 | Written maximum |
| EX-010 | EX-IN-012 + EX-IN-013 | MCQ maximum |
| EX-011 | EX-IN-012 + EX-IN-013 | Practical maximum |
| EX-012 | EX-IN-012 + EX-IN-013 | Other maximum |
| EX-013 | EX-IN-016 | Pass profile |
| EX-014 | EX-IN-017 | Grading scale version |
| EX-015 | EX-IN-018 | Syllabus |
| EX-016 | EX-IN-019 | Duration |
| EX-017 | EX-IN-023 | Date |
| EX-018 | EX-IN-024 | Start time |
| EX-019 | EX-IN-025 | End time |
| EX-020 | EX-IN-027 | Shift context |
| EX-021 | EX-IN-040 | Classroom |
| EX-022 | EX-IN-041 | Invigilator |
| EX-023 | EX-IN-038 | Paper |
| EX-024 | EX-IN-020 | Instructions |
| MK-001 | EX-IN-051 | Exam filter |
| MK-002 | EX-IN-051 / EX-IN-044 | Exam subject context and exact candidate subject |
| MK-003 | EX-IN-051 | Class/section filter |
| MK-004 | EX-IN-044 | Student derived from exact candidate subject/enrollment |
| MK-005 | EX-IN-044 / EX-IN-033 | Derived exam roll from candidate; never editable in marks grid |
| MK-006 | EX-IN-045 + EX-IN-046 | Written obtained |
| MK-007 | EX-IN-045 + EX-IN-046 | MCQ obtained |
| MK-008 | EX-IN-045 + EX-IN-046 | Practical obtained |
| MK-009 | EX-IN-045 + EX-IN-046 | Other obtained |
| MK-010 | EX-IN-047 | Assessment status |
| MK-011 | EX-IN-048 | Remarks |
| MK-012 | EX-IN-055 | Correction reason |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EX-F-001 | EX-P-01 | manage_type | EX-IN-001 | — | EX-AO-001 | Exam type ID, name, lifecycle and reference warning | EX-OUT-001 | M20 exam setup |
| EX-F-002 | EX-P-01 | create | EX-IN-002, EX-IN-003, EX-IN-004, EX-IN-005, EX-IN-006 | — | EX-AO-002 | Draft exam ID, dates, status | EX-OUT-001 | M20 exam setup |
| EX-F-003 | EX-P-01 | map_scope | EX-IN-003, EX-IN-007, EX-IN-008, EX-IN-009, EX-IN-010 | — | EX-AO-003 | Exam class and subject IDs, rejected combinations | EX-OUT-001 | M20 exam setup |
| EX-F-004 | EX-P-01 | configure_rules | EX-IN-011, EX-IN-012, EX-IN-013, EX-IN-014, EX-IN-015, EX-IN-016, EX-IN-017, EX-IN-019, EX-IN-020 | — | EX-AO-004 | Component total, full marks, pinned rules and duration | EX-OUT-001 | M20 exam setup |
| EX-F-005 | EX-P-01 | link_syllabus | EX-IN-018 | — | EX-AO-005 | Exact syllabus link or mismatch issue | EX-OUT-001 | M20 exam setup |
| EX-F-006 | EX-P-01 | read_context | EX-IN-021 | — | EX-AO-006 | Scoped exam subject context and revision (no question content) | EX-OUT-001 | M20 exam setup |
| EX-F-007 | EX-P-02 | edit_schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027 | — | EX-AO-007 | Schedule draft row and collision details | EX-OUT-002 | M20 scheduling |
| EX-F-008 | EX-P-02 | generate_schedule | EX-IN-022, EX-IN-023, EX-IN-026, EX-IN-027, EX-IN-028 | — | EX-AO-008 | Job proposal, unassigned subjects, solver status | EX-OUT-002 | M20 scheduling |
| EX-F-009 | EX-P-02 | validate_schedule | EX-IN-030 | — | EX-AO-009 | Interval conflicts by resource and schedule ID | EX-OUT-002 | M20 scheduling |
| EX-F-010 | EX-P-02 | publish_schedule | EX-IN-030 | — | EX-AO-010 | Current published timetable revision and receipt | EX-OUT-002 | M20 scheduling |
| EX-F-011 | EX-P-02 | revise_schedule | EX-IN-022, EX-IN-023, EX-IN-024, EX-IN-025, EX-IN-026, EX-IN-027, EX-IN-028, EX-IN-029 | — | EX-AO-011 | New revision and affected cards/plans | EX-OUT-002 | M20 scheduling |
| EX-F-012 | EX-P-03 | preview_candidates | EX-IN-031, EX-IN-032, EX-IN-036 | — | EX-AO-012 | Eligible enrollment preview and excluded reasons | EX-OUT-003 | M20 candidate service with M06 |
| EX-F-013 | EX-P-03 | create_candidates | EX-IN-031, EX-IN-032, EX-IN-034 | — | EX-AO-013 | Candidate IDs, created count and receipt | EX-OUT-003 | M20 candidate service with M06 |
| EX-F-014 | EX-P-03 | assign_roll | EX-IN-031, EX-IN-033 | — | EX-AO-014 | Exam roll assignments and duplicate issues | EX-OUT-003 | M20 candidate service with M06 |
| EX-F-015 | EX-P-03 | map_subjects | EX-IN-031, EX-IN-035 | — | EX-AO-015 | Candidate subject mapping and exclusions | EX-OUT-003 | M20 candidate service with M06 |
| EX-F-016 | EX-P-03 | review_eligibility | EX-IN-031, EX-IN-034 | — | EX-AO-016 | Eligibility decision, dependent-record impacts | EX-OUT-003 | M20 candidate service with M06 |
| EX-F-017 | EX-P-04 | assign_paper | EX-IN-037, EX-IN-038 | — | EX-AO-017 | Approved paper assignment reference, no key | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| EX-F-018 | EX-P-04 | assign_room | EX-IN-039, EX-IN-040 | — | EX-AO-018 | Room allocation/booking conflict | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| EX-F-019 | EX-P-04 | assign_duty | EX-IN-039, EX-IN-040, EX-IN-041, EX-IN-042 | — | EX-AO-019 | Duty assignment and teacher conflict | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| EX-F-020 | EX-P-04 | read | EX-IN-043 | — | EX-AO-020 | Scoped duty/assignment status | EX-OUT-004 | M20 paper and duty service with M18/M07 |
| EX-F-021 | EX-P-05 | enter_marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048 | — | EX-AO-021 | Saved component value/status and revision | EX-OUT-005 | M20 marks service |
| EX-F-022 | EX-P-05 | bulk_marks | EX-IN-044, EX-IN-045, EX-IN-046, EX-IN-047, EX-IN-048 | — | EX-AO-022 | Bulk row receipt and per-row validation | EX-OUT-005 | M20 marks service |
| EX-F-023 | EX-P-05 | import_marks | EX-IN-049, EX-IN-050, EX-IN-051 | — | EX-AO-023 | Import preview, errors, committed batch status | EX-OUT-005 | M20 marks service |
| EX-F-024 | EX-P-05 | set_status | EX-IN-044, EX-IN-045, EX-IN-047, EX-IN-048 | — | EX-AO-024 | Assessment status and null/zero validation | EX-OUT-005 | M20 marks service |
| EX-F-025 | EX-P-05 | read_progress | EX-IN-051 | — | EX-AO-025 | Marks entered/missing/absent/withheld counts | EX-OUT-005 | M20 marks service |
| EX-F-026 | EX-P-06 | verify | EX-IN-057 | EX-IN-052, EX-IN-056 | EX-AO-026 | Verification issues and snapshot hash | EX-OUT-006 | M20 approval service |
| EX-F-027 | EX-P-06 | submit | None; server context | EX-IN-052, EX-IN-056 | EX-AO-027 | Submitted approval request and snapshot hash | EX-OUT-006 | M20 approval service |
| EX-F-028 | EX-P-06 | review | EX-IN-053, EX-IN-054 | EX-IN-052, EX-IN-056 | EX-AO-028 | Decision and approved snapshot reference | EX-OUT-006 | M20 approval service |
| EX-F-029 | EX-P-06 | request_correction | EX-IN-055 | EX-IN-056 | EX-AO-029 | Correction request, affected records | EX-OUT-006 | M20 approval service |
| EX-F-030 | EX-P-06 | apply_correction | EX-IN-055 | EX-IN-056 | EX-AO-030 | Approved correction receipt and new revision (values from approved correction) | EX-OUT-006 | M20 approval service |
| EX-F-031 | EX-P-06 | read_snapshot | EX-IN-057 | EX-IN-052 | EX-AO-031 | Authorized approved component snapshot, hash and rule refs | EX-OUT-006 | M20 approval service |
| EX-F-032 | EX-P-07 | read_reports | EX-IN-058, EX-IN-061 | EX-IN-060 | EX-AO-032 | Schedule, candidate/roll and duty report rows | EX-OUT-007 | M20 reporting |
| EX-F-033 | EX-P-07 | read_progress_report | EX-IN-058, EX-IN-061 | EX-IN-060 | EX-AO-033 | Marks completion and correction history | EX-OUT-007 | M20 reporting |
| EX-F-034 | EX-P-07 | export | EX-IN-058, EX-IN-059, EX-IN-061 | EX-IN-060 | EX-AO-034 | Scoped PDF/Excel artifact status and reference | EX-OUT-007 | M20 reporting |
