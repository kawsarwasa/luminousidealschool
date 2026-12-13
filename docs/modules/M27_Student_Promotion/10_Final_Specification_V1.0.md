> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M27-10 — Student Promotion: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
23 functions, 5 pages, 30 candidate fields/controls, 5 page-level output projections, 27 rules, 27 planned tests, 4 proposed contracts, 4 owned tables, 13 dialog candidates. No runtime verification.

## Normative step register
- [01_Function_List.md](01_Function_List.md)
- [02_Page_Inventory.md](02_Page_Inventory.md)
- [03_Page_Structure.md](03_Page_Structure.md)
- [04_Input_Specification.md](04_Input_Specification.md)
- [05_Output_Specification.md](05_Output_Specification.md)
- [06_Business_Rules.md](06_Business_Rules.md)
- [07_Module_Integration.md](07_Module_Integration.md)
- [08_Database_Mapping.md](08_Database_Mapping.md)
- [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md)

## Lifecycle
draft → preview validated → submitted → approved/rejected → executing → completed or failed; authorized correction separate, retry same receipt.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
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

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| RP-D03 | Result publication and revision | Separate draft, reviewed, approved, published, superseded. New approved correction creates new result version; publish atomically changes current pointer; old result retained, portal shows current and explicitly allowed historical versions; marksheet uses approved exact version, promotion uses published applicable version. | Approved but unpublished result can be issued by authorized office, not student portal; new publish does not modify old PDF. | G03,G04,G05 |
| PR-D01 | Promotion eligibility and mapping | Published applicable result and approved promotion policy; explicit authorized manual override with reason if policy permits. Repeat maps to same class in later year, graduation no new enrollment, exceptions visible. Source and target distinct; no active-year switch. | Graduated student has null target enrollment; missing result blocks automatic recommendation. | G07 |
| PR-D02 | Capacity, rolls, atomic execution | Pinned selected plan; approved deterministic roll rule; M06 canonical enrollment service, M12 capacity and M10 active reservations checked; lock using existing M06/M10/M12 order, stable IDs; do not define competing order. Selected batch all-or-nothing and idempotent. | Two batches competing for last seat: at most one succeeds; retry same plan returns same records. | G07 |
| PR-D03 | Historical correction | Preserve old enrollment, class, roll, subject, exam and issued documents; correction through approved M06 historical workflow, new revision/audit, no direct overwrite of old academic records. | Old marksheet remains unchanged after promotion; portal sees new year only after permitted state. | G07,G08 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 23 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. PR-D01, PR-D02, PR-D03: Use exact source enrollment, approved later target year and published applicable result version; manual override only if policy allows, with reason and independent review. Repeat maps to same class later year, graduation target null, no automatic active-year switch. Preview includes stable deterministic roll order, selected IDs, target sections/subjects and expected source/result/capacity revisions. Revalidate under common lock order: security guard as applicable → operation/batch → student identities sorted → target sections sorted → relevant quota/entitlement sorted → children/roll allocation. Physical vacancy=max(0,C−O−R) across M10 holds; unknown blocked; do not consume admission holds or apply admission session quota to promotion. M06 creates target enrollment/subjects/roll; M27 linkage, audit/outbox in same transaction; selected batch all-or-nothing. Same operation key+fingerprint returns prior receipt; mismatch conflict. Correction uses M06 authorized historical workflow, no unsafe reversal when downstream records exist.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
