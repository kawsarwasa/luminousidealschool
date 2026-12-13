# M14-01 — Function List | Manual Class Routine

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M14 owns routine version, period snapshot, slot and exception mutation. M15 produces proposals using this same service. No attendance, no silent publication, no separate automatic routine table.

**Dependencies:** M04,M05,M07,M09,M12; consumers M01/M03/M15/M25/M26; M20 future dependency.

**Master database baseline (logical; not migration):** routine_versions, routine_periods, routine_slots, routine_exceptions.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MR-F-001 | MR-P-01 | List routine versions | read | academic year; state; effective date | version and status list | M05 scope filters both count and rows | Unauthorized section cannot see routine rows or counts |
| MR-F-002 | MR-P-01 | Create routine draft | create | name; year; effective from/to; authorized scope | draft UUID and revision | Validate date range within M04 year; no active publication created | End before start rejected |
| MR-F-003 | MR-P-01 | Clone version | clone | source version; target effective date; new name/version | new draft; source lineage | Source immutable; copy eligible snapshot only; revalidate target | Source grid unchanged; stale academic context reported |
| MR-F-004 | MR-P-01 | Inspect version history | read_history | version/series ID | versions and effective boundaries | Historical versions are not replaced | Earlier date returns exact historical version |
| MR-F-005 | MR-P-01 | Archive unused draft | archive | draft ID; reason; expected revision | archived draft receipt | Protect reviewed/published/referenced records | Referenced draft cannot disappear |
| MR-F-006 | MR-P-02 | Resolve calendar context | read | year; shift; weekday | working day/break availability | M04 owns calendar, Mon=0..Sun=6; unknown blocked | ISO 1 mapped to stored 0 at boundary |
| MR-F-007 | MR-P-02 | Build period snapshot | configure | draft version; approved configuration refs | version periods/time/type | No invented period length; nonoverlap and shift containment | Invalid period overlap rejected |
| MR-F-008 | MR-P-02 | Inspect nonteaching periods | read | version; shift; day | break/closed reason | No teaching slots in break or nonworking day | Lunch break cannot accept teaching slot |
| MR-F-009 | MR-P-03 | Load editable weekly grid | read | version; class section | slots; current revision; allowed operations | Exact academic tuple from M12; no wildcard group | Cross-group subject not selectable |
| MR-F-010 | MR-P-03 | Add slot | create_slot | section; period; subject; teacher; room | draft slot or issue | Effective assignment, availability, no leave, hard constraints | Ineligible teacher rejected |
| MR-F-011 | MR-P-03 | Move slot | move_slot | slot; target period; revision | updated draft or conflict | Validate old/new contexts and locked flag | Locked slot move rejected |
| MR-F-012 | MR-P-03 | Replace slot resources | edit_slot | slot; teacher/subject/room; revision | revalidated draft slot | No unscoped teacher or inactive room | Archived room rejected |
| MR-F-013 | MR-P-03 | Remove draft slot | remove_slot | slot; reason; revision | removed slot receipt | Unreviewed editable version only; no published deletes | Published slot cannot be removed |
| MR-F-014 | MR-P-03 | Set lock flag | lock_slot | slot; lock state; reason; revision | lock state | Permission and audit; fixed slots preserved by M15 | Unauthorized unlock denied |
| MR-F-015 | MR-P-03 | Copy selected draft slots | copy_slots | source slots; target scope; revision | preview and applied draft changes | Revalidate each target; no silent conflict skipping | Conflict in selected batch prevents atomic apply |
| MR-F-016 | MR-P-04 | Check all time overlaps | validate | version; applicable effective interval | teacher/class/room conflicts | Half-open time intervals, cross-shift actual overlap, not only period ID | 09:00–10:00 vs 09:45–10:15 conflicts |
| MR-F-017 | MR-P-04 | Check assignment and leave | validate | slot; effective date/day | eligible or explicit unavailable | M07 B-04/B-05 and M09 approval; missing source is not clear | Unknown availability blocks readiness |
| MR-F-018 | MR-P-04 | Calculate teaching workload | read | teacher; week/date; version | distinct slots by day/week | Include effective approved substitution, no double count | Replacement teacher gains slot only for applicable day |
| MR-F-019 | MR-P-04 | Validate weekly subject requirements | validate | section; subject; requirement version | scheduled vs required; deficit | AC-D05 NULL unknown != 0; no silent relaxation | Unknown periods blocks completeness |
| MR-F-020 | MR-P-04 | Review master-change impact | read | changed dependency; version/date | affected future slots | Re-read current eligibility; published history unchanged | Approved leave flags affected class, no rewrite |
| MR-F-021 | MR-P-05 | Submit routine for review | submit | draft revision; scope; validation fingerprint | review record | Hard issues block submission; review bound to exact revision | Draft edited after submit invalidates review |
| MR-F-022 | MR-P-05 | Return or approve review | review | review ID; decision; reason | approval/return record | M05 scoped authority, no default self approval | Stale fingerprint cannot approve |
| MR-F-023 | MR-P-05 | Publish approved version | publish | approved revision; effective range; operation ID | publication receipt/current projection | Serialize overlapping scope; revalidate dependencies; immutable published grid | Concurrent overlapping publish cannot both succeed |
| MR-F-024 | MR-P-06 | Propose dated substitution | create_exception | slot; date; replacement; reason | draft exception | Exact occurrence and eligible replacement; no base slot mutation | Replacement on non-occurring date rejected |
| MR-F-025 | MR-P-06 | Review substitution | review_exception | exception; revision; decision | decision evidence | Revalidate cross-room/teacher conflicts and workload | Teacher already scheduled denied |
| MR-F-026 | MR-P-06 | Apply approved exception | apply_exception | approved exception; operation ID | effective dated overlay | One effective exception per slot/date; retry idempotent | Same apply twice creates one effective overlay |
| MR-F-027 | MR-P-07 | View effective routine | read_published | date; class/teacher/room/shift | approved slots and applicable exception | Unpublished versions invisible to public/portal | Future version not returned before effective date |
| MR-F-028 | MR-P-07 | Export routine PDF/print | export | authorized view; exact version/date; format | version-pinned artifact | Private scope enforced; original design and Bengali text | PDF corresponds to exact approved view |
| MR-F-029 | MR-P-07 | Read workload/conflict report | report | version; teacher/section; status | counts and authorized details | Draft issues distinct from published effective workload | Unavailable source not shown as zero |

Total: 29 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
