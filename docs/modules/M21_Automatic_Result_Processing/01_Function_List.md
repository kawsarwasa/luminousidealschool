> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-01 — Function List | Automatic Result Processing

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M04,M06,M12,M20,M05. Master table inventory: `result_processing_batches,results,subject_results,result_component_snapshots,result_approvals,result_publications,result_revisions`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| RP-F-001 | Select approved marks snapshot | RP-P-01 | select_snapshot | M21 result processing | Exact approved M20 hash, reject stale or incomplete required input |
| RP-F-002 | Select grading and pass rules | RP-P-01 | select_rules | M21 result processing | Use approved M04 rule revision and M20 components, no hardcoded GPA |
| RP-F-003 | Validate readiness | RP-P-01 | validate | M21 result processing | Required assessment state and optional/weighted policy explicitly configured |
| RP-F-004 | Preview result job | RP-P-01 | preview | M21 result processing | Show candidate scope and validation issues |
| RP-F-005 | Calculate subject result | RP-P-02 | calculate_subject | M21 calculation | Decimal total, percent, grade and GP from pinned rules |
| RP-F-006 | Apply component pass rules | RP-P-02 | calculate_pass | M21 calculation | Respect each approved component threshold |
| RP-F-007 | Apply optional subject policy | RP-P-02 | apply_optional | M21 calculation | Only configured optional treatment, no inferred bonus |
| RP-F-008 | Apply weighted assessment | RP-P-02 | apply_weights | M21 calculation | Use exact approved weights, reject invalid profile |
| RP-F-009 | Calculate overall GPA and result | RP-P-02 | calculate_overall | M21 calculation | Use pinned rule version and explicit rounding |
| RP-F-010 | Handle incomplete and withheld records | RP-P-02 | classify_status | M21 calculation | Do not map missing or withheld to zero |
| RP-F-011 | Inspect calculation exceptions | RP-P-02 | read_issues | M21 calculation | Explain affected candidate and missing prerequisite |
| RP-F-012 | View individual result | RP-P-03 | read_individual | M21 reporting | Authorized subject/component details |
| RP-F-013 | View tabulation | RP-P-03 | read_tabulation | M21 reporting | Match batch snapshot |
| RP-F-014 | View subject and GPA distribution | RP-P-03 | read_distribution | M21 reporting | Consistent denominator and result states |
| RP-F-015 | Calculate merit if applicable | RP-P-03 | calculate_merit | M21 reporting | Only explicitly authorized tie and ranking policy |
| RP-F-016 | Export tabulation | RP-P-03 | export | M21 reporting | Permission and pinned version enforced |
| RP-F-017 | Submit result batch | RP-P-04 | submit | M21 approval and publication | Pin marks and rule fingerprints |
| RP-F-018 | Approve or reject | RP-P-04 | review | M21 approval and publication | Reviewer policy and immutable approved result |
| RP-F-019 | Publish approved result | RP-P-04 | publish | M21 approval and publication | Explicit permission and publication revision |
| RP-F-020 | View publication status | RP-P-04 | read_status | M21 approval and publication | Public/portal service sees published only |
| RP-F-021 | Identify impacted result | RP-P-05 | inspect_impact | M21 revision service | New approved M20 marks do not overwrite old result |
| RP-F-022 | Request result correction | RP-P-05 | request_revision | M21 revision service | Reason and source version required |
| RP-F-023 | Reprocess new revision | RP-P-05 | reprocess | M21 revision service | Recalculate with explicitly selected approved inputs |
| RP-F-024 | Supersede after approval | RP-P-05 | supersede | M21 revision service | Retain old issued artifacts and audit history |
| RP-F-025 | Serve authorized result version | RP-P-05 | read_result | M21 revision service | M22 approved issue vs portal published scope enforced |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
