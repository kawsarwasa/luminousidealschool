# M13-09 — UI UX Wireframe | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Visual baseline — binding original design
Preserve existing `index.html`, `dashboard.html`, CSS cascade and `assets/school-logo.svg`. Original effective public navy #0A2256, blue #0B438A, red #CF0B2B, gold #FFD413; serif headings, Arial/Helvetica body. Dashboard navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, existing radius/spacing/breakpoints. Preserve original mobile drawer at <=720px, public breakpoints and actual original CSS over illustrative sketches. No replacement theme.

## Page-level wireframes
### CS-P01 — Curriculum list

**Route:** `/admin/curriculum/` · **Actor:** Authorized curriculum role. Manage versioned curriculum records

```text
[Original school shell / public navigation]
[Title: Curriculum list]
[Authorized context and breadcrumb]
[Filters]
[versions]
[create]
[readiness]
[history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P01-S01, CS-P01-S02, CS-P01-S03, CS-P01-S04, CS-P01-S05.
- Fields and controls: CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-004, CS-IN-022, CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036.
- Outputs: CS-OUT-001, CS-OUT-002.
- Dialogs: CS-DLG-01.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P02 — Curriculum subject mapping

**Route:** `/admin/curriculum/subjects/` · **Actor:** Authorized curriculum role. Map curriculum to valid class/subject/medium

```text
[Original school shell / public navigation]
[Title: Curriculum subject mapping]
[Authorized context and breadcrumb]
[Version context]
[mappings]
[create/edit]
[dependencies]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P02-S01, CS-P02-S02, CS-P02-S03, CS-P02-S04.
- Fields and controls: CS-IN-003, CS-IN-005, CS-IN-006, CS-IN-007, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036.
- Outputs: CS-OUT-003, CS-OUT-004.
- Dialogs: CS-DLG-02.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P03 — Chapter manager

**Route:** `/admin/curriculum/chapters/` · **Actor:** Authorized curriculum role. Manage chapter identifiers and sequence

```text
[Original school shell / public navigation]
[Title: Chapter manager]
[Authorized context and breadcrumb]
[Curriculum subject context]
[chapter list]
[reorder]
[edit]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P03-S01, CS-P03-S02, CS-P03-S03, CS-P03-S04.
- Fields and controls: CS-IN-005, CS-IN-008, CS-IN-009, CS-IN-010, CS-IN-011, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036.
- Outputs: CS-OUT-005.
- Dialogs: CS-DLG-03.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P04 — Topic manager

**Route:** `/admin/curriculum/topics/` · **Actor:** Authorized curriculum role. Manage topic title/order under chapter

```text
[Original school shell / public navigation]
[Title: Topic manager]
[Authorized context and breadcrumb]
[Chapter selector]
[topics]
[reorder]
[edit]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P04-S01, CS-P04-S02, CS-P04-S03, CS-P04-S04.
- Fields and controls: CS-IN-005, CS-IN-012, CS-IN-013, CS-IN-014, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036.
- Outputs: CS-OUT-006.
- Dialogs: CS-DLG-04.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P05 — Syllabus list

**Route:** `/admin/syllabuses/` · **Actor:** Authorized curriculum role. Find and create year-specific syllabus versions

```text
[Original school shell / public navigation]
[Title: Syllabus list]
[Authorized context and breadcrumb]
[Year/class/subject filters]
[list]
[create]
[history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P05-S01, CS-P05-S02, CS-P05-S03, CS-P05-S04.
- Fields and controls: CS-IN-008, CS-IN-015, CS-IN-016, CS-IN-017, CS-IN-021, CS-IN-022, CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036.
- Outputs: CS-OUT-007.
- Dialogs: CS-DLG-05.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P06 — Syllabus builder

**Route:** `/admin/syllabuses/build/` · **Actor:** Authorized editor. Select chapters/topics and optional private PDF

```text
[Original school shell / public navigation]
[Title: Syllabus builder]
[Authorized context and breadcrumb]
[Context]
[chapter/topic tree]
[selection preview]
[PDF]
[save draft]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P06-S01, CS-P06-S02, CS-P06-S03, CS-P06-S04, CS-P06-S05.
- Fields and controls: CS-IN-005, CS-IN-008, CS-IN-015, CS-IN-018, CS-IN-019, CS-IN-020, CS-IN-022.
- Outputs: CS-OUT-008, CS-OUT-009, CS-OUT-010.
- Dialogs: CS-DLG-06, CS-DLG-07.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P07 — Review and publish

**Route:** `/admin/syllabuses/review/` · **Actor:** Authorized reviewer/publisher. Review exact version; approve and publish allowed version

```text
[Original school shell / public navigation]
[Title: Review and publish]
[Authorized context and breadcrumb]
[Review queue]
[content preview]
[dependencies]
[approval/publication history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P07-S01, CS-P07-S02, CS-P07-S03, CS-P07-S04.
- Fields and controls: CS-IN-004, CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025, CS-IN-030, CS-IN-036.
- Outputs: CS-OUT-011, CS-OUT-012, CS-OUT-013, CS-OUT-014.
- Dialogs: CS-DLG-08, CS-DLG-09, CS-DLG-10.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P08 — Exam syllabus link

**Route:** `/admin/syllabuses/exam-links/` · **Actor:** Authorized curriculum/exam role. Propose/link syllabus to M20 exam subject when service available

```text
[Original school shell / public navigation]
[Title: Exam syllabus link]
[Authorized context and breadcrumb]
[Exam context]
[compatible published versions]
[current link]
[history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P08-S01, CS-P08-S02, CS-P08-S03, CS-P08-S04.
- Fields and controls: CS-IN-026, CS-IN-027, CS-IN-028, CS-IN-029.
- Outputs: CS-OUT-015, CS-OUT-016, CS-OUT-017.
- Dialogs: CS-DLG-11.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### CS-P09 — Curriculum and syllabus reports

**Route:** `/admin/curriculum/reports/` · **Actor:** Authorized reporting role. Generate structure and approved syllabus outputs

```text
[Original school shell / public navigation]
[Title: Curriculum and syllabus reports]
[Authorized context and breadcrumb]
[Filters]
[chapter/topic rows]
[syllabus preview]
[version history]
[export]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: CS-P09-S01, CS-P09-S02, CS-P09-S03, CS-P09-S04, CS-P09-S05.
- Fields and controls: CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036, CS-IN-037.
- Outputs: CS-OUT-018, CS-OUT-019, CS-OUT-020.
- Dialogs: CS-DLG-12.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

## Dialogs and reusable behavior
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| CS-DLG-01 | CS-P01 | Curriculum editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-02 | CS-P02 | Subject mapping | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-03 | CS-P03 | Chapter editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-04 | CS-P04 | Topic editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-05 | CS-P05 | New syllabus version | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-06 | CS-P06 | Remove selection | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-07 | CS-P06 | Upload/replace PDF | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-08 | CS-P07 | Review decision | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-09 | CS-P07 | Publish | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-10 | CS-P07 | Supersede | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-11 | CS-P08 | Link confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| CS-DLG-12 | CS-P09 | Export | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

Reuse original shell/navigation, breadcrumb, form field and conditional selector, validation summary, searchable table/filter toolbar, status label, accessible modal/drawer, confirmation, pagination, private file widget and protected report controls where applicable. Every field has label/help/error; visible keyboard focus; never color-only status; accessible modal focus trap/return; no unapproved public display of private data. Common states: loading, authorized empty, no results, dependency unavailable, permission denied, invalid context, validation, stale/conflict, pending approval, success, processing error. Browser visual regression and exact original component match are pending; sketches are text-level requirements only.

## R1 supplemental explicit section/dialog placement — controlling mapping
| Section ID | Section | Input/control IDs | Output IDs |
| --- | --- | --- | --- |
| CS-P01-S01 | Filters | CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036 | — |
| CS-P01-S02 | versions | CS-IN-004 | CS-OUT-001 |
| CS-P01-S03 | create | CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-022 | — |
| CS-P01-S04 | readiness | — | CS-OUT-002 |
| CS-P01-S05 | history | — | CS-OUT-001 |
| CS-P02-S01 | Version context | CS-IN-003, CS-IN-005, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | — |
| CS-P02-S02 | mappings | — | CS-OUT-003 |
| CS-P02-S03 | create/edit | CS-IN-006, CS-IN-007, CS-IN-022 | — |
| CS-P02-S04 | dependencies | — | CS-OUT-004 |
| CS-P03-S01 | Curriculum subject context | CS-IN-005, CS-IN-008, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | — |
| CS-P03-S02 | chapter list | — | CS-OUT-005 |
| CS-P03-S03 | reorder | CS-IN-011 | CS-OUT-005 |
| CS-P03-S04 | edit | CS-IN-009, CS-IN-010, CS-IN-022 | — |
| CS-P04-S01 | Chapter selector | CS-IN-005, CS-IN-012, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | — |
| CS-P04-S02 | topics | — | CS-OUT-006 |
| CS-P04-S03 | reorder | CS-IN-014 | CS-OUT-006 |
| CS-P04-S04 | edit | CS-IN-013, CS-IN-022 | — |
| CS-P05-S01 | Year/class/subject filters | CS-IN-015, CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 | — |
| CS-P05-S02 | list | CS-IN-021 | CS-OUT-007 |
| CS-P05-S03 | create | CS-IN-008, CS-IN-016, CS-IN-017, CS-IN-022 | — |
| CS-P05-S04 | history | — | CS-OUT-007 |
| CS-P06-S01 | Context | CS-IN-005, CS-IN-008, CS-IN-015 | — |
| CS-P06-S02 | chapter/topic tree | CS-IN-018, CS-IN-019 | — |
| CS-P06-S03 | selection preview | — | CS-OUT-008 |
| CS-P06-S04 | PDF | CS-IN-020 | CS-OUT-009 |
| CS-P06-S05 | save draft | CS-IN-022 | CS-OUT-010 |
| CS-P07-S01 | Review queue | CS-IN-004, CS-IN-021, CS-IN-030, CS-IN-036 | CS-OUT-011 |
| CS-P07-S02 | content preview | — | CS-OUT-013 |
| CS-P07-S03 | dependencies | — | CS-OUT-012 |
| CS-P07-S04 | approval/publication history | CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025 | CS-OUT-012, CS-OUT-014 |
| CS-P08-S01 | Exam context | CS-IN-026, CS-IN-027 | — |
| CS-P08-S02 | compatible published versions | CS-IN-028 | CS-OUT-015 |
| CS-P08-S03 | current link | CS-IN-029 | CS-OUT-016 |
| CS-P08-S04 | history | — | CS-OUT-017 |
| CS-P09-S01 | Filters | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 | — |
| CS-P09-S02 | chapter/topic rows | — | CS-OUT-018 |
| CS-P09-S03 | syllabus preview | — | CS-OUT-019 |
| CS-P09-S04 | version history | — | CS-OUT-020 |
| CS-P09-S05 | export | CS-IN-037 | CS-OUT-018, CS-OUT-019, CS-OUT-020 |

| Dialog ID | Page | Dialog | Applicable input IDs | Applicable output IDs |
| --- | --- | --- | --- | --- |
| CS-DLG-01 | CS-P01 | Curriculum editor | CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-004, CS-IN-022 | CS-OUT-001, CS-OUT-002 |
| CS-DLG-02 | CS-P02 | Subject mapping | CS-IN-003, CS-IN-005, CS-IN-006, CS-IN-007, CS-IN-022 | CS-OUT-003, CS-OUT-004 |
| CS-DLG-03 | CS-P03 | Chapter editor | CS-IN-005, CS-IN-008, CS-IN-009, CS-IN-010, CS-IN-011, CS-IN-022 | CS-OUT-005 |
| CS-DLG-04 | CS-P04 | Topic editor | CS-IN-005, CS-IN-012, CS-IN-013, CS-IN-014, CS-IN-022 | CS-OUT-006 |
| CS-DLG-05 | CS-P05 | New syllabus version | CS-IN-008, CS-IN-015, CS-IN-016, CS-IN-017, CS-IN-022 | CS-OUT-007 |
| CS-DLG-06 | CS-P06 | Remove selection | CS-IN-018, CS-IN-019, CS-IN-022 | CS-OUT-008, CS-OUT-010 |
| CS-DLG-07 | CS-P06 | Upload/replace PDF | CS-IN-020, CS-IN-022 | CS-OUT-009, CS-OUT-010 |
| CS-DLG-08 | CS-P07 | Review decision | CS-IN-004, CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024 | CS-OUT-011, CS-OUT-012 |
| CS-DLG-09 | CS-P07 | Publish | CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025 | CS-OUT-013, CS-OUT-014 |
| CS-DLG-10 | CS-P07 | Supersede | CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025 | CS-OUT-012, CS-OUT-013, CS-OUT-014 |
| CS-DLG-11 | CS-P08 | Link confirmation | CS-IN-026, CS-IN-027, CS-IN-028, CS-IN-029 | CS-OUT-015, CS-OUT-016, CS-OUT-017 |
| CS-DLG-12 | CS-P09 | Export | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036, CS-IN-037 | CS-OUT-018, CS-OUT-019, CS-OUT-020 |

Server-owned inputs shown here are display/context or request guards, not editable form fields. Empty mappings are navigation/text/actions only. Dialog cancellation never commits. Conditional subset and permission rules in Step04/06 apply. Exact physical screen/DOM layout and browser visual verification remain pending.


## R2 interaction and regression acceptance

| State | Visible behavior | Acceptance |
| --- | --- | --- |
| Loading | Skeleton or busy label; disable duplicate apply | No stale write |
| Empty | Authorized empty state with clear context | Not source unavailable |
| Unavailable | Show missing dependency and retry; block affected mutation | No inferred data |
| Conflict | Display safe revision conflict and reload current data | No overwrite |
| Denied | Clear protected data; generic denial | No leaked object existence |
| Validation | Field-level errors plus focus summary; preserve permitted draft | No partial write |
| Success | Show committed reference and updated status | Only after commit |
| Mobile | Use original responsive shell; keyboard focus restored on modal close | No clipping or inaccessible action |

R2 dialogs use DLG IDs only. Original public/dashboard HTML/CSS/logo remains the visual baseline. Browser-computed visual tests remain planned.
