# STEP 00.05 — M20–M27 R1 source register

**Status:** R1 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Verified baseline GitHub commit f614d3b1e0eb105b0fed63277d7becbb62dca575 from previous checkpoint. Master copy matched exact Git blob 7e258134f40444c84be525148a34049c6a888d1a after restoring trailing newline. Initial 27 manifest entries verified.

# STEP 00.05 — M20–M27 historical preflight (retained for reference)

**Date:** 2026-12-13. **Status:** STEP 00.05 authorized and started after verified STEP 00.04 checkpoint. No accepted M20–M27 content. GitHub main verified `f614d3b1e0eb105b0fed63277d7becbb62dca575` (M01–M19 accepted and pushed). M14–M19 R1 60 files and 13 decisions accepted, checkpoint complete. No source modification.

## Normative references and precedence

- [Master SRS V3.0 / Master Database V1.0 / original roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), M20–M27 scope lines 356–499, Phase 00 roadmap in Part III. Use exact master table/column designs; do not change master until explicitly approved.
- [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [Progress](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/progress/DEVELOPMENT_PROGRESS.md), [M06 approved quality baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md).
- Owner-accepted local M14–M19 R1 decision register is binding for this preflight; P-01–P-05 especially M20 exact examination subject contract, exact Decimal answerable marks, approved question version, paper confidentiality and immutable approval snapshots. R-01–R-04 and I-01–I-02 remain accepted. M16 is Printable ID Card, not RFID. Any older RFID reference in M25 scope is superseded.
- No fees/payment, online examination, RFID, AI question generation, attendance, guardian portal or new module. Reuse original index/dashboard CSS and logo. Do not infer official grading, admission or merit policy.

## Scope and proposed canonical ownership (not final design)

| Module | Functional clusters for the upcoming Function List | Master-owned tables | Reused sources / output consumer |
|---|---|---|---|
| M20 Examination Management | Exam type; exam/year/class setup; subject/component marks; pass-rule/grading and syllabus links; manual and automatic timetable; real-time overlap validation; candidate eligibility; exam roll; paper mapping; room and exam duty; marks single/bulk/import; absent/missing/withheld state; verification; approval snapshot; correction history and progress | exam_types, exams, exam_classes, exam_subjects, exam_rule_profiles, exam_components, exam_schedules, exam_candidates, candidate_subjects, exam_duties, exam_paper_assignments, marks, marks_import_batches, marks_approvals, marks_change_history | M04,05,06,07,12,13,18,19; M21,23,24,25,26 |
| M21 Automatic Result Processing | Approved marks snapshot; calculate subject marks/percentage/grade/GP; pass by component; optional and weighted policy; GPA and overall status; incomplete/withheld handling; tabulation; merit only when authorized; review; approval; publication; revision | result_processing_batches, results, subject_results, result_component_snapshots, result_approvals, result_publications, result_revisions | M04,06,12,20; M22,25,26,27 |
| M22 Marksheet Generator | Select eligible approved result; template/authorized signature; preview; individual/bulk issue; unique number; snapshot; PDF/print; private portal download; revision and supersession; issue list | marksheets, marksheet_snapshots, marksheet_artifacts | M04,06,21,25 |
| M23 Admit Card Generator | Eligible candidate; exact published schedule; template/photo/exam roll; instructions/signature; preview; individual/bulk issue; private PDF; reissue and revoke/supersede after schedule correction | admit_cards, admit_card_snapshots, admit_card_artifacts | M04,06,20,25 |
| M24 Automatic Seat Plan | Room layout version; rows/benches/seats; unavailable seats; exam-session candidate set; allocation/mixing policy; special seat; lock; capacity check; regenerate; validate; approve/publish; door sheet/bench slip/invigilator list | room_layout_versions, room_seats, seat_plans, seat_plan_schedules, seat_plan_rooms, seat_assignments, seat_plan_generation_jobs, seat_plan_artifacts | M12,20; M25,26 |
| M25 Student Portal | Login/preferences; own profile and academic history; subject/routine/syllabus; notices; examination schedule/roll; admit card; seat; published result/marksheet; password change | No new domain-owned tables proposed; read existing source and M05 preferences | M05,06,13,14,20–24,27; M02 notices; M16 only if explicitly approved |
| M26 Teacher Portal | Login/dashboard; own profile; assigned class/subject/student list; routine/workload; question entry/review status; authorized paper builder/generator; marks; duty; permitted results; leave request/status; notices/password | No new domain-owned tables proposed; reuse M05, M07, M09, M17–20 | M02,05,07,09,12,14,17–21 |
| M27 Student Promotion | Source/target year/class; mapping; result-based candidate recommendation; manual reasoned override; repeat/graduation; bulk preview; section/group/subjects/roll; capacity; approval; atomic enrollment; correction history/retry | promotion_batches, promotion_class_mappings, promotion_records, promotion_roll_rules; M06 retains enrollment/subject ownership | M04,06,12,21; M25 history |

## Critical integration contracts to develop before acceptance

These are proposed contract semantics, not API implementation or finalized event IDs. Verify names against accepted module integration documents and M04 shared outbox.

| Provider → consumer | Required payload/snapshot | Fail-closed behavior |
|---|---|---|
| M20 → M18/M19 (P-01) | Exact exam_subject_id, year, class, medium, group, subject, syllabus combination/version, answerable total, duration, status, revision, permission | Unknown, stale, mismatched or inaccessible context blocks paper/generator operations; no fake exam row, no assumed syllabus union. |
| M18 → M20 | Approved immutable paper ID/version, subject, set, content approval fingerprint, confidential artifact access reference | Reject wrong subject, stale approval or unauthorized role; answer key never returned by question-only permission. |
| M20 → M21 | Exact marks approval snapshot/hash, candidate set, required components and approved grading/pass/optional rules revision | Reject missing or changed snapshot. Missing/withheld/absent distinct from numeric zero. Block final processing until applicable approved policy is satisfied. |
| M21 → M22/M25/M26/M27 | Result version, approval/publication state, class/candidate identity and effective revision | M22 office issue requires approved result; portal read requires publication and ownership; promotion recommendation uses published result only. No recalculation in consumers. |
| M20 → M23 | Candidate eligibility, exam roll, published schedule version, exam identity, class, permitted photo/signature references | No issue for ineligible or stale schedule. Reissue creates new immutable issue, previous document superseded/revoked explicitly. |
| M20/M12 → M24 | Exact exam session, eligible candidates, real time interval, room IDs/capacity, pinned layout, room availability | Reject overlapping room bookings, duplicate assignments, unavailable seats, insufficient capacity; never invent seat. |
| M24 → M25/M26 | Published candidate-specific seat/room and authorized duty/room list | No prepublication or unrelated student data disclosure. |
| M27 → M06/M12 | Approved promotion plan, source enrollment, target year/class section/subjects/roll, idempotency and expected revisions | Lock authoritative target capacity and roll; reject stale or duplicate enrollment; graduation creates no enrollment. Preserve historical enrollment and all old documents. |
| M05 + M07/M09 → M26 | Current authorized identity, active employment, action-specific scoped grant and assignment | Inactive/expired grants denied; no implicit administrator role or unrelated marks/paper access. |

## Candidate decision register — not approved

The exact decisions and IDs will be established after detailed review; no choices below silently become accepted policy.

1. Exam correction version lineage: preserve approved marks snapshots, new correction authorization, downstream impact detection and explicit result revision; confirm lock scope and fingerprint format.
2. Examination timetable: real-time conflicts for candidate participation, room and invigilator; M04 calendar and M12 capacity reused. Auto scheduling reports unknown/infeasible distinctly; no silent relaxation.
3. Grade/pass/optional/weighted result rules: configurable, versioned and explicitly approved; decimal precision, rounding stage and tie treatment need fixture-based agreement. No national formula assumed.
4. Absent/missing/withheld results: distinct states and explicit approved calculation policy; no default zero conversion or publication with unresolved required marks.
5. Result and document revision: immutable prior versions and artifacts, new authorized version only, superseded/revoked status and restricted download; no overwriting issued files.
6. Seat allocation: one candidate and one seat per session; lock retention, room capacity, layout consistency and overlap checked; separation/mixing policy must identify hard versus soft constraints.
7. Portal isolation: student object ownership, teacher class/subject/time scope, no duplicated source records, safe private files and recheck permissions for each action.
8. Promotion: target year capacity, roll sequencing, retry, repeat/graduation and failure atomicity; no automatic active-year switch. Reconcile M06 and approved M12/M10 lock order before final design.

## Proposed review fixtures (not executed)

- M20: out-of-range marks, duplicate exam roll, concurrent correction, room overlap, unauthorized teacher; verify one approved marks snapshot for one revision.
- M21: hand-calculated configured-rule fixtures, optional subject and component pass edge cases, incomplete required marks block; approved old result immutable when rule changes.
- M22: published/approved eligibility differences, template and signature revision, PDF equals pinned result; retry does not issue new number.
- M23: ineligible candidate blocked, corrected schedule causes explicit reissue, bulk selection and exam roll match; unauthorized download denied.
- M24: 240 candidates/240 valid seats, 241 candidates/240 seats shortage, disabled/locked seats, concurrent overlapping room plan, exact seat uniqueness.
- M25: own records only; request another student's ID/download denied; only published results, mobile and Bengali/English display.
- M26: unrelated class/subject marks and confidential answer key denied, valid scoped workflow calls original service, staff deactivation revokes access.
- M27: retry yields one target enrollment, concurrent full capacity reject, repeat/graduation cases, old results/marksheets unchanged.

## Deliverable and gates

After the verified STEP 00.04 checkpoint: create 8 × 10 = 80 requirements documents, using canonical 01_Function_List.md … 10_Final_Specification_V1.0.md (draft naming until acceptance), plus decision/dependency, source register, reconciliation, traceability and QA evidence. Stable IDs for functions/pages/fields/outputs/rules/tests/contracts; exact per-field validation & DB mapping, page/dialog placement, permission and failure/transaction semantics; typed source references and test expected results. Audit every module against M06; do not equate structural checks with independent semantic, PostgreSQL, solver, rendering or runtime verification. Carry forward M14–M19 technical findings into 00.06/00.07 and roadmap implementation phases. No interim approvals, no unaccepted GitHub push. STEP 00.05 final acceptance and docs checkpoint must precede STEP 00.06, then STEP 00.07. No code.
