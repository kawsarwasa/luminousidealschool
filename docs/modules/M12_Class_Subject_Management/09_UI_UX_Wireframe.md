# M12-09 — UI UX Wireframe | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Visual baseline — binding original design
Preserve existing `index.html`, `dashboard.html`, CSS cascade and `assets/school-logo.svg`. Original effective public navy #0A2256, blue #0B438A, red #CF0B2B, gold #FFD413; serif headings, Arial/Helvetica body. Dashboard navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, existing radius/spacing/breakpoints. Preserve original mobile drawer at <=720px, public breakpoints and actual original CSS over illustrative sketches. No replacement theme.

## Page-level wireframes
### AC-P01 — Academic overview

**Route:** `/admin/academics/` · **Actor:** Authorized academic admin. Read year and academic structure readiness

```text
[Original school shell / public navigation]
[Title: Academic overview]
[Authorized context and breadcrumb]
[Year context]
[readiness summary]
[dependencies]
[quick links]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P01-S01, AC-P01-S02, AC-P01-S03, AC-P01-S04.
- Fields and controls: AC-IN-001, AC-IN-042.
- Outputs: AC-OUT-001.
- Dialogs: none.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P02 — Class master

**Route:** `/admin/academics/classes/` · **Actor:** Authorized academic admin. Create/edit/archive class identity

```text
[Original school shell / public navigation]
[Title: Class master]
[Authorized context and breadcrumb]
[List]
[class form]
[level order]
[dependency history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P02-S01, AC-P02-S02, AC-P02-S03, AC-P02-S04.
- Fields and controls: AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-002.
- Dialogs: AC-DLG-01, AC-DLG-02.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P03 — Sections, shifts and groups

**Route:** `/admin/academics/dimensions/` · **Actor:** Authorized academic admin. Manage independent academic dimensions

```text
[Original school shell / public navigation]
[Title: Sections, shifts and groups]
[Authorized context and breadcrumb]
[Sections]
[shifts]
[groups]
[applicability]
[dependency view]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P03-S01, AC-P03-S02, AC-P03-S03, AC-P03-S04, AC-P03-S05.
- Fields and controls: AC-IN-006, AC-IN-007, AC-IN-008, AC-IN-009, AC-IN-010, AC-IN-011, AC-IN-012, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-003, AC-OUT-004.
- Dialogs: AC-DLG-03, AC-DLG-04, AC-DLG-05.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P04 — Subject master

**Route:** `/admin/academics/subjects/` · **Actor:** Authorized academic admin. Manage unique subject code and names

```text
[Original school shell / public navigation]
[Title: Subject master]
[Authorized context and breadcrumb]
[List]
[subject editor]
[reference history]
[archive]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P04-S01, AC-P04-S02, AC-P04-S03, AC-P04-S04.
- Fields and controls: AC-IN-006, AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-005.
- Dialogs: AC-DLG-06.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P05 — Yearly class-section setup

**Route:** `/admin/academics/class-sections/` · **Actor:** Authorized academic admin. Define academic combinations and physical capacity

```text
[Original school shell / public navigation]
[Title: Yearly class-section setup]
[Authorized context and breadcrumb]
[Year/class filters]
[combinations]
[create/edit]
[dependency preview]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P05-S01, AC-P05-S02, AC-P05-S03, AC-P05-S04.
- Fields and controls: AC-IN-001, AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049.
- Outputs: AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010.
- Dialogs: AC-DLG-07, AC-DLG-08.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P06 — Class-subject setup

**Route:** `/admin/academics/class-subjects/` · **Actor:** Authorized academic admin. Define subject combinations and weekly periods

```text
[Original school shell / public navigation]
[Title: Class-subject setup]
[Authorized context and breadcrumb]
[Year/medium/group filters]
[subject matrix]
[editor]
[impact preview]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P06-S01, AC-P06-S02, AC-P06-S03, AC-P06-S04.
- Fields and controls: AC-IN-001, AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-011, AC-OUT-012, AC-OUT-013.
- Dialogs: AC-DLG-09.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P07 — Classroom setup

**Route:** `/admin/academics/rooms/` · **Actor:** Authorized academic admin. Manage rooms for routines/exams

```text
[Original school shell / public navigation]
[Title: Classroom setup]
[Authorized context and breadcrumb]
[Room list]
[room editor]
[capacity]
[dependency preview]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P07-S01, AC-P07-S02, AC-P07-S03, AC-P07-S04.
- Fields and controls: AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-029, AC-IN-030, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-014, AC-OUT-015.
- Dialogs: AC-DLG-10.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P08 — Teacher assignment context

**Route:** `/admin/academics/assignments/` · **Actor:** M05 authorized academic/assignment role. View and invoke M07 canonical assignment service

```text
[Original school shell / public navigation]
[Title: Teacher assignment context]
[Authorized context and breadcrumb]
[Class section]
[compatible subjects]
[teacher assignments]
[class teacher]
[history]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P08-S01, AC-P08-S02, AC-P08-S03, AC-P08-S04, AC-P08-S05.
- Fields and controls: AC-IN-001, AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047.
- Outputs: AC-OUT-016, AC-OUT-017.
- Dialogs: AC-DLG-11, AC-DLG-12.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P09 — Annual mapping

**Route:** `/admin/academics/annual-mapping/` · **Actor:** Authorized academic admin. Preview and create target-year combinations from approved source

```text
[Original school shell / public navigation]
[Title: Annual mapping]
[Authorized context and breadcrumb]
[Source and target year]
[mapping preview]
[conflicts]
[apply outcome]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P09-S01, AC-P09-S02, AC-P09-S03, AC-P09-S04.
- Fields and controls: AC-IN-036, AC-IN-037, AC-IN-038, AC-IN-039, AC-IN-040, AC-IN-041.
- Outputs: AC-OUT-018, AC-OUT-019.
- Dialogs: AC-DLG-13.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### AC-P10 — Academic reports

**Route:** `/admin/academics/reports/` · **Actor:** Authorized reporting role. Generate authoritative structure/capacity/weekly requirement reports

```text
[Original school shell / public navigation]
[Title: Academic reports]
[Authorized context and breadcrumb]
[Filters]
[summaries]
[result tables]
[exports]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: AC-P10-S01, AC-P10-S02, AC-P10-S03, AC-P10-S04.
- Fields and controls: AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-048, AC-IN-049.
- Outputs: AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023.
- Dialogs: AC-DLG-14.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

## Dialogs and reusable behavior
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| AC-DLG-01 | AC-P02 | Class editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-02 | AC-P02 | Archive confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-03 | AC-P03 | Section | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-04 | AC-P03 | Shift | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-05 | AC-P03 | Group | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-06 | AC-P04 | Subject editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-07 | AC-P05 | Combination editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-08 | AC-P05 | Capacity adjustment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-09 | AC-P06 | Combination editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-10 | AC-P07 | Room editor | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-11 | AC-P08 | M07 assignment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-12 | AC-P08 | End assignment | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-13 | AC-P09 | Apply annual mapping | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| AC-DLG-14 | AC-P10 | Export | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

Reuse original shell/navigation, breadcrumb, form field and conditional selector, validation summary, searchable table/filter toolbar, status label, accessible modal/drawer, confirmation, pagination, private file widget and protected report controls where applicable. Every field has label/help/error; visible keyboard focus; never color-only status; accessible modal focus trap/return; no unapproved public display of private data. Common states: loading, authorized empty, no results, dependency unavailable, permission denied, invalid context, validation, stale/conflict, pending approval, success, processing error. Browser visual regression and exact original component match are pending; sketches are text-level requirements only.

## R1 supplemental explicit section/dialog placement — controlling mapping
| Section ID | Section | Input/control IDs | Output IDs |
| --- | --- | --- | --- |
| AC-P01-S01 | Year context | AC-IN-001, AC-IN-042 | — |
| AC-P01-S02 | readiness summary | — | AC-OUT-001 |
| AC-P01-S03 | dependencies | — | AC-OUT-001 |
| AC-P01-S04 | quick links | — | — |
| AC-P02-S01 | List | AC-IN-046, AC-IN-047 | AC-OUT-002 |
| AC-P02-S02 | class form | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-041 | — |
| AC-P02-S03 | level order | AC-IN-005 | AC-OUT-002 |
| AC-P02-S04 | dependency history | AC-IN-040 | — |
| AC-P03-S01 | Sections | AC-IN-006, AC-IN-007 | AC-OUT-003 |
| AC-P03-S02 | shifts | AC-IN-006, AC-IN-008, AC-IN-009, AC-IN-010 | AC-OUT-003 |
| AC-P03-S03 | groups | AC-IN-006, AC-IN-011, AC-IN-012 | AC-OUT-003 |
| AC-P03-S04 | applicability | AC-IN-046, AC-IN-047 | — |
| AC-P03-S05 | dependency view | AC-IN-040, AC-IN-041 | AC-OUT-004 |
| AC-P04-S01 | List | AC-IN-046, AC-IN-047 | AC-OUT-005 |
| AC-P04-S02 | subject editor | AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-041 | — |
| AC-P04-S03 | reference history | — | AC-OUT-005 |
| AC-P04-S04 | archive | AC-IN-006, AC-IN-040 | — |
| AC-P05-S01 | Year/class filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | — |
| AC-P05-S02 | combinations | — | AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009 |
| AC-P05-S03 | create/edit | AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-041 | — |
| AC-P05-S04 | dependency preview | AC-IN-040 | AC-OUT-010 |
| AC-P06-S01 | Year/medium/group filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047 | — |
| AC-P06-S02 | subject matrix | — | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-P06-S03 | editor | AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-041 | — |
| AC-P06-S04 | impact preview | AC-IN-040 | AC-OUT-012 |
| AC-P07-S01 | Room list | AC-IN-046, AC-IN-047 | AC-OUT-014 |
| AC-P07-S02 | room editor | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-030, AC-IN-041 | — |
| AC-P07-S03 | capacity | AC-IN-029 | AC-OUT-014 |
| AC-P07-S04 | dependency preview | AC-IN-040 | AC-OUT-015 |
| AC-P08-S01 | Class section | AC-IN-001, AC-IN-032, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047 | — |
| AC-P08-S02 | compatible subjects | AC-IN-033 | AC-OUT-016 |
| AC-P08-S03 | teacher assignments | AC-IN-031, AC-IN-034, AC-IN-035, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-P08-S04 | class teacher | AC-IN-031, AC-IN-034, AC-IN-035 | AC-OUT-016, AC-OUT-017 |
| AC-P08-S05 | history | AC-IN-040 | AC-OUT-016 |
| AC-P09-S01 | Source and target year | AC-IN-036, AC-IN-037 | — |
| AC-P09-S02 | mapping preview | AC-IN-038 | AC-OUT-018 |
| AC-P09-S03 | conflicts | — | AC-OUT-018 |
| AC-P09-S04 | apply outcome | AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-019 |
| AC-P10-S01 | Filters | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | — |
| AC-P10-S02 | summaries | — | AC-OUT-021, AC-OUT-022 |
| AC-P10-S03 | result tables | — | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |
| AC-P10-S04 | exports | AC-IN-048 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

| Dialog ID | Page | Dialog | Applicable input IDs | Applicable output IDs |
| --- | --- | --- | --- | --- |
| AC-DLG-01 | AC-P02 | Class editor | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-040, AC-IN-041 | AC-OUT-002 |
| AC-DLG-02 | AC-P02 | Archive confirmation | AC-IN-040, AC-IN-041 | AC-OUT-002 |
| AC-DLG-03 | AC-P03 | Section | AC-IN-006, AC-IN-007, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-04 | AC-P03 | Shift | AC-IN-006, AC-IN-008, AC-IN-009, AC-IN-010, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-05 | AC-P03 | Group | AC-IN-006, AC-IN-011, AC-IN-012, AC-IN-040, AC-IN-041 | AC-OUT-003, AC-OUT-004 |
| AC-DLG-06 | AC-P04 | Subject editor | AC-IN-006, AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-040, AC-IN-041 | AC-OUT-005 |
| AC-DLG-07 | AC-P05 | Combination editor | AC-IN-001, AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-040, AC-IN-041 | AC-OUT-006, AC-OUT-010 |
| AC-DLG-08 | AC-P05 | Capacity adjustment | AC-IN-022, AC-IN-040, AC-IN-041, AC-IN-049 | AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010 |
| AC-DLG-09 | AC-P06 | Combination editor | AC-IN-001, AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-040, AC-IN-041 | AC-OUT-011, AC-OUT-012, AC-OUT-013 |
| AC-DLG-10 | AC-P07 | Room editor | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-029, AC-IN-030, AC-IN-040, AC-IN-041 | AC-OUT-014, AC-OUT-015 |
| AC-DLG-11 | AC-P08 | M07 assignment | AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-DLG-12 | AC-P08 | End assignment | AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041 | AC-OUT-016, AC-OUT-017 |
| AC-DLG-13 | AC-P09 | Apply annual mapping | AC-IN-036, AC-IN-037, AC-IN-038, AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-018, AC-OUT-019 |
| AC-DLG-14 | AC-P10 | Export | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-048, AC-IN-049 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 |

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
