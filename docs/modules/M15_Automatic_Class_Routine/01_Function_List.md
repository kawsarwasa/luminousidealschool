# M15-01 — Function List | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M15 owns solver job, constraint configuration and diagnostic snapshot; all routine slot writes and publication use M14. Hard constraints never relaxed by timeout. No solver library chosen, no code.

**Dependencies:** M04,M05,M07,M09,M12,M14; future M20 conflicts only after contract approved.

**Master database baseline (logical; not migration):** routine_generation_jobs, routine_constraints, routine_generation_inputs, routine_generation_issues; shared M14 routine_versions, routine_periods, routine_slots.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AR-F-001 | AR-P-01 | Select generation scope | configure | year; sections; rooms; optional source version | normalized scope | Exact M12 tuples, permitted scope | Unknown class/room rejected |
| AR-F-002 | AR-P-01 | Read academic requirements | read | scope; year | subject frequency and room refs | AC-INT-008; NULL frequency unknown | Missing frequency shown not ready |
| AR-F-003 | AR-P-01 | Read teacher context | read | year; assignments; availability; approved leave | eligible candidates and limits | TC-INT-009, HR-INT-005, B-05 | Missing daily limit without policy blocks readiness |
| AR-F-004 | AR-P-01 | Read working calendar | read | year; shift; period configuration | working days; breaks; times | M04 Mon=0; actual interval overlap | Closed day excluded |
| AR-F-005 | AR-P-01 | Preview source readiness | validate | scope; source versions | missing/invalid input report | No inferred defaults; M20 dependency not fabricated | Unavailable provider flagged |
| AR-F-006 | AR-P-02 | Configure hard constraints | configure | typed rule; valid policy parameters | hard rule profile | Baseline hard rules cannot be weakened | Disable overlap constraint rejected |
| AR-F-007 | AR-P-02 | Configure soft preferences | configure | balancing preference; priority | objective configuration | Only approved soft rules; no claim optimality | Soft score does not allow hard conflict |
| AR-F-008 | AR-P-02 | Specify workload overrides | configure | explicit authorized override; reason | effective limit in input snapshot | Cannot override M07 limit without approved policy | Unauthorized higher limit rejected |
| AR-F-009 | AR-P-02 | Set job time limit | configure | bounded positive limit | validated configuration | Deployment bounds not invented; missing policy blocks | Zero/negative invalid |
| AR-F-010 | AR-P-03 | Select fixed slots | configure | source version; selected slots | fixed slot set | Current revision and exact slot identity | Stale source detected |
| AR-F-011 | AR-P-03 | Verify fixed-slot constraints | validate | fixed slots; scope | blocking conflict report | Locked slot and fixed slot must themselves be feasible | Two fixed slots same teacher overlap -> blocked |
| AR-F-012 | AR-P-04 | Freeze job input snapshot | prepare | normalized inputs; source revisions; algorithm version | immutable input fingerprint | Include exact requirements/constraints/locks; no credentials | Master changes do not mutate stored snapshot |
| AR-F-013 | AR-P-04 | Request generation | generate | snapshot; operation ID | queued job | Authorized idempotent job; no duplicate result on retry | Same operation returns same job |
| AR-F-014 | AR-P-04 | Inspect solver job | read | job ID | lifecycle; solver status; timestamps | Separate lifecycle from solver status | Timeout not labeled infeasible |
| AR-F-015 | AR-P-04 | Request cancellation | cancel | job; reason; revision | cancel request/status | Cooperative cancellation if supported; no partial publication | Completed job cannot be rewritten canceled |
| AR-F-016 | AR-P-04 | Handle job outcome | process_result | job; solver outcome; candidate | diagnostic or draft candidate | Revalidate hard constraints independently before M14 import | Invalid candidate yields failure/issue, no draft apply |
| AR-F-017 | AR-P-05 | Compare candidate with source | read | job; source version | added/moved/retained slots | Compare exact snapshot; locked preserved | Locked slot difference highlighted as invalid |
| AR-F-018 | AR-P-05 | Create result draft via M14 | apply_draft | job; candidate hash; operation ID | M14 draft UUID | No direct alternate slot ownership; atomic/idempotent | Repeated apply yields one draft |
| AR-F-019 | AR-P-05 | Regenerate selected scope | regenerate | existing draft; unlocked scope; fixed slots | new job/snapshot | Out-of-scope and locked slots preserved | Partial generation cannot move locked class |
| AR-F-020 | AR-P-05 | Manual adjustment via M14 | edit_via_owner | draft; slot change; revision | M14 result | Same M14 validation, no solver bypass | Manual hard conflict rejected |
| AR-F-021 | AR-P-06 | Inspect unassigned lessons | read | job; section; requirement | unassigned count and reason | Distinguish proven shortage from unknown/time limit | Timeout output reports unresolved, not infeasible |
| AR-F-022 | AR-P-06 | Inspect hard violations | read | job; rule; affected entity | constraint diagnostics | Private staff details permission-filtered | Unscoped teacher details masked |
| AR-F-023 | AR-P-06 | Calculate workload balance | report | candidate; teacher/day/week | loads; soft objective measure | Report metric formula and source; no guaranteed fairness | Loads count distinct actual slots |
| AR-F-024 | AR-P-06 | Export diagnostics | export | job; authorized scope | job report and provenance | No private inputs outside permitted scope | Denied export logged |
| AR-F-025 | AR-P-07 | Revalidate current readiness | validate | result draft; current providers | readiness and stale dependency flags | Source revisions and current constraints; unknown blocks | Leave after job creation triggers revalidation |
| AR-F-026 | AR-P-07 | Submit to M14 review | submit_via_owner | result draft; current revision | M14 review ref | M15 never publishes; M14 owns approval/publication | No direct publish action in M15 |

Total: 26 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
