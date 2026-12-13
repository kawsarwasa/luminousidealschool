# M18-06 — Business Rules | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| MP-BR-001 | MP-F-001 | M05 confidentiality; M20 context unavailable explicitly | Unauthorized paper title/metadata hidden |
| MP-BR-002 | MP-F-002 | Real authorized editable exam context required; no fabricated exam | Missing M20 returns SOURCE_UNAVAILABLE |
| MP-BR-003 | MP-F-003 | Revalidate all pinned questions and target context | Source approved version unchanged |
| MP-BR-004 | MP-F-004 | M20 authoritative; CS-D05 pinned syllabus | Wrong academic context blocks |
| MP-BR-005 | MP-F-005 | Positive duration; approved branding/template policy | Zero duration rejected |
| MP-BR-006 | MP-F-006 | 0<=answer<=printed; no unapproved optional mark policy | Answer count greater than printed rejected |
| MP-BR-007 | MP-F-007 | No script; consistency with section choices | Unsafe markup rejected |
| MP-BR-008 | MP-F-008 | M17 exact version; M13 pinned hierarchy; M05 scope | Draft question never selectable |
| MP-BR-009 | MP-F-009 | Eligibility and duplicate policy across paper | Repeated question identity denied by default |
| MP-BR-010 | MP-F-010 | Approved compatible version, revalidate marks | Unapproved replacement rejected |
| MP-BR-011 | MP-F-011 | No duplicate/missing row; stable identity | Reorder with missing ID rejected |
| MP-BR-012 | MP-F-012 | Only editable draft; no approved mutation | Approved selection cannot be removed |
| MP-BR-013 | MP-F-013 | Answerable not printed total; unequal optional blocked absent policy | 5 printed x2 answer 3 => printed10 answerable6 |
| MP-BR-014 | MP-F-014 | Revalidate M17 approved versions, counts, type, duplicates | Archived for new use question blocked before approval as policy |
| MP-BR-015 | MP-F-015 | No answer leakage; section numbering deterministic | Preview numbering equals output |
| MP-BR-016 | MP-F-016 | Exact question version and option display mapping | Question-only actor denied key |
| MP-BR-017 | MP-F-017 | All hard checks pass; bind exact content/option order | Stale review rejected |
| MP-BR-018 | MP-F-018 | No default self approval; exact approved snapshot | Edit after review blocks approval |
| MP-BR-019 | MP-F-019 | Pinned version; no re-read latest bank; Bengali/math layout check deferred | Header/marks/numbering match snapshot |
| MP-BR-020 | MP-F-020 | Same canonical content as PDF; no unapproved file | DOCX and PDF semantic totals match |
| MP-BR-021 | MP-F-021 | Separate permission and artifact type | Unauthorized key download denied |
| MP-BR-022 | MP-F-022 | Current authorization each request; no public raw URL | Revoked role denied download |
| MP-BR-023 | MP-F-023 | Immutable approved content | M17 new version does not change history |
| MP-BR-024 | MP-F-024 | No overwrite; M20 correction gate if issued | Old approved artifact remains intact |
| MP-BR-025 | MP-F-025 | Share authorized usage back to M17; no exam fabricated | Unapproved scope not included |
| MP-BR-026 | Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. |
| MP-BR-027 | P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. |
| MP-BR-028 | P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. |
| MP-BR-029 | P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. |
| MP-BR-030 | P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. |
| MP-BR-031 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| MP-BR-032 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| MP-BR-033 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| MP-BR-034 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| MP-BR-035 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| MP-BR-036 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| MP-BR-037 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| MP-BR-038 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |
| P-01 | M20 exact authorized exam_subject + year/class/subject/medium/group, marks, duration, status and pinned M13 syllabus link must be present. Multiple syllabus mappings require explicit authorized chosen combination by M20; no assumed union. Block creation/import/approval if missing, changed or inaccessible. Blueprint may be authored before M20 context; paper/generation execution cannot. | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. | M20 contract finalization STEP00.05; no dummy exam rows or M20 implementation now. |
| P-02 | Use Decimal(8,2) and exact section rule. Required count k of n, equal marks m: answerable=k*m, printed=n*m. For unequal optional marks only explicit approved answer_rule defining permitted subsets and invariant total; default block. Each section actual count equals printed count; each answerable sum matches M20 target exactly. No float or arbitrary rounding. | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. | Exceptional unequal-mark rule and scheme approval later, not inferred. |
| P-04 | Pin question version IDs, stable option IDs, ordered display mappings, blueprint/exam/pool revisions, lock set, algorithm version and seed. Shuffle only eligible MCQ display order; preserve correct identity; answer key resolves display position. Validate all sets independently then import all drafts atomically via M18; same op returns same result. Re-run is not guaranteed identical across engine versions; exact replay means read stored candidate/mapping. | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. | Candidate storage/receipt and job outcome metadata 00.06/Phase10; no partial publication. |
| P-05 | M18 owns exact approved paper, question-only output, separate key/scheme permission, protected storage, per-request access and checksum; no public link. Approval binds content, option order, exam/syllabus and template revision. Render failure does not invalidate content approval or allocate new version; retry same snapshot. Corrections after issuance require M20 policy and new version. Retain historical usage; student/public never receive bank or keys. | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. | Bengali/math/graph visual validation and renderer choice Phase10/16; retention policy in 00.06/00.07. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| MP-T-001 | MP-F-001 | Unauthorized paper title/metadata hidden | Planned; execute at relevant implementation phase |
| MP-T-002 | MP-F-002 | Missing M20 returns SOURCE_UNAVAILABLE | Planned; execute at relevant implementation phase |
| MP-T-003 | MP-F-003 | Source approved version unchanged | Planned; execute at relevant implementation phase |
| MP-T-004 | MP-F-004 | Wrong academic context blocks | Planned; execute at relevant implementation phase |
| MP-T-005 | MP-F-005 | Zero duration rejected | Planned; execute at relevant implementation phase |
| MP-T-006 | MP-F-006 | Answer count greater than printed rejected | Planned; execute at relevant implementation phase |
| MP-T-007 | MP-F-007 | Unsafe markup rejected | Planned; execute at relevant implementation phase |
| MP-T-008 | MP-F-008 | Draft question never selectable | Planned; execute at relevant implementation phase |
| MP-T-009 | MP-F-009 | Repeated question identity denied by default | Planned; execute at relevant implementation phase |
| MP-T-010 | MP-F-010 | Unapproved replacement rejected | Planned; execute at relevant implementation phase |
| MP-T-011 | MP-F-011 | Reorder with missing ID rejected | Planned; execute at relevant implementation phase |
| MP-T-012 | MP-F-012 | Approved selection cannot be removed | Planned; execute at relevant implementation phase |
| MP-T-013 | MP-F-013 | 5 printed x2 answer 3 => printed10 answerable6 | Planned; execute at relevant implementation phase |
| MP-T-014 | MP-F-014 | Archived for new use question blocked before approval as policy | Planned; execute at relevant implementation phase |
| MP-T-015 | MP-F-015 | Preview numbering equals output | Planned; execute at relevant implementation phase |
| MP-T-016 | MP-F-016 | Question-only actor denied key | Planned; execute at relevant implementation phase |
| MP-T-017 | MP-F-017 | Stale review rejected | Planned; execute at relevant implementation phase |
| MP-T-018 | MP-F-018 | Edit after review blocks approval | Planned; execute at relevant implementation phase |
| MP-T-019 | MP-F-019 | Header/marks/numbering match snapshot | Planned; execute at relevant implementation phase |
| MP-T-020 | MP-F-020 | DOCX and PDF semantic totals match | Planned; execute at relevant implementation phase |
| MP-T-021 | MP-F-021 | Unauthorized key download denied | Planned; execute at relevant implementation phase |
| MP-T-022 | MP-F-022 | Revoked role denied download | Planned; execute at relevant implementation phase |
| MP-T-023 | MP-F-023 | M17 new version does not change history | Planned; execute at relevant implementation phase |
| MP-T-024 | MP-F-024 | Old approved artifact remains intact | Planned; execute at relevant implementation phase |
| MP-T-025 | MP-F-025 | Unapproved scope not included | Planned; execute at relevant implementation phase |
| MP-T-026 | Q-02 | Archive after draft selection blocks approval; already issued paper unaffected. | Planned |
| MP-T-027 | P-01 | Wrong class or missing M20 produces DEPENDENCY_UNAVAILABLE and no rows. | Planned |
| MP-T-028 | P-02 | 5×2 printed=10, answer 3=6; choose 2 of [2,3,4] without rule rejected. | Planned |
| MP-T-029 | P-04 | Correct option B moved to D -> key D; second set invalid rolls back all new drafts. | Planned |
| MP-T-030 | P-05 | Question-only actor cannot preview/download key; PDF/DOCX semantic parity fixture; revoked actor denied. | Planned |
| MP-T-031 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| MP-T-032 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| MP-T-033 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| MP-T-034 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| MP-T-035 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| MP-T-036 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| MP-T-037 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| MP-T-038 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

