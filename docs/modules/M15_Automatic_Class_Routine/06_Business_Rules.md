# M15-06 — Business Rules | Automatic Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| AR-BR-001 | AR-F-001 | Exact M12 tuples, permitted scope | Unknown class/room rejected |
| AR-BR-002 | AR-F-002 | AC-INT-008; NULL frequency unknown | Missing frequency shown not ready |
| AR-BR-003 | AR-F-003 | TC-INT-009, HR-INT-005, B-05 | Missing daily limit without policy blocks readiness |
| AR-BR-004 | AR-F-004 | M04 Mon=0; actual interval overlap | Closed day excluded |
| AR-BR-005 | AR-F-005 | No inferred defaults; M20 dependency not fabricated | Unavailable provider flagged |
| AR-BR-006 | AR-F-006 | Baseline hard rules cannot be weakened | Disable overlap constraint rejected |
| AR-BR-007 | AR-F-007 | Only approved soft rules; no claim optimality | Soft score does not allow hard conflict |
| AR-BR-008 | AR-F-008 | Cannot override M07 limit without approved policy | Unauthorized higher limit rejected |
| AR-BR-009 | AR-F-009 | Deployment bounds not invented; missing policy blocks | Zero/negative invalid |
| AR-BR-010 | AR-F-010 | Current revision and exact slot identity | Stale source detected |
| AR-BR-011 | AR-F-011 | Locked slot and fixed slot must themselves be feasible | Two fixed slots same teacher overlap -> blocked |
| AR-BR-012 | AR-F-012 | Include exact requirements/constraints/locks; no credentials | Master changes do not mutate stored snapshot |
| AR-BR-013 | AR-F-013 | Authorized idempotent job; no duplicate result on retry | Same operation returns same job |
| AR-BR-014 | AR-F-014 | Separate lifecycle from solver status | Timeout not labeled infeasible |
| AR-BR-015 | AR-F-015 | Cooperative cancellation if supported; no partial publication | Completed job cannot be rewritten canceled |
| AR-BR-016 | AR-F-016 | Revalidate hard constraints independently before M14 import | Invalid candidate yields failure/issue, no draft apply |
| AR-BR-017 | AR-F-017 | Compare exact snapshot; locked preserved | Locked slot difference highlighted as invalid |
| AR-BR-018 | AR-F-018 | No direct alternate slot ownership; atomic/idempotent | Repeated apply yields one draft |
| AR-BR-019 | AR-F-019 | Out-of-scope and locked slots preserved | Partial generation cannot move locked class |
| AR-BR-020 | AR-F-020 | Same M14 validation, no solver bypass | Manual hard conflict rejected |
| AR-BR-021 | AR-F-021 | Distinguish proven shortage from unknown/time limit | Timeout output reports unresolved, not infeasible |
| AR-BR-022 | AR-F-022 | Private staff details permission-filtered | Unscoped teacher details masked |
| AR-BR-023 | AR-F-023 | Report metric formula and source; no guaranteed fairness | Loads count distinct actual slots |
| AR-BR-024 | AR-F-024 | No private inputs outside permitted scope | Denied export logged |
| AR-BR-025 | AR-F-025 | Source revisions and current constraints; unknown blocks | Leave after job creation triggers revalidation |
| AR-BR-026 | AR-F-026 | M15 never publishes; M14 owns approval/publication | No direct publish action in M15 |
| AR-BR-027 | R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. |
| AR-BR-028 | R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. |
| AR-BR-029 | R-03 | Hard: real-time teacher/class/room overlap, period/day, scope/subject/teacher eligibility, availability/workload, room capacity, weekly requirements and locks. Soft only approved preferences e.g. minimize idle gaps or distribute workload. Job time and size positive and bounded by deployment configuration; block if not configured. Timeout/unknown never implies infeasible; independently validate candidates before import. Solver library selection deferred. | Known feasible fixture passes; deliberately inconsistent locks block; timeout with no feasible candidate reports unresolved. |
| AR-BR-030 | R-04 | Use a new job and immutable source revision; fixed/locked and out-of-scope slots frozen by exact identity and values. A partial candidate may be displayed with explicit unassigned lessons; never imported as ready if hard conflicts or missing required lessons. M14 owner may accept only complete validated candidate as draft; any subsequent edits revalidate. | Stale source or altered lock rejects import; source draft unchanged on failure. |
| AR-BR-031 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| AR-BR-032 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| AR-BR-033 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| AR-BR-034 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| AR-BR-035 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| AR-BR-036 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| AR-BR-037 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| AR-BR-038 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. | Coverage/version supersession schema and exclusion mechanism design in 00.06/Phase07; no invented physical constraint. |
| R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. | School holiday makeup and exceptional substitution eligibility require explicit future policy; no bypass by default. |
| R-03 | Hard: real-time teacher/class/room overlap, period/day, scope/subject/teacher eligibility, availability/workload, room capacity, weekly requirements and locks. Soft only approved preferences e.g. minimize idle gaps or distribute workload. Job time and size positive and bounded by deployment configuration; block if not configured. Timeout/unknown never implies infeasible; independently validate candidates before import. Solver library selection deferred. | Known feasible fixture passes; deliberately inconsistent locks block; timeout with no feasible candidate reports unresolved. | Exact resource limits/solver engine Phase07, no new package now. |
| R-04 | Use a new job and immutable source revision; fixed/locked and out-of-scope slots frozen by exact identity and values. A partial candidate may be displayed with explicit unassigned lessons; never imported as ready if hard conflicts or missing required lessons. M14 owner may accept only complete validated candidate as draft; any subsequent edits revalidate. | Stale source or altered lock rejects import; source draft unchanged on failure. | No automatic publication or silent constraint relaxation. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| AR-T-001 | AR-F-001 | Unknown class/room rejected | Planned; execute at relevant implementation phase |
| AR-T-002 | AR-F-002 | Missing frequency shown not ready | Planned; execute at relevant implementation phase |
| AR-T-003 | AR-F-003 | Missing daily limit without policy blocks readiness | Planned; execute at relevant implementation phase |
| AR-T-004 | AR-F-004 | Closed day excluded | Planned; execute at relevant implementation phase |
| AR-T-005 | AR-F-005 | Unavailable provider flagged | Planned; execute at relevant implementation phase |
| AR-T-006 | AR-F-006 | Disable overlap constraint rejected | Planned; execute at relevant implementation phase |
| AR-T-007 | AR-F-007 | Soft score does not allow hard conflict | Planned; execute at relevant implementation phase |
| AR-T-008 | AR-F-008 | Unauthorized higher limit rejected | Planned; execute at relevant implementation phase |
| AR-T-009 | AR-F-009 | Zero/negative invalid | Planned; execute at relevant implementation phase |
| AR-T-010 | AR-F-010 | Stale source detected | Planned; execute at relevant implementation phase |
| AR-T-011 | AR-F-011 | Two fixed slots same teacher overlap -> blocked | Planned; execute at relevant implementation phase |
| AR-T-012 | AR-F-012 | Master changes do not mutate stored snapshot | Planned; execute at relevant implementation phase |
| AR-T-013 | AR-F-013 | Same operation returns same job | Planned; execute at relevant implementation phase |
| AR-T-014 | AR-F-014 | Timeout not labeled infeasible | Planned; execute at relevant implementation phase |
| AR-T-015 | AR-F-015 | Completed job cannot be rewritten canceled | Planned; execute at relevant implementation phase |
| AR-T-016 | AR-F-016 | Invalid candidate yields failure/issue, no draft apply | Planned; execute at relevant implementation phase |
| AR-T-017 | AR-F-017 | Locked slot difference highlighted as invalid | Planned; execute at relevant implementation phase |
| AR-T-018 | AR-F-018 | Repeated apply yields one draft | Planned; execute at relevant implementation phase |
| AR-T-019 | AR-F-019 | Partial generation cannot move locked class | Planned; execute at relevant implementation phase |
| AR-T-020 | AR-F-020 | Manual hard conflict rejected | Planned; execute at relevant implementation phase |
| AR-T-021 | AR-F-021 | Timeout output reports unresolved, not infeasible | Planned; execute at relevant implementation phase |
| AR-T-022 | AR-F-022 | Unscoped teacher details masked | Planned; execute at relevant implementation phase |
| AR-T-023 | AR-F-023 | Loads count distinct actual slots | Planned; execute at relevant implementation phase |
| AR-T-024 | AR-F-024 | Denied export logged | Planned; execute at relevant implementation phase |
| AR-T-025 | AR-F-025 | Leave after job creation triggers revalidation | Planned; execute at relevant implementation phase |
| AR-T-026 | AR-F-026 | No direct publish action in M15 | Planned; execute at relevant implementation phase |
| AR-T-027 | R-01 | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. | Planned |
| AR-T-028 | R-02 | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. | Planned |
| AR-T-029 | R-03 | Known feasible fixture passes; deliberately inconsistent locks block; timeout with no feasible candidate reports unresolved. | Planned |
| AR-T-030 | R-04 | Stale source or altered lock rejects import; source draft unchanged on failure. | Planned |
| AR-T-031 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| AR-T-032 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| AR-T-033 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| AR-T-034 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| AR-T-035 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| AR-T-036 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| AR-T-037 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| AR-T-038 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

