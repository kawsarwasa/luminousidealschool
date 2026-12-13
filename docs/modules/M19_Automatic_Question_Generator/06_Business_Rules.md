# M19-06 — Business Rules | Automatic Question Generator

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| AG-BR-001 | AG-F-001 | M05 class/subject scope | Unscoped blueprint hidden |
| AG-BR-002 | AG-F-002 | M12 applicability; no fake exam row | Wrong class/subject rejected |
| AG-BR-003 | AG-F-003 | Approved immutable; new validation | Original blueprint unchanged |
| AG-BR-004 | AG-F-004 | Human authorized approval, no self approval default | Stale approval denied |
| AG-BR-005 | AG-F-005 | Answer<=printed, exact Decimal totals | Invalid count blocked |
| AG-BR-006 | AG-F-006 | Exact approved curriculum/syllabus hierarchy | Out-of-syllabus chapter rejected |
| AG-BR-007 | AG-F-007 | If percentages used sum100; rounding policy proposed | Total95 rejected |
| AG-BR-008 | AG-F-008 | No invented unequal optional mark policy | Impossible total shown before generation |
| AG-BR-009 | AG-F-009 | M20 owns context; CS-D05 exact link | Unavailable source prevents generation |
| AG-BR-010 | AG-F-010 | M17 approved bank only; no draft/synthetic items | Unapproved version not eligible |
| AG-BR-011 | AG-F-011 | M20/M18 historical source; unknown not empty | Unavailable history prevents claim of exclusion |
| AG-BR-012 | AG-F-012 | Quick necessary checks not proof of global feasibility | Insufficient MCQ count reported |
| AG-BR-013 | AG-F-013 | Policy bound; shuffle only display order not answer identity | Zero set count denied |
| AG-BR-014 | AG-F-014 | Pinned approved version; validate counts/constraints | Lock to out-of-syllabus item rejected |
| AG-BR-015 | AG-F-015 | No implied equivalent difficulty from tags | Missing overlap policy flagged |
| AG-BR-016 | AG-F-016 | Include content revisions; no raw answers in diagnostics/events | Source edit does not mutate job |
| AG-BR-017 | AG-F-017 | Idempotent; no synthetic question generation | Retry returns same job |
| AG-BR-018 | AG-F-018 | Timeout/unknown not infeasible | Timeout labeled unresolved |
| AG-BR-019 | AG-F-019 | No partially approved paper | Completed job not overwritten canceled |
| AG-BR-020 | AG-F-020 | Independent validation; no hard relaxation | Duplicate or marks violation blocks apply |
| AG-BR-021 | AG-F-021 | Same owner service; atomic policy explicit | Replay creates no extra draft |
| AG-BR-022 | AG-F-022 | Preserve fixed items and out-of-scope rows | Locked question remains identical |
| AG-BR-023 | AG-F-023 | Revalidate entire blueprint constraints and paper totals | Replacement that breaks chapter quota rejected |
| AG-BR-024 | AG-F-024 | Correct answer derives from stable identity | Correct option letter changes consistently when shuffled |
| AG-BR-025 | AG-F-025 | Separate answerable/printed counts | Total mismatch flagged |
| AG-BR-026 | AG-F-026 | Do not mislabel timeout as proven shortage | Unknown outcomes show unresolved |
| AG-BR-027 | AG-F-027 | No equivalence guarantee from difficulty labels | Report difference instead of claiming equivalent |
| AG-BR-028 | AG-F-028 | No question answers in ordinary diagnostics | Unauthorized export denied |
| AG-BR-029 | AG-F-029 | Current authority and exact version; no auto remap | Exam syllabus change blocks approval until review |
| AG-BR-030 | AG-F-030 | M18 approval and export only; no separate published paper | No direct publish action |
| AG-BR-031 | Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. |
| AG-BR-032 | P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. |
| AG-BR-033 | P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. |
| AG-BR-034 | P-03 | For percentage-of-question-count profile use largest remainder on printed count per section; floor each exact quota, allocate remaining by descending remainder and fixed easy/medium/hard order on tie. Percentage sum=100; count and marks constraints both enforced if supplied. Topic targets require pinned validated scope in snapshot; no weakening. Default prohibit duplicate question identity within a set. Across sets allow overlap only if explicit approved blueprint policy; absent policy default disallow, shortage reported. No claim of psychometric equivalence. | 7 items at 50/30/20 -> 4/2/1; no valid solution yields documented shortage/unknown distinction. |
| AG-BR-035 | P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. |
| AG-BR-036 | P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. |
| AG-BR-037 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| AG-BR-038 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| AG-BR-039 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| AG-BR-040 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| AG-BR-041 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| AG-BR-042 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| AG-BR-043 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| AG-BR-044 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |
| P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. | M20 contract finalization STEP00.05; no dummy exam rows or M20 implementation now. |
| P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. | Exceptional unequal-mark rule and scheme approval later, not inferred. |
| P-03 | For percentage-of-question-count profile use largest remainder on printed count per section; floor each exact quota, allocate remaining by descending remainder and fixed easy/medium/hard order on tie. Percentage sum=100; count and marks constraints both enforced if supplied. Topic targets require pinned validated scope in snapshot; no weakening. Default prohibit duplicate question identity within a set. Across sets allow overlap only if explicit approved blueprint policy; absent policy default disallow, shortage reported. No claim of psychometric equivalence. | 7 items at 50/30/20 -> 4/2/1; no valid solution yields documented shortage/unknown distinction. | Percentage-of-marks not implied; if required, explicit marks target instead. Persist typed policy/seed in 00.06. |
| P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. | Candidate storage/receipt and job outcome metadata 00.06/Phase10; no partial publication. |
| P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. | Bengali/math/graph visual validation and renderer choice Phase10/16; retention policy in 00.06/00.07. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| AG-T-001 | AG-F-001 | Unscoped blueprint hidden | Planned; execute at relevant implementation phase |
| AG-T-002 | AG-F-002 | Wrong class/subject rejected | Planned; execute at relevant implementation phase |
| AG-T-003 | AG-F-003 | Original blueprint unchanged | Planned; execute at relevant implementation phase |
| AG-T-004 | AG-F-004 | Stale approval denied | Planned; execute at relevant implementation phase |
| AG-T-005 | AG-F-005 | Invalid count blocked | Planned; execute at relevant implementation phase |
| AG-T-006 | AG-F-006 | Out-of-syllabus chapter rejected | Planned; execute at relevant implementation phase |
| AG-T-007 | AG-F-007 | Total95 rejected | Planned; execute at relevant implementation phase |
| AG-T-008 | AG-F-008 | Impossible total shown before generation | Planned; execute at relevant implementation phase |
| AG-T-009 | AG-F-009 | Unavailable source prevents generation | Planned; execute at relevant implementation phase |
| AG-T-010 | AG-F-010 | Unapproved version not eligible | Planned; execute at relevant implementation phase |
| AG-T-011 | AG-F-011 | Unavailable history prevents claim of exclusion | Planned; execute at relevant implementation phase |
| AG-T-012 | AG-F-012 | Insufficient MCQ count reported | Planned; execute at relevant implementation phase |
| AG-T-013 | AG-F-013 | Zero set count denied | Planned; execute at relevant implementation phase |
| AG-T-014 | AG-F-014 | Lock to out-of-syllabus item rejected | Planned; execute at relevant implementation phase |
| AG-T-015 | AG-F-015 | Missing overlap policy flagged | Planned; execute at relevant implementation phase |
| AG-T-016 | AG-F-016 | Source edit does not mutate job | Planned; execute at relevant implementation phase |
| AG-T-017 | AG-F-017 | Retry returns same job | Planned; execute at relevant implementation phase |
| AG-T-018 | AG-F-018 | Timeout labeled unresolved | Planned; execute at relevant implementation phase |
| AG-T-019 | AG-F-019 | Completed job not overwritten canceled | Planned; execute at relevant implementation phase |
| AG-T-020 | AG-F-020 | Duplicate or marks violation blocks apply | Planned; execute at relevant implementation phase |
| AG-T-021 | AG-F-021 | Replay creates no extra draft | Planned; execute at relevant implementation phase |
| AG-T-022 | AG-F-022 | Locked question remains identical | Planned; execute at relevant implementation phase |
| AG-T-023 | AG-F-023 | Replacement that breaks chapter quota rejected | Planned; execute at relevant implementation phase |
| AG-T-024 | AG-F-024 | Correct option letter changes consistently when shuffled | Planned; execute at relevant implementation phase |
| AG-T-025 | AG-F-025 | Total mismatch flagged | Planned; execute at relevant implementation phase |
| AG-T-026 | AG-F-026 | Unknown outcomes show unresolved | Planned; execute at relevant implementation phase |
| AG-T-027 | AG-F-027 | Report difference instead of claiming equivalent | Planned; execute at relevant implementation phase |
| AG-T-028 | AG-F-028 | Unauthorized export denied | Planned; execute at relevant implementation phase |
| AG-T-029 | AG-F-029 | Exam syllabus change blocks approval until review | Planned; execute at relevant implementation phase |
| AG-T-030 | AG-F-030 | No direct publish action | Planned; execute at relevant implementation phase |
| AG-T-031 | Q-02 | Archive after draft selection blocks approval; already issued paper unaffected. | Planned |
| AG-T-032 | P-01 | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. | Planned |
| AG-T-033 | P-02 | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. | Planned |
| AG-T-034 | P-03 | 7 items at 50/30/20 -> 4/2/1; no valid solution yields documented shortage/unknown distinction. | Planned |
| AG-T-035 | P-04 | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. | Planned |
| AG-T-036 | P-05 | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. | Planned |
| AG-T-037 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| AG-T-038 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| AG-T-039 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| AG-T-040 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| AG-T-041 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| AG-T-042 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| AG-T-043 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| AG-T-044 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

