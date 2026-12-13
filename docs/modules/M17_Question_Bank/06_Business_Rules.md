# M17-06 — Business Rules | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE — owner acceptance pending, not pushed. STEP 00.04. Pinned accepted GitHub HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. [Master](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [Batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md). Proposals only; no source edits, migrations, runtime or browser verification. Original logo/CSS preserved.

## Rule register
| Rule ID | Source | Enforcement | Acceptance example |
| --- | --- | --- | --- |
| QB-BR-001 | QB-F-001 | M05 class/subject permission and private question scope | Unassigned class questions excluded |
| QB-BR-002 | QB-F-002 | Do not silently use latest version | Old paper preview retains pinned version |
| QB-BR-003 | QB-F-003 | M13 approved hierarchy and M12 exact applicability | Wrong parent chain rejected |
| QB-BR-004 | QB-F-004 | Sanitize rich content; no script/unsafe external fetch | Script removed/rejected under approved policy |
| QB-BR-005 | QB-F-005 | Marks>0 exact Decimal; difficulty is human tag | Negative marks rejected |
| QB-BR-006 | QB-F-006 | Do not infer source or provenance; valid year | Invalid future/policy year flagged |
| QB-BR-007 | QB-F-007 | Topic belongs to exact chapter/version | Topic from other chapter rejected |
| QB-BR-008 | QB-F-008 | Unique order; type policy correct count; stable identities | Correct option outside list rejected |
| QB-BR-009 | QB-F-009 | Unique labels; exact mark sum | 4+5 vs total10 fails |
| QB-BR-010 | QB-F-010 | Parent matches; distinct permission | Unauthorized answer read denied |
| QB-BR-011 | QB-F-011 | Consistent with exact marks and type | Scheme sum inconsistent flagged |
| QB-BR-012 | QB-F-012 | Referenced stimulus immutable | Edit referenced stimulus blocked |
| QB-BR-013 | QB-F-013 | Type/size/scan policy; no raw public URL | Wrong file or unscoped staged file rejected |
| QB-BR-014 | QB-F-014 | Schema bounds and safe renderer; no executable payload | Invalid axes/rows rejected |
| QB-BR-015 | QB-F-015 | Allowlisted rendering, no shell/network | Unsafe macro rejected |
| QB-BR-016 | QB-F-016 | Required components by approved type | MCQ without valid correct answer blocks |
| QB-BR-017 | QB-F-017 | Answer permission separate; no draft public access | Question-only output omits answers |
| QB-BR-018 | QB-F-018 | Advisory, no automatic merge or approval | Duplicate hint not destructive |
| QB-BR-019 | QB-F-019 | Exact content/media fingerprint; assigned reviewer scope | Missing component prevents submit |
| QB-BR-020 | QB-F-020 | Append-only reviewer evidence | Stale review cannot return later revision |
| QB-BR-021 | QB-F-021 | Human correctness review, no default self approval | Self approval denied absent explicit policy |
| QB-BR-022 | QB-F-022 | Old version and usages remain intact | Existing paper unchanged |
| QB-BR-023 | QB-F-023 | No new selection; old pinned paper history kept | Previously issued paper can render old version |
| QB-BR-024 | QB-F-024 | M18/M19 usage; M20 future source unavailable not zero | Unpublished paper details hidden if unauthorized |
| QB-BR-025 | QB-F-025 | No extra generation capability; policy changes versioned | Referenced type cannot destructively mutate old validation |
| QB-BR-026 | QB-F-026 | Protect historical references | Used tag archive leaves history |
| QB-BR-027 | QB-F-027 | Authorized count and data freshness | Unknown source not zero |
| QB-BR-028 | QB-F-028 | Distinct author/reviewer and version definition | Unauthorized teacher details omitted |
| QB-BR-029 | QB-F-029 | Export authorization; answers separate; no student access | Question-only export excludes answer keys |
| QB-BR-030 | Q-01 | Use existing type policies: single-answer MCQ four options by default (other count requires approved configuration), true/false two, creative subparts unique labels and sum, short/written/practical expected answer and rubric, fill blank answer per blank, matching explicit pairs, math/graph/table/stimulus use safe typed components with answer/rubric according to base type. Difficulty easy/medium/hard human-assigned. Exact positive Decimal 2dp; human review required. Duplicate fingerprint advisory only. Sanitize rich text, allowlisted math macros, no external fetch or executable payload; limits from approved deployment config. | 4+5 vs total10 fails; invalid option, unsafe math or wrong chapter denied; same-content hint not merge. |
| QB-BR-031 | Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. |
| QB-BR-032 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Deny with no existence or count disclosure; no write |
| QB-BR-033 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | 409 CONFLICT (logical); preserve stored revision and show reload |
| QB-BR-034 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Return prior receipt; no duplicate mutation |
| QB-BR-035 | Shared | Same operation ID with different payload → Conflict; no write | Conflict; no write |
| QB-BR-036 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | DEPENDENCY_UNAVAILABLE; no false zero or fabricated row |
| QB-BR-037 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | All domain writes and outbox roll back; no success receipt |
| QB-BR-038 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Download denied even when previous artifact exists |
| QB-BR-039 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Visible labels, no inaccessible action; no layout loss; actual visual test later |

## Decision register (proposed)
| ID | Resolution | Example | Carry-forward |
| --- | --- | --- | --- |
| Q-01 | Use existing type policies: single-answer MCQ four options by default (other count requires approved configuration), true/false two, creative subparts unique labels and sum, short/written/practical expected answer and rubric, fill blank answer per blank, matching explicit pairs, math/graph/table/stimulus use safe typed components with answer/rubric according to base type. Difficulty easy/medium/hard human-assigned. Exact positive Decimal 2dp; human review required. Duplicate fingerprint advisory only. Sanitize rich text, allowlisted math macros, no external fetch or executable payload; limits from approved deployment config. | 4+5 vs total10 fails; invalid option, unsafe math or wrong chapter denied; same-content hint not merge. | Versioned type policy, bounds and renderer fixtures 00.06/Phase09; human subject review required. |
| Q-02 | New selections exclude archived question identity. Existing unapproved paper with archived question fails readiness until eligible replacement; no silent remap. Already approved paper remains immutable and renders pinned version; any correction new version through M18/M20 gate. Edits to approved question create separate draft version; older versions remain referenceable only under current eligibility policy. | Archive after draft selection blocks approval; already issued paper unaffected. | Define version-specific archive vs identity-level lifecycle in 00.06; do not delete pinned version. |

## Acceptance tests (planned, not executed)
| Test ID | Trace | Fixture/expected result | Status |
| --- | --- | --- | --- |
| QB-T-001 | QB-F-001 | Unassigned class questions excluded | Planned; execute at relevant implementation phase |
| QB-T-002 | QB-F-002 | Old paper preview retains pinned version | Planned; execute at relevant implementation phase |
| QB-T-003 | QB-F-003 | Wrong parent chain rejected | Planned; execute at relevant implementation phase |
| QB-T-004 | QB-F-004 | Script removed/rejected under approved policy | Planned; execute at relevant implementation phase |
| QB-T-005 | QB-F-005 | Negative marks rejected | Planned; execute at relevant implementation phase |
| QB-T-006 | QB-F-006 | Invalid future/policy year flagged | Planned; execute at relevant implementation phase |
| QB-T-007 | QB-F-007 | Topic from other chapter rejected | Planned; execute at relevant implementation phase |
| QB-T-008 | QB-F-008 | Correct option outside list rejected | Planned; execute at relevant implementation phase |
| QB-T-009 | QB-F-009 | 4+5 vs total10 fails | Planned; execute at relevant implementation phase |
| QB-T-010 | QB-F-010 | Unauthorized answer read denied | Planned; execute at relevant implementation phase |
| QB-T-011 | QB-F-011 | Scheme sum inconsistent flagged | Planned; execute at relevant implementation phase |
| QB-T-012 | QB-F-012 | Edit referenced stimulus blocked | Planned; execute at relevant implementation phase |
| QB-T-013 | QB-F-013 | Wrong file or unscoped staged file rejected | Planned; execute at relevant implementation phase |
| QB-T-014 | QB-F-014 | Invalid axes/rows rejected | Planned; execute at relevant implementation phase |
| QB-T-015 | QB-F-015 | Unsafe macro rejected | Planned; execute at relevant implementation phase |
| QB-T-016 | QB-F-016 | MCQ without valid correct answer blocks | Planned; execute at relevant implementation phase |
| QB-T-017 | QB-F-017 | Question-only output omits answers | Planned; execute at relevant implementation phase |
| QB-T-018 | QB-F-018 | Duplicate hint not destructive | Planned; execute at relevant implementation phase |
| QB-T-019 | QB-F-019 | Missing component prevents submit | Planned; execute at relevant implementation phase |
| QB-T-020 | QB-F-020 | Stale review cannot return later revision | Planned; execute at relevant implementation phase |
| QB-T-021 | QB-F-021 | Self approval denied absent explicit policy | Planned; execute at relevant implementation phase |
| QB-T-022 | QB-F-022 | Existing paper unchanged | Planned; execute at relevant implementation phase |
| QB-T-023 | QB-F-023 | Previously issued paper can render old version | Planned; execute at relevant implementation phase |
| QB-T-024 | QB-F-024 | Unpublished paper details hidden if unauthorized | Planned; execute at relevant implementation phase |
| QB-T-025 | QB-F-025 | Referenced type cannot destructively mutate old validation | Planned; execute at relevant implementation phase |
| QB-T-026 | QB-F-026 | Used tag archive leaves history | Planned; execute at relevant implementation phase |
| QB-T-027 | QB-F-027 | Unknown source not zero | Planned; execute at relevant implementation phase |
| QB-T-028 | QB-F-028 | Unauthorized teacher details omitted | Planned; execute at relevant implementation phase |
| QB-T-029 | QB-F-029 | Question-only export excludes answer keys | Planned; execute at relevant implementation phase |
| QB-T-030 | Q-01 | 4+5 vs total10 fails; invalid option, unsafe math or wrong chapter denied; same-content hint not merge. | Planned |
| QB-T-031 | Q-02 | Archive after draft selection blocks approval; already issued paper unaffected. | Planned |
| QB-T-032 | Shared | Wrong-school object or unscoped actor → Deny with no existence or count disclosure; no write | Planned |
| QB-T-033 | Shared | Stale expected revision → 409 CONFLICT (logical); preserve stored revision and show reload | Planned |
| QB-T-034 | Shared | Same operation ID with same payload → Return prior receipt; no duplicate mutation | Planned |
| QB-T-035 | Shared | Same operation ID with different payload → Conflict; no write | Planned |
| QB-T-036 | Shared | Provider unavailable → DEPENDENCY_UNAVAILABLE; no false zero or fabricated row | Planned |
| QB-T-037 | Shared | Transactional failure before commit → All domain writes and outbox roll back; no success receipt | Planned |
| QB-T-038 | Shared | Actor revoked before export → Download denied even when previous artifact exists | Planned |
| QB-T-039 | Shared | Bengali 360px mobile and keyboard navigation → Visible labels, no inaccessible action; no layout loss; actual visual test later | Planned |

