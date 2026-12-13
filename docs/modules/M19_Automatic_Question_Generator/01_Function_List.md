# M19-01 — Function List | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M19 owns blueprint and job/diagnostics, selects only approved existing M17 question versions, uses M18 draft/approval/export owner. No synthetic questions, no AI APIs, no automatic approval, no silent hard relaxation.

**Dependencies:** M05,M07,M12,M13,M17,M18; M20 exam foundation and previous exam data required.

**Master database baseline (logical; not migration):** exam_blueprints, blueprint_sections, blueprint_chapter_rules, blueprint_difficulty_rules, question_generation_jobs, question_generation_inputs, generation_excluded_exams, question_generation_issues; shared M18 paper tables.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AG-F-001 | AG-P-01 | List blueprint versions | read | class/subject; state; version | scope-filtered blueprint list | M05 class/subject scope | Unscoped blueprint hidden |
| AG-F-002 | AG-P-01 | Create blueprint draft | create | name; class; subject; version | draft blueprint ID | M12 applicability; no fake exam row | Wrong class/subject rejected |
| AG-F-003 | AG-P-01 | Clone blueprint version | clone | source version; new version | new draft and lineage | Approved immutable; new validation | Original blueprint unchanged |
| AG-F-004 | AG-P-01 | Review blueprint lifecycle | review | revision; decision; reason | approved/returned version | Human authorized approval, no self approval default | Stale approval denied |
| AG-F-005 | AG-P-02 | Configure section counts | configure | section type; printed/answer count; marks | validated section rules | Answer<=printed, exact Decimal totals | Invalid count blocked |
| AG-F-006 | AG-P-02 | Set chapter/topic targets | configure | eligible chapter/topic IDs; counts/marks | coverage rule set | Exact approved curriculum/syllabus hierarchy | Out-of-syllabus chapter rejected |
| AG-F-007 | AG-P-02 | Set difficulty targets | configure | difficulty weights/counts | typed distribution | If percentages used sum100; rounding policy proposed | Total95 rejected |
| AG-F-008 | AG-P-02 | Validate blueprint totals | validate | sections; target marks; policies | readiness/contradictions | No invented unequal optional mark policy | Impossible total shown before generation |
| AG-F-009 | AG-P-03 | Resolve exam context | read | M20 exam subject; syllabus | pinned academic and exam refs | M20 owns context; CS-D05 exact link | Unavailable source prevents generation |
| AG-F-010 | AG-P-03 | Select approved question pool | read | blueprint; approved versions; scope | eligible candidates and exclusions | M17 approved bank only; no draft/synthetic items | Unapproved version not eligible |
| AG-F-011 | AG-P-03 | Apply past-exam exclusions | configure | authorized exam IDs; policy | excluded question refs | M20/M18 historical source; unknown not empty | Unavailable history prevents claim of exclusion |
| AG-F-012 | AG-P-03 | Preview coverage feasibility | validate | eligible pool; rule profile | coverage readiness/shortages | Quick necessary checks not proof of global feasibility | Insufficient MCQ count reported |
| AG-F-013 | AG-P-04 | Select set count and shuffle | configure | positive set count; MCQ shuffle flag | validated generation setup | Policy bound; shuffle only display order not answer identity | Zero set count denied |
| AG-F-014 | AG-P-04 | Lock existing question versions | configure | source paper/set; selected row IDs | fixed selection snapshot | Pinned approved version; validate counts/constraints | Lock to out-of-syllabus item rejected |
| AG-F-015 | AG-P-04 | Verify cross-set policy | validate | set count; overlap policy; pool | explicit policy/shortage | No implied equivalent difficulty from tags | Missing overlap policy flagged |
| AG-F-016 | AG-P-05 | Freeze job snapshot | prepare | blueprint/exam/pool refs; locks; exclusions; seed/version | immutable snapshot | Include content revisions; no raw answers in diagnostics/events | Source edit does not mutate job |
| AG-F-017 | AG-P-05 | Request generation job | generate | snapshot; operation ID | queued job | Idempotent; no synthetic question generation | Retry returns same job |
| AG-F-018 | AG-P-05 | Inspect job state | read | job ID | lifecycle and solver status | Timeout/unknown not infeasible | Timeout labeled unresolved |
| AG-F-019 | AG-P-05 | Request cancellation | cancel | job; reason | cancel request/status | No partially approved paper | Completed job not overwritten canceled |
| AG-F-020 | AG-P-05 | Validate candidate sets | validate | candidate IDs; exact option order; rules | hard compliance result | Independent validation; no hard relaxation | Duplicate or marks violation blocks apply |
| AG-F-021 | AG-P-06 | Import draft via M18 | apply_draft | candidate hash; job; operation ID | M18 draft(s) IDs | Same owner service; atomic policy explicit | Replay creates no extra draft |
| AG-F-022 | AG-P-06 | Regenerate unlocked selection | regenerate | source candidate/draft; locked IDs; scope | new job and comparison | Preserve fixed items and out-of-scope rows | Locked question remains identical |
| AG-F-023 | AG-P-06 | Replace selected item | replace_via_owner | draft question; approved eligible replacement | M18 updated draft | Revalidate entire blueprint constraints and paper totals | Replacement that breaks chapter quota rejected |
| AG-F-024 | AG-P-06 | Review set option mapping | read | set; paper question | display order -> stable option ID mapping | Correct answer derives from stable identity | Correct option letter changes consistently when shuffled |
| AG-F-025 | AG-P-07 | Inspect compliance report | report | job; set; rule | exact Decimal totals; distribution | Separate answerable/printed counts | Total mismatch flagged |
| AG-F-026 | AG-P-07 | Inspect shortage diagnostics | report | job; rule; scope | required/available/deficit and evidence | Do not mislabel timeout as proven shortage | Unknown outcomes show unresolved |
| AG-F-027 | AG-P-07 | Inspect set comparison | report | sets; policy | overlap/distribution summary | No equivalence guarantee from difficulty labels | Report difference instead of claiming equivalent |
| AG-F-028 | AG-P-07 | Export diagnostic report | export | job; authorized scope | private compliance artifact | No question answers in ordinary diagnostics | Unauthorized export denied |
| AG-F-029 | AG-P-08 | Revalidate current source | validate | M18 draft; exam/blueprint/pool revisions | stale dependency/eligibility report | Current authority and exact version; no auto remap | Exam syllabus change blocks approval until review |
| AG-F-030 | AG-P-08 | Submit through M18 | submit_via_owner | draft ID; current revision | M18 review reference | M18 approval and export only; no separate published paper | No direct publish action |

Total: 30 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
