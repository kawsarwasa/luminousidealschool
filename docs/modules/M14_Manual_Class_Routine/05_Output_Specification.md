# M14-05 — Output Specification | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Output register
Every output is scoped to actor and exact source/version. Server generates derived values; unknown differs from zero. Read views must not allocate records. Exports check current permission, approved state, version and private artifact scope.

| Output ID | Function | Page | Result/columns | Source and enforcement |
| --- | --- | --- | --- | --- |
| MR-OUT-001 | MR-F-001 | MR-P-01 | version and status list | M05 scope filters both count and rows |
| MR-OUT-002 | MR-F-002 | MR-P-01 | draft UUID and revision | Validate date range within M04 year; no active publication created |
| MR-OUT-003 | MR-F-003 | MR-P-01 | new draft; source lineage | Source immutable; copy eligible snapshot only; revalidate target |
| MR-OUT-004 | MR-F-004 | MR-P-01 | versions and effective boundaries | Historical versions are not replaced |
| MR-OUT-005 | MR-F-005 | MR-P-01 | archived draft receipt | Protect reviewed/published/referenced records |
| MR-OUT-006 | MR-F-006 | MR-P-02 | working day/break availability | M04 owns calendar, Mon=0..Sun=6; unknown blocked |
| MR-OUT-007 | MR-F-007 | MR-P-02 | version periods/time/type | No invented period length; nonoverlap and shift containment |
| MR-OUT-008 | MR-F-008 | MR-P-02 | break/closed reason | No teaching slots in break or nonworking day |
| MR-OUT-009 | MR-F-009 | MR-P-03 | slots; current revision; allowed operations | Exact academic tuple from M12; no wildcard group |
| MR-OUT-010 | MR-F-010 | MR-P-03 | draft slot or issue | Effective assignment, availability, no leave, hard constraints |
| MR-OUT-011 | MR-F-011 | MR-P-03 | updated draft or conflict | Validate old/new contexts and locked flag |
| MR-OUT-012 | MR-F-012 | MR-P-03 | revalidated draft slot | No unscoped teacher or inactive room |
| MR-OUT-013 | MR-F-013 | MR-P-03 | removed slot receipt | Unreviewed editable version only; no published deletes |
| MR-OUT-014 | MR-F-014 | MR-P-03 | lock state | Permission and audit; fixed slots preserved by M15 |
| MR-OUT-015 | MR-F-015 | MR-P-03 | preview and applied draft changes | Revalidate each target; no silent conflict skipping |
| MR-OUT-016 | MR-F-016 | MR-P-04 | teacher/class/room conflicts | Half-open time intervals, cross-shift actual overlap, not only period ID |
| MR-OUT-017 | MR-F-017 | MR-P-04 | eligible or explicit unavailable | M07 B-04/B-05 and M09 approval; missing source is not clear |
| MR-OUT-018 | MR-F-018 | MR-P-04 | distinct slots by day/week | Include effective approved substitution, no double count |
| MR-OUT-019 | MR-F-019 | MR-P-04 | scheduled vs required; deficit | AC-D05 NULL unknown != 0; no silent relaxation |
| MR-OUT-020 | MR-F-020 | MR-P-04 | affected future slots | Re-read current eligibility; published history unchanged |
| MR-OUT-021 | MR-F-021 | MR-P-05 | review record | Hard issues block submission; review bound to exact revision |
| MR-OUT-022 | MR-F-022 | MR-P-05 | approval/return record | M05 scoped authority, no default self approval |
| MR-OUT-023 | MR-F-023 | MR-P-05 | publication receipt/current projection | Serialize overlapping scope; revalidate dependencies; immutable published grid |
| MR-OUT-024 | MR-F-024 | MR-P-06 | draft exception | Exact occurrence and eligible replacement; no base slot mutation |
| MR-OUT-025 | MR-F-025 | MR-P-06 | decision evidence | Revalidate cross-room/teacher conflicts and workload |
| MR-OUT-026 | MR-F-026 | MR-P-06 | effective dated overlay | One effective exception per slot/date; retry idempotent |
| MR-OUT-027 | MR-F-027 | MR-P-07 | approved slots and applicable exception | Unpublished versions invisible to public/portal |
| MR-OUT-028 | MR-F-028 | MR-P-07 | version-pinned artifact | Private scope enforced; original design and Bengali text |
| MR-OUT-029 | MR-F-029 | MR-P-07 | counts and authorized details | Draft issues distinct from published effective workload |

## Page/report layout
| Page | Primary view | Filters | Actions |
| --- | --- | --- | --- |
| MR-P-01 | Version list and historical/current distinction | Year, version state, effective date, authorized class scope | Create, clone, inspect, archive |
| MR-P-02 | Period time, breaks and working days | Version, shift, weekday, period type | Read configuration, inspect snapshot |
| MR-P-03 | Weekly grid, validation errors, revision | Version, class section, shift, weekday, subject | Add, move, replace, remove, lock slot |
| MR-P-04 | Hard issues, workload and eligibility evidence | Version, teacher, room, class section | Validate, inspect affected slots |
| MR-P-05 | Review fingerprint, effective scope and publication receipt | Version, revision, status | Submit, return, approve, publish |
| MR-P-06 | Effective exception and impact | Date, teacher, class section, status | Create exception, review, approve |
| MR-P-07 | Approved projection, effective version, workload | Date, class, teacher, room, shift | Read, filter, PDF, print |

## Report contract
Header: school name, authorized filters, exact version/effective date, generated timestamp, status and source freshness. Stable sorting with unique ID tie-breaker. Proposed default page size 25 (10/25/50); exports use same filters, exact snapshot and separate permission. Do not represent unavailable results as empty or zero.
