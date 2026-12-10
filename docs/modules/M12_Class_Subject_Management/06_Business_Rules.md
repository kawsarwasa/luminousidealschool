# M12-06 — Business Rules | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Lifecycle
Independent master active/inactive flag (guarded transitions), yearly class-section status active/archive candidate, class-subject archive status proposal. No hard delete of referenced records. Read historical inactive record by existing stable ID; new combination validation requires applicable active source. Annual mapping preview → validated → applied or conflict; preview is not a database update. M07 assignment lifecycle remains authoritative; no duplicate status master. Exact archive/current versus future-effective policy remains AC-D02/04.

## Business rules and concrete acceptance fixtures
| Rule ID | Source/decision | Rule | Fixture | Expected |
| --- | --- | --- | --- | --- |
| AC-BR-001 | AC-D01 | Class level order unique within school; optional code unique when present | Duplicate level or code | Reject; no second row |
| AC-BR-002 | AC-D01 | BN name required, English name nullable per master DB pending reconciliation | Blank Bengali name | Reject; no invented translation |
| AC-BR-003 | AC-D01 | Master identifiers remain stable; historical issued labels preserved | Rename referenced class | Existing issued snapshot unchanged |
| AC-BR-004 | AC-D02 | Shift end strictly after start; no overnight implicit shift | Start 15:00 end 09:00 | Reject |
| AC-BR-005 | AC-D02 | Section/group/shift names normalized for scoped uniqueness | Whitespace or case equivalent duplicate | Reject according approved collation policy |
| AC-BR-006 | AC-D02 | Archive referenced master instead of delete; block unsafe current dependencies | Subject in approved exam | Archive only if policy permits safe new-use disable; no hard delete |
| AC-BR-007 | AC-D03 | Academic tuple includes year/class/section/shift/medium/group; NULLS NOT DISTINCT | Two rows with same null dimensions | Only one allowed |
| AC-BR-008 | AC-D03 | NULL section/shift only explicit approved applicability; not wildcard | Blank shift for shift-required class | Reject |
| AC-BR-009 | AC-D03 | Group resolution explicit; general group NULL inheritance not presumed | Group G and generic subject duplicate with conflicting type | Block ambiguous configuration; choose owner-approved explicit policy |
| AC-BR-010 | AC-D03 | Medium valid enabled for new records | Disabled M04 medium selected | Reject new; historical label readable |
| AC-BR-011 | AC-D03 | Cross-school/year refs denied | Same class UUID in another school | Reject |
| AC-BR-012 | AC-D04 | Structural academic changes on referenced combinations cannot overwrite history | Change class/medium after student enrolled | Reject direct remap; use approved new mapping/correction path |
| AC-BR-013 | AC-D04 | Status/archive impact read includes enrollment, holds, teacher assignment, routine/exam dependencies | Guard source unavailable | Fail closed, not clear |
| AC-BR-014 | AC-D04 | Capacity reduction rechecks current effective occupancy and live holds under shared lock | O35 R8 new C42 | Reject; minimum current guard43 |
| AC-BR-015 | AC-D04 | Zero capacity explicit allowed only when no O/R and other dependencies permit | C=0 O=0 R=0 | Allowed after dependency/authorization check |
| AC-BR-016 | B-14 | Physical vacancy max(0,C−O) separate from reservation-aware and quota | C50 O35 R8 | 15 and 7, not relabeled |
| AC-BR-017 | B-11 | Physical capacity mutations coordinate sections in sorted order; never acquire application after section | M12 capacity update concurrent M10 conversion | Recheck actual counts; no oversubscription/deadlock fixture planned |
| AC-BR-018 | B-11 | Quota owned by M10; class-section capacity change does not edit session limit | Change C to 45, quota S20 | Quota unchanged; effective capacity recalculated |
| AC-BR-019 | AC-D05 | Class-subject unique per year/class/medium/group/subject including NULL | Duplicate subject tuple | Reject |
| AC-BR-020 | AC-D05 | Subject type from approved applicable policy | Unrecognized type | Reject; no guessed option |
| AC-BR-021 | AC-D05 | Weekly periods NULL unknown, 0 explicit, negative rejected | NULL/0/−1 input | Unknown/zero/reject respectively |
| AC-BR-022 | AC-D05 | Weekly period edits do not publish or regenerate routines automatically | Edit weekly requirement with published routine | Emit safe dependency notification; existing published unchanged |
| AC-BR-023 | AC-D05 | Optional subject validation returns exact compatible class-subject ID | Student selects out-of-medium subject | Reject via canonical service |
| AC-BR-024 | B-04 | M07 owns canonical assignment writes from M12 | User submits direct M12 teacher assignment | Delegate M07; no second writer |
| AC-BR-025 | B-04 | Assignment actual exact pair, not independent class and subject sets | VI-A Maths plus IX-B Physics | VI-A Physics not granted |
| AC-BR-026 | B-04 | Multiple co-teachers allowed for distinct approved teachers; same pair/teacher overlapping prohibited | Two co-teachers plus overlapping duplicate | Two valid; duplicate rejected |
| AC-BR-027 | B-04 | One effective class teacher per section, not automatic marks permission | Second overlap | Reject; no grant escalation |
| AC-BR-028 | B-05 | No availability row or missing limit means unknown; M07 owns eligibility | No workload policy | Do not assert routine candidate eligible |
| AC-BR-029 | AC-D06 | Room capacity distinct from class-section capacity | Room capacity 30, section capacity 40 | No silent update of section |
| AC-BR-030 | AC-D06 | Room archive/reduction checks current published routine and exam/seat dependencies | Room in approved exam layout | Block unsafe reduction; preserve published state |
| AC-BR-031 | AC-D07 | Annual mapping source/target different, target writable | Same year | Reject |
| AC-BR-032 | AC-D07 | Preview never writes; apply requires same fingerprint and current refs | Target changed since preview | Conflict; re-preview |
| AC-BR-033 | AC-D07 | Existing target combination not overwritten; duplicate retry returns result | Apply same operation twice | One set of created rows |
| AC-BR-034 | AC-D07 | No automatic teacher assignment, student enrollment, promotion or routine copy | Annual mapping apply | Only intended M12 combination rows created |
| AC-BR-035 | B-16 | Grant/scope rechecked inside mutation and export | Revoked authorization while modal open | Denied; no write |
| AC-BR-036 | B-16 | Outbox after committed source change, no duplicate event side effect | Injected rollback or retry | No success event on rollback; idempotent consumer |
| AC-BR-037 | B-16 | Historical query not silently filtered by currently disabled reference | Read past class after archive | Authorized past record still resolves |
| AC-BR-038 | B-16 | Unknown source differs from zero in readiness/capacity/weekly metrics | M06 unavailable | N/A with safe explanation, not 0 |

## Decision register — proposed only
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| AC-D01 | Master names and normalization | Follow master DB nullable English name; Bengali required. Preserve existing IDs. Normalize trim and approved case handling, no invented official class code | Master SRS wording BN/EN required ambiguous vs DB nullable | Owner confirm, collation and legacy cleanup STEP00.06 |
| AC-D02 | Master/dimension lifecycle | Use guarded archive/reactivate, no referenced deletion; structural edits protected by dependency read and audit | History and original approved M04/M06 policy | Exact archive states and change permission STEP00.07 |
| AC-D03 | Nullable academic dimensions and group applicability | Section/shift nullable only when institution explicitly declares not applicable; NULL group means ungrouped; no generic-to-group inheritance until explicitly approved. Ambiguous combination blocked | Master SRS section/shift R vs DB nullable; M06 historical context | Owner confirm applicability and general/group subject mapping before implementation |
| AC-D04 | Capacity guard and structural corrections | Reject capacity below current occupancy + all live holds; use B-11 lock order and B-14 separate metrics. Referenced combinations not edited in place for identity changes | M06/M10 dependencies | Exact future effective capacity/version model STEP00.06 |
| AC-D05 | Subject type/weekly requirements | School-approved type vocabulary, explicit period value or unknown; no implied eligibility or routine publication | M14/M15 consume requirements | School policy and period bounds later; solver distribution separately approved |
| AC-D06 | Room capacity and dependency | Room capacity separate from class capacity; published routine/exam/layout refs block unsafe structural change | M14/M20/M24 ownership | Review exact historical room snapshot/room type policy |
| AC-D07 | Annual mapping | Copy only selected valid class-section/class-subject combinations to target year through preview + authorized idempotent apply; existing rows preserved; no teacher/enrollment copy | Master annual mapping scope | Confirm target-year lifecycle, conflict strategy, preview storage STEP00.06 |

## Transaction and failure logic
Mutation: M05 trusted authorization guard where applicable → canonical academic operation/revision → lock affected sections in sorted order → quota rows only if required, sorted → dependent/child rows. Capacity reduction reads effective M06 occupancy and all M10 live holds under shared section lock, not outside the transaction. Never obtain application/identity locks after section; if a change needs to alter a hold/application, use M10 coordinated workflow starting with application. Validate references and uniqueness, write source record + audit + outbox atomically; no automatic cascading changes. Annual mapping: preview read-only with exact source/target IDs and fingerprints; apply under target scope/tuple locks, revalidate all selected rows, preserve pre-existing rows, write actual outcome receipt once; conflicts require a fresh preview. M07 assignments always delegate service; do not acquire locks in an incompatible nested order. Exact lock graph/deadlock/retry tests Phase01/03/04/05.

## Rule test register
| Test ID | Rule ID | Fixture | Expected | Execution status |
| --- | --- | --- | --- | --- |
| AC-T-001 | AC-BR-001 | Duplicate level or code | Reject; no second row | Planned; not executed |
| AC-T-002 | AC-BR-002 | Blank Bengali name | Reject; no invented translation | Planned; not executed |
| AC-T-003 | AC-BR-003 | Rename referenced class | Existing issued snapshot unchanged | Planned; not executed |
| AC-T-004 | AC-BR-004 | Start 15:00 end 09:00 | Reject | Planned; not executed |
| AC-T-005 | AC-BR-005 | Whitespace or case equivalent duplicate | Reject according approved collation policy | Planned; not executed |
| AC-T-006 | AC-BR-006 | Subject in approved exam | Archive only if policy permits safe new-use disable; no hard delete | Planned; not executed |
| AC-T-007 | AC-BR-007 | Two rows with same null dimensions | Only one allowed | Planned; not executed |
| AC-T-008 | AC-BR-008 | Blank shift for shift-required class | Reject | Planned; not executed |
| AC-T-009 | AC-BR-009 | Group G and generic subject duplicate with conflicting type | Block ambiguous configuration; choose owner-approved explicit policy | Planned; not executed |
| AC-T-010 | AC-BR-010 | Disabled M04 medium selected | Reject new; historical label readable | Planned; not executed |
| AC-T-011 | AC-BR-011 | Same class UUID in another school | Reject | Planned; not executed |
| AC-T-012 | AC-BR-012 | Change class/medium after student enrolled | Reject direct remap; use approved new mapping/correction path | Planned; not executed |
| AC-T-013 | AC-BR-013 | Guard source unavailable | Fail closed, not clear | Planned; not executed |
| AC-T-014 | AC-BR-014 | O35 R8 new C42 | Reject; minimum current guard43 | Planned; not executed |
| AC-T-015 | AC-BR-015 | C=0 O=0 R=0 | Allowed after dependency/authorization check | Planned; not executed |
| AC-T-016 | AC-BR-016 | C50 O35 R8 | 15 and 7, not relabeled | Planned; not executed |
| AC-T-017 | AC-BR-017 | M12 capacity update concurrent M10 conversion | Recheck actual counts; no oversubscription/deadlock fixture planned | Planned; not executed |
| AC-T-018 | AC-BR-018 | Change C to 45, quota S20 | Quota unchanged; effective capacity recalculated | Planned; not executed |
| AC-T-019 | AC-BR-019 | Duplicate subject tuple | Reject | Planned; not executed |
| AC-T-020 | AC-BR-020 | Unrecognized type | Reject; no guessed option | Planned; not executed |
| AC-T-021 | AC-BR-021 | NULL/0/−1 input | Unknown/zero/reject respectively | Planned; not executed |
| AC-T-022 | AC-BR-022 | Edit weekly requirement with published routine | Emit safe dependency notification; existing published unchanged | Planned; not executed |
| AC-T-023 | AC-BR-023 | Student selects out-of-medium subject | Reject via canonical service | Planned; not executed |
| AC-T-024 | AC-BR-024 | User submits direct M12 teacher assignment | Delegate M07; no second writer | Planned; not executed |
| AC-T-025 | AC-BR-025 | VI-A Maths plus IX-B Physics | VI-A Physics not granted | Planned; not executed |
| AC-T-026 | AC-BR-026 | Two co-teachers plus overlapping duplicate | Two valid; duplicate rejected | Planned; not executed |
| AC-T-027 | AC-BR-027 | Second overlap | Reject; no grant escalation | Planned; not executed |
| AC-T-028 | AC-BR-028 | No workload policy | Do not assert routine candidate eligible | Planned; not executed |
| AC-T-029 | AC-BR-029 | Room capacity 30, section capacity 40 | No silent update of section | Planned; not executed |
| AC-T-030 | AC-BR-030 | Room in approved exam layout | Block unsafe reduction; preserve published state | Planned; not executed |
| AC-T-031 | AC-BR-031 | Same year | Reject | Planned; not executed |
| AC-T-032 | AC-BR-032 | Target changed since preview | Conflict; re-preview | Planned; not executed |
| AC-T-033 | AC-BR-033 | Apply same operation twice | One set of created rows | Planned; not executed |
| AC-T-034 | AC-BR-034 | Annual mapping apply | Only intended M12 combination rows created | Planned; not executed |
| AC-T-035 | AC-BR-035 | Revoked authorization while modal open | Denied; no write | Planned; not executed |
| AC-T-036 | AC-BR-036 | Injected rollback or retry | No success event on rollback; idempotent consumer | Planned; not executed |
| AC-T-037 | AC-BR-037 | Read past class after archive | Authorized past record still resolves | Planned; not executed |
| AC-T-038 | AC-BR-038 | M06 unavailable | N/A with safe explanation, not 0 | Planned; not executed |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 decision enforcement and edge-case fixtures (proposed)

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| AC-D01 | Names and codes | Use exact Master lengths/nullable fields, Bengali name required; English optional until institution chooses otherwise. Trim input; preserve stable IDs and old issued labels. Case/Unicode collation must be fixed before unique-index migration. | AC-F-003/004/010/011 | Missing Bengali name rejected; empty English stored NULL; duplicate school level/code rejected; unrelated school unaffected. |
| AC-D02 | Archive/reactivate | Guard lifecycle under current M05 permission; dependency preview is advisory, recheck on commit. Archive disables new use, does not delete historical FK. Do not allow archive while an active mandatory dependency would become invalid. Reactivation revalidates uniqueness/context. | AC-F-005/006/007/008/009/012/016/022/025 | Published history remains readable after allowed archive; live dependency prevents unsafe archive. Unknown dependency is not zero. |
| AC-D03 | Exact academic context | Resolve year/class/medium/section/shift/group explicitly. NULL only approved not-applicable; generic NULL group is not wildcard. No implicit inheritance or fallback between group contexts. Use null-safe uniqueness. | AC-F-013/018/021 | Two identical null tuples conflict; group G cannot consume NULL-group subject without approved applicability. Missing policy blocks new placement. |
| AC-D04 | Capacity and structural changes | C from M12, O from M06, R from M10. Under B-16 locks re-read authoritative sources; reject Cnew below O+live R. Keep historical combination stable; identity change needs new valid tuple or explicit authorized unreferenced correction. | AC-F-014/015/016/017 | O35 R8 Cnew42 rejected, Cnew43 allowed if no other dependency. Missing O/R => SOURCE_UNAVAILABLE; no mutation. |
| AC-D05 | Weekly periods / subject type | School-approved type vocabulary required, weekly periods NULL=unknown distinct from 0=explicit zero. Revalidate exact group/medium and effective year; M14/M15 consumes requirement but no automatic scheduling/publishing. | AC-F-018/019/020/021/022 | Unknown periods blocks automatic routine readiness; zero is not unknown. Archived subject cannot be new optional choice. |
| AC-D06 | Room capacity | Room cap is independent of section cap. Recheck current published routine/exam/layout dependencies before edit/archive; immutable historical references remain. No automatic reseating or routine republish. | AC-F-023/024/025 | Room cap 30 cannot imply class cap 30; current exam layout with 40 seats blocks unsafe reduction. |
| AC-D07 | Annual mapping | Preview selected source IDs and target tuple conflicts; explicit target year and selection; apply atomic with target lock, revision/fingerprint and operation receipt; no enrollment, teacher assignment or curriculum copy. | AC-F-030/031/032 | Same operation replay returns original result; stale target conflict rolls back; source year unchanged. |
