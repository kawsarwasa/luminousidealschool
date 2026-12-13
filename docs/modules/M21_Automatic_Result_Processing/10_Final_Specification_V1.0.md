> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M21-10 — Automatic Result Processing: Final Specification V1.0 DRAFT

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

## Scope and status
25 functions, 5 pages, 28 candidate fields/controls, 5 page-level output projections, 35 rules, 35 planned tests, 5 proposed contracts, 7 owned tables, 9 dialog candidates. No runtime verification.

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
draft → calculated → submitted → approved/rejected → published → superseded; reprocess new version only.

## Functions
| Function | Label | Page | Action | Owner | Acceptance outcome |
| --- | --- | --- | --- | --- | --- |
| RP-F-001 | Select approved marks snapshot | RP-P-01 | select_snapshot | M21 result processing | Exact approved M20 hash, reject stale or incomplete required input |
| RP-F-002 | Select grading and pass rules | RP-P-01 | select_rules | M21 result processing | Use approved M04 rule revision and M20 components, no hardcoded GPA |
| RP-F-003 | Validate readiness | RP-P-01 | validate | M21 result processing | Required assessment state and optional/weighted policy explicitly configured |
| RP-F-004 | Preview result job | RP-P-01 | preview | M21 result processing | Show candidate scope and validation issues |
| RP-F-005 | Calculate subject result | RP-P-02 | calculate_subject | M21 calculation | Decimal total, percent, grade and GP from pinned rules |
| RP-F-006 | Apply component pass rules | RP-P-02 | calculate_pass | M21 calculation | Respect each approved component threshold |
| RP-F-007 | Apply optional subject policy | RP-P-02 | apply_optional | M21 calculation | Only configured optional treatment, no inferred bonus |
| RP-F-008 | Apply weighted assessment | RP-P-02 | apply_weights | M21 calculation | Use exact approved weights, reject invalid profile |
| RP-F-009 | Calculate overall GPA and result | RP-P-02 | calculate_overall | M21 calculation | Use pinned rule version and explicit rounding |
| RP-F-010 | Handle incomplete and withheld records | RP-P-02 | classify_status | M21 calculation | Do not map missing or withheld to zero |
| RP-F-011 | Inspect calculation exceptions | RP-P-02 | read_issues | M21 calculation | Explain affected candidate and missing prerequisite |
| RP-F-012 | View individual result | RP-P-03 | read_individual | M21 reporting | Authorized subject/component details |
| RP-F-013 | View tabulation | RP-P-03 | read_tabulation | M21 reporting | Match batch snapshot |
| RP-F-014 | View subject and GPA distribution | RP-P-03 | read_distribution | M21 reporting | Consistent denominator and result states |
| RP-F-015 | Calculate merit if applicable | RP-P-03 | calculate_merit | M21 reporting | Only explicitly authorized tie and ranking policy |
| RP-F-016 | Export tabulation | RP-P-03 | export | M21 reporting | Permission and pinned version enforced |
| RP-F-017 | Submit result batch | RP-P-04 | submit | M21 approval and publication | Pin marks and rule fingerprints |
| RP-F-018 | Approve or reject | RP-P-04 | review | M21 approval and publication | Reviewer policy and immutable approved result |
| RP-F-019 | Publish approved result | RP-P-04 | publish | M21 approval and publication | Explicit permission and publication revision |
| RP-F-020 | View publication status | RP-P-04 | read_status | M21 approval and publication | Public/portal service sees published only |
| RP-F-021 | Identify impacted result | RP-P-05 | inspect_impact | M21 revision service | New approved M20 marks do not overwrite old result |
| RP-F-022 | Request result correction | RP-P-05 | request_revision | M21 revision service | Reason and source version required |
| RP-F-023 | Reprocess new revision | RP-P-05 | reprocess | M21 revision service | Recalculate with explicitly selected approved inputs |
| RP-F-024 | Supersede after approval | RP-P-05 | supersede | M21 revision service | Retain old issued artifacts and audit history |
| RP-F-025 | Serve authorized result version | RP-P-05 | read_result | M21 revision service | M22 approved issue vs portal published scope enforced |

## Proposed decisions
| Decision | Topic | Resolution | Acceptance fixture | Gap |
| --- | --- | --- | --- | --- |
| EX-D03 | Marks state and approval fingerprint | Use Decimal(8,2); numeric zero is valid assessed mark; missing, absent, withheld distinct, no silent coercion. Required component statuses follow approved rule. Canonical sorted snapshot of exact candidate/subject/component IDs, values, statuses and rule versions, hash SHA-256; approval and result readiness tied to it. | Missing value remains null; 0 assessed remains numeric zero; >full rejected; changed mark invalidates pending result. | G03 |
| EX-D04 | Import and correction | Preview exact scoped spreadsheet rows, reject unknown IDs, duplicates and invalid marks; no formula execution; selected batch atomic. Correction after approval requires reason, authorized reviewer, new snapshot and impact notice; old result remains historical. | One invalid row prevents selected import; retry same operation produces no new changes; stale correction rejected. | G03,G08 |
| RP-D01 | Rule profile and decimal arithmetic | No inferred GPA/pass policy. Required approved profile includes component thresholds, optional policy, weights, rounding stage and mode; Decimal end-to-end, intermediate precision sufficient; persisted scale per Master; no automatic rounding to pass boundary. | Synthetic 40+60 max and 30+45 obtained -> 75/100=75%; grade requires configured scale; absent profile blocks. | G04 |
| RP-D02 | Incomplete and aggregate semantics | Required missing blocks final result publication; absent/withheld obey explicit approved rule and distinct output labels. Optional and weighted calculations use approved profile only. Distribution denominator explicitly count eligible evaluated records; excluded counts displayed; zero denominator N/A. | 3 eligible, 2 evaluated, one missing: show 2 evaluated/1 missing, no final publication for affected required scope. | G04 |
| RP-D03 | Result publication and revision | Separate draft, reviewed, approved, published, superseded. New approved correction creates new result version; publish atomically changes current pointer; old result retained, portal shows current and explicitly allowed historical versions; marksheet uses approved exact version, promotion uses published applicable version. | Approved but unpublished result can be issued by authorized office, not student portal; new publish does not modify old PDF. | G03,G04,G05 |
| RP-D04 | Merit policy | Rank disabled unless approved profile enables ranking scope, tie policy and eligibility. Do not arbitrarily break ties or include withheld/missing. | Equal scores with no tie rule -> no rank; profile required. | G04 |
| MS-D01 | Document issue and snapshot | Approved result only, office permission independent from portal publication; pinned result/student/school/template/signatory metadata. Unique school-scoped immutable number allocated only at issue; M04 existing number/template service if approved; else number policy remains gate. Atomic selected bulk and idempotent issue. | Branding changed after issue leaves old snapshot/bytes unchanged; duplicate retry same number. | G05 |
| TEP-D01 | Teacher service reuse | Active staff and current action-specific grant + effective class/subject scope, deny default. Reuse owner forms/services for questions, papers, marks, leave; no new domain tables. Question-only access cannot imply key permission. | Teacher assigned math cannot enter unrelated English marks; inactive staff denied even with old session. | G08 |
| PR-D01 | Promotion eligibility and mapping | Published applicable result and approved promotion policy; explicit authorized manual override with reason if policy permits. Repeat maps to same class in later year, graduation no new enrollment, exceptions visible. Source and target distinct; no active-year switch. | Graduated student has null target enrollment; missing result blocks automatic recommendation. | G07 |
| PR-D03 | Historical correction | Preserve old enrollment, class, roll, subject, exam and issued documents; correction through approved M06 historical workflow, new revision/audit, no direct overwrite of old academic records. | Old marksheet remains unchanged after promotion; portal sees new year only after permitted state. | G07,G08 |

## Final review boundary
Owner approval required for batch; independent semantic parity not proven. 00.06 physical schema and 00.07 permission/test verification outstanding. Canonical data sources, history and original UI preserved. No new feature outside master.

## R2 final review reconciliation

All 25 existing functions retain IDs and now have action-specific output IDs and selected control mappings in Steps 04–05. RP-D01, RP-D02, RP-D03, RP-D04: Freeze candidate set, approved mark snapshot identifiers/hashes and approved rule version. Reject any required missing component for final publication; absent/withheld handled only by approved profile, not treated as assessed zero. Exact Decimal; percentage = 100*obtained/full only when denominator positive and policy permits; compare pass threshold before presentation rounding unless approved policy explicitly differs. Optional subject inclusion, weights, GPA, tie policy and rank scope are configured, not guessed. Approval binds entire result batch fingerprint; publish atomically supersedes prior current version per candidate and stores lineage. Stale marks correction invalidates pending batch; already published result remains historical until authorized revision.

See Steps 06–09 for proposed decision enforcement, canonical integration, logical constraints, and critical dialog placement. All R1 planned tests remain unexecuted as application tests. No approval on behalf of owner; independent semantic review, physical database, permission registry, exact event names and full visual verification remain pending.
