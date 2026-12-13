> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-01 — Function List | Student Promotion

**Status:** R2 FINAL REVIEW DRAFT, STEP 00.05 — owner authorization to develop, not Final Acceptance. No GitHub push of this draft. No implementation, migrations or runtime tests.

**Sources:** [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/School_Management_Master_Plan.md); [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/ARCHITECTURE_V1.0.md); [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/master/BATCH_DOCUMENTATION_POLICY_M20-M27.md); [M14–M19 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/f614d3b1e0eb105b0fed63277d7becbb62dca575/docs/progress/batches/M14-M19_R1/ACCEPTANCE.md). Original homepage/dashboard CSS and logo remain authoritative.

## Scope and dependencies

Dependencies: M04,M05,M06,M12,M21. Master table inventory: `promotion_batches,promotion_class_mappings,promotion_records,promotion_roll_rules`. Exact table ownership and per-column mapping are subject to Step 08. Shared sources never duplicated.

## Function register

| Function ID | Function | Page ID | Proposed action | Owner/service | Validation or expected outcome |
| --- | --- | --- | --- | --- | --- |
| PR-F-001 | Create promotion batch | PR-P-01 | create | M27 planning | Target year later, source/target distinct |
| PR-F-002 | Configure class mapping | PR-P-01 | map_class | M27 planning | Authorized M12 target combinations |
| PR-F-003 | Configure roll rule | PR-P-01 | configure_roll | M27 planning | Explicit approved sequence, no implicit active-year switch |
| PR-F-004 | Select published result batch | PR-P-01 | select_result | M27 planning | M21 published source revision only where required |
| PR-F-005 | Generate recommendation | PR-P-02 | recommend | M27 candidate service | Apply approved failed/repeat/graduation policy |
| PR-F-006 | Select candidate list | PR-P-02 | select_candidates | M27 candidate service | Stable source enrollment identity |
| PR-F-007 | Set manual override | PR-P-02 | override | M27 candidate service | Authorized reason required |
| PR-F-008 | Assign repeat or graduation | PR-P-02 | set_outcome | M27 candidate service | Graduation creates no target enrollment |
| PR-F-009 | Inspect exceptions | PR-P-02 | read_issues | M27 candidate service | Explain missing result, mapping or eligibility |
| PR-F-010 | Choose target placement | PR-P-03 | select_placement | M27/M06/M12 | Valid academic combination and capacity |
| PR-F-011 | Choose target subjects | PR-P-03 | select_subjects | M27/M06/M12 | M12 applicability and M06 service |
| PR-F-012 | Preview new roll list | PR-P-03 | preview_roll | M27/M06/M12 | No duplicate within approved roll scope |
| PR-F-013 | Validate bulk plan | PR-P-03 | validate | M27/M06/M12 | All selected records, target capacity and version preconditions |
| PR-F-014 | Submit promotion plan | PR-P-04 | submit | M27 approval with M06 | Immutable preview fingerprint |
| PR-F-015 | Approve or reject | PR-P-04 | review | M27 approval with M06 | M05 scoped approval |
| PR-F-016 | Execute approved promotion | PR-P-04 | execute | M27 approval with M06 | Transactional M06 enrollment creation under canonical locks |
| PR-F-017 | Retry batch | PR-P-04 | retry | M27 approval with M06 | Idempotent, no duplicate target enrollment |
| PR-F-018 | Handle failed execution | PR-P-04 | read_failure | M27 approval with M06 | Record explicit rollback/exception, no silent partial data |
| PR-F-019 | View old/new enrollment linkage | PR-P-05 | read_history | M27 history with M06 | Preserve old roll and exam history |
| PR-F-020 | Request correction | PR-P-05 | request_correction | M27 history with M06 | Reason and source revision required |
| PR-F-021 | Apply authorized correction | PR-P-05 | apply_correction | M27 history with M06 | Use canonical M06 historical correction service |
| PR-F-022 | View promotion/repeat/graduation reports | PR-P-05 | read_reports | M27 history with M06 | Counts by recorded outcome |
| PR-F-023 | Export report | PR-P-05 | export | M27 history with M06 | Permission and filter scope enforced |

## Boundaries

Every action requires M05 server-side authorization, school scope and applicable object scope. Proposed action labels are not fixed role names or accepted permission IDs. Read actions cannot mutate domain records; writes require authoritative service, concurrency validation and audit. Error, empty, unauthorized and dependency-unavailable states are explicit. Missing institutional policy blocks dependent operations rather than inventing default values. No online exams, RFID, attendance, fees, guardian portal, AI question generation or new module.
