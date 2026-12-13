# M14-06 — Business Rules | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| MR-BR-001 | MR-F-001 | M05 scope filters both count and rows | Unauthorized section cannot see routine rows or counts |
| MR-BR-002 | MR-F-002 | Validate date range within M04 year; no active publication created | End before start rejected |
| MR-BR-003 | MR-F-003 | Source immutable; copy eligible snapshot only; revalidate target | Source grid unchanged; stale academic context reported |
| MR-BR-004 | MR-F-004 | Historical versions are not replaced | Earlier date returns exact historical version |
| MR-BR-005 | MR-F-005 | Protect reviewed/published/referenced records | Referenced draft cannot disappear |
| MR-BR-006 | MR-F-006 | M04 owns calendar, Mon=0..Sun=6; unknown blocked | ISO 1 mapped to stored 0 at boundary |
| MR-BR-007 | MR-F-007 | No invented period length; nonoverlap and shift containment | Invalid period overlap rejected |
| MR-BR-008 | MR-F-008 | No teaching slots in break or nonworking day | Lunch break cannot accept teaching slot |
| MR-BR-009 | MR-F-009 | Exact academic tuple from M12; no wildcard group | Cross-group subject not selectable |
| MR-BR-010 | MR-F-010 | Effective assignment, availability, no leave, hard constraints | Ineligible teacher rejected |
| MR-BR-011 | MR-F-011 | Validate old/new contexts and locked flag | Locked slot move rejected |
| MR-BR-012 | MR-F-012 | No unscoped teacher or inactive room | Archived room rejected |
| MR-BR-013 | MR-F-013 | Unreviewed editable version only; no published deletes | Published slot cannot be removed |
| MR-BR-014 | MR-F-014 | Permission and audit; fixed slots preserved by M15 | Unauthorized unlock denied |
| MR-BR-015 | MR-F-015 | Revalidate each target; no silent conflict skipping | Conflict in selected batch prevents atomic apply |
| MR-BR-016 | MR-F-016 | Half-open time intervals, cross-shift actual overlap, not only period ID | 09:00–10:00 vs 09:45–10:15 conflicts |
| MR-BR-017 | MR-F-017 | M07 B-04/B-05 and M09 approval; missing source is not clear | Unknown availability blocks readiness |
| MR-BR-018 | MR-F-018 | Include effective approved substitution, no double count | Replacement teacher gains slot only for applicable day |
| MR-BR-019 | MR-F-019 | AC-D05 NULL unknown != 0; no silent relaxation | Unknown periods blocks completeness |
| MR-BR-020 | MR-F-020 | Re-read current eligibility; published history unchanged | Approved leave flags affected class, no rewrite |
| MR-BR-021 | MR-F-021 | Hard issues block submission; review bound to exact revision | Draft edited after submit invalidates review |
| MR-BR-022 | MR-F-022 | M05 scoped authority, no default self approval | Stale fingerprint cannot approve |
| MR-BR-023 | MR-F-023 | Serialize overlapping scope; revalidate dependencies; immutable published grid | Concurrent overlapping publish cannot both succeed |
| MR-BR-024 | MR-F-024 | Exact occurrence and eligible replacement; no base slot mutation | Replacement on non-occurring date rejected |
| MR-BR-025 | MR-F-025 | Revalidate cross-room/teacher conflicts and workload | Teacher already scheduled denied |
| MR-BR-026 | MR-F-026 | One effective exception per slot/date; retry idempotent | Same apply twice creates one effective overlay |
| MR-BR-027 | MR-F-027 | Unpublished versions invisible to public/portal | Future version not returned before effective date |
| MR-BR-028 | MR-F-028 | Private scope enforced; original design and Bengali text | PDF corresponds to exact approved view |
| MR-BR-029 | MR-F-029 | Draft issues distinct from published effective workload | Unavailable source not shown as zero |
| MR-BR-030 | R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. |
| MR-BR-031 | R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. |
| MR-BR-032 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| MR-BR-033 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| MR-BR-034 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| MR-BR-035 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| MR-BR-036 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| MR-BR-037 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| MR-BR-038 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| MR-BR-039 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| R-01 | Use exact M12 class_section IDs as coverage, one active published occurrence per section/date/time. Effective ranges inclusive dates; intervals [start,end), Asia/Dhaka school date, weekday Mon=0. Copy approved M04 periods into version and retain source revision; no inferred times. Serialize publication at school/year then affected scope/resource IDs in stable order; compare intersecting effective ranges and real times across shifts. No overwrite of old version; supersession requires explicit boundary and no retroactive rewrite. | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. | Coverage/version supersession schema and exclusion mechanism design in 00.06/Phase07; no invented physical constraint. |
| R-02 | Every applicable class_subject has explicit weekly_periods; NULL blocks readiness; zero is explicit, not missing. Count base weekly teaching slots (not breaks); evaluate approved holiday and dated leave against occurrences separately; do not shrink target automatically. Proposed dated replacement only, exact occurrence on working nonholiday date, assigned/available teacher within workload and no collision; same-slot/date one effective overlay. Approval and apply separate with audit. | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. | School holiday makeup and exceptional substitution eligibility require explicit future policy; no bypass by default. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| MR-T-001 | MR-F-001 | Unauthorized section cannot see routine rows or counts | Planned; execute at relevant implementation phase |
| MR-T-002 | MR-F-002 | End before start rejected | Planned; execute at relevant implementation phase |
| MR-T-003 | MR-F-003 | Source grid unchanged; stale academic context reported | Planned; execute at relevant implementation phase |
| MR-T-004 | MR-F-004 | Earlier date returns exact historical version | Planned; execute at relevant implementation phase |
| MR-T-005 | MR-F-005 | Referenced draft cannot disappear | Planned; execute at relevant implementation phase |
| MR-T-006 | MR-F-006 | ISO 1 mapped to stored 0 at boundary | Planned; execute at relevant implementation phase |
| MR-T-007 | MR-F-007 | Invalid period overlap rejected | Planned; execute at relevant implementation phase |
| MR-T-008 | MR-F-008 | Lunch break cannot accept teaching slot | Planned; execute at relevant implementation phase |
| MR-T-009 | MR-F-009 | Cross-group subject not selectable | Planned; execute at relevant implementation phase |
| MR-T-010 | MR-F-010 | Ineligible teacher rejected | Planned; execute at relevant implementation phase |
| MR-T-011 | MR-F-011 | Locked slot move rejected | Planned; execute at relevant implementation phase |
| MR-T-012 | MR-F-012 | Archived room rejected | Planned; execute at relevant implementation phase |
| MR-T-013 | MR-F-013 | Published slot cannot be removed | Planned; execute at relevant implementation phase |
| MR-T-014 | MR-F-014 | Unauthorized unlock denied | Planned; execute at relevant implementation phase |
| MR-T-015 | MR-F-015 | Conflict in selected batch prevents atomic apply | Planned; execute at relevant implementation phase |
| MR-T-016 | MR-F-016 | 09:00–10:00 vs 09:45–10:15 conflicts | Planned; execute at relevant implementation phase |
| MR-T-017 | MR-F-017 | Unknown availability blocks readiness | Planned; execute at relevant implementation phase |
| MR-T-018 | MR-F-018 | Replacement teacher gains slot only for applicable day | Planned; execute at relevant implementation phase |
| MR-T-019 | MR-F-019 | Unknown periods blocks completeness | Planned; execute at relevant implementation phase |
| MR-T-020 | MR-F-020 | Approved leave flags affected class, no rewrite | Planned; execute at relevant implementation phase |
| MR-T-021 | MR-F-021 | Draft edited after submit invalidates review | Planned; execute at relevant implementation phase |
| MR-T-022 | MR-F-022 | Stale fingerprint cannot approve | Planned; execute at relevant implementation phase |
| MR-T-023 | MR-F-023 | Concurrent overlapping publish cannot both succeed | Planned; execute at relevant implementation phase |
| MR-T-024 | MR-F-024 | Replacement on non-occurring date rejected | Planned; execute at relevant implementation phase |
| MR-T-025 | MR-F-025 | Teacher already scheduled denied | Planned; execute at relevant implementation phase |
| MR-T-026 | MR-F-026 | Same apply twice creates one effective overlay | Planned; execute at relevant implementation phase |
| MR-T-027 | MR-F-027 | Future version not returned before effective date | Planned; execute at relevant implementation phase |
| MR-T-028 | MR-F-028 | PDF corresponds to exact approved view | Planned; execute at relevant implementation phase |
| MR-T-029 | MR-F-029 | Unavailable source not shown as zero | Planned; execute at relevant implementation phase |
| MR-T-030 | R-01 | 09:00–10:00 and 10:00–11:00 do not collide; 09:45–10:15 collides. Concurrent conflicting publications allow one. | Planned |
| MR-T-031 | R-02 | 3 required vs 2 scheduled blocks; holiday leaves base grid intact; repeat apply yields one overlay. | Planned |
| MR-T-032 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| MR-T-033 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| MR-T-034 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| MR-T-035 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| MR-T-036 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| MR-T-037 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| MR-T-038 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| MR-T-039 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

