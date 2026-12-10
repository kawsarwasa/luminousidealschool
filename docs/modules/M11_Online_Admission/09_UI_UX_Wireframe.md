# M11-09 — UI UX Wireframe | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Visual baseline — binding original design
Preserve existing `index.html`, `dashboard.html`, CSS cascade and `assets/school-logo.svg`. Original effective public navy #0A2256, blue #0B438A, red #CF0B2B, gold #FFD413; serif headings, Arial/Helvetica body. Dashboard navy #052E75, blue #084BA0, red #E20B24, gold #FFCF00, background #F4F6FA, existing radius/spacing/breakpoints. Preserve original mobile drawer at <=720px, public breakpoints and actual original CSS over illustrative sketches. No replacement theme.

## Page-level wireframes
### OA-P01 — Admission landing

**Route:** `/admission/` · **Actor:** Public. Read approved public session and class choices only

```text
[Original school shell / public navigation]
[Title: Admission landing]
[Authorized context and breadcrumb]
[Announcement]
[session window]
[eligibility notice]
[available application actions]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P01-S01, OA-P01-S02, OA-P01-S03, OA-P01-S04.
- Fields and controls: OA-IN-001.
- Outputs: OA-OUT-001, OA-OUT-002.
- Dialogs: none.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P02 — Online application

**Route:** `/admission/apply/` · **Actor:** Public. Submit a complete application snapshot to M10

```text
[Original school shell / public navigation]
[Title: Online application]
[Authorized context and breadcrumb]
[Session & requested class]
[student identity]
[primary guardian]
[address]
[documents]
[declaration]
[submit review]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P02-S01, OA-P02-S02, OA-P02-S03, OA-P02-S04, OA-P02-S05, OA-P02-S06, OA-P02-S07.
- Fields and controls: OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040.
- Outputs: OA-OUT-003, OA-OUT-004.
- Dialogs: OA-DLG-01, OA-DLG-02.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P03 — Submission receipt

**Route:** `/admission/receipt/` · **Actor:** Applicant session. One-time receipt and tracking credential delivery

```text
[Original school shell / public navigation]
[Title: Submission receipt]
[Authorized context and breadcrumb]
[Reference]
[submitted time]
[credential display]
[save/print guidance]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P03-S01, OA-P03-S02, OA-P03-S03, OA-P03-S04.
- Fields and controls: OA-IN-025, OA-IN-026, OA-IN-040, OA-IN-041.
- Outputs: OA-OUT-005, OA-OUT-006.
- Dialogs: OA-DLG-03.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P04 — Secure tracking

**Route:** `/admission/track/` · **Actor:** Public / verified applicant. Authenticate with reference plus secret; display only own allowlisted status

```text
[Original school shell / public navigation]
[Title: Secure tracking]
[Authorized context and breadcrumb]
[Tracking form]
[verified status]
[correction instruction]
[safe error]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P04-S01, OA-P04-S02, OA-P04-S03, OA-P04-S04.
- Fields and controls: OA-IN-025, OA-IN-026.
- Outputs: OA-OUT-007.
- Dialogs: OA-DLG-04.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P05 — Correction submission

**Route:** `/admission/correct/` · **Actor:** Verified applicant. Submit replacement data only when authorized for current revision

```text
[Original school shell / public navigation]
[Title: Correction submission]
[Authorized context and breadcrumb]
[Requested changes]
[allowed fields]
[replacement files]
[declaration]
[preview]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P05-S01, OA-P05-S02, OA-P05-S03, OA-P05-S04, OA-P05-S05.
- Fields and controls: OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029.
- Outputs: OA-OUT-008.
- Dialogs: OA-DLG-05.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P06 — Online application queue

**Route:** `/admin/admission/applications/?source=ONLINE` · **Actor:** M05 authorized office. Reuse M10 list, review and decision routes; no parallel workflow

```text
[Original school shell / public navigation]
[Title: Online application queue]
[Authorized context and breadcrumb]
[Source filter]
[queue]
[review links]
[selection result controls]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P06-S01, OA-P06-S02, OA-P06-S03, OA-P06-S04.
- Fields and controls: OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032, OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040, OA-IN-041.
- Outputs: OA-OUT-009, OA-OUT-010, OA-OUT-011, OA-OUT-012.
- Dialogs: OA-DLG-06.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P07 — Tracking administration

**Route:** `/admin/admission/tracking/` · **Actor:** M05 authorized office. Manage credential revocation/reissue after identity verification

```text
[Original school shell / public navigation]
[Title: Tracking administration]
[Authorized context and breadcrumb]
[Application lookup]
[token metadata]
[identity review]
[revoke/reissue]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P07-S01, OA-P07-S02, OA-P07-S03, OA-P07-S04.
- Fields and controls: OA-IN-025, OA-IN-027, OA-IN-032.
- Outputs: OA-OUT-013, OA-OUT-014.
- Dialogs: OA-DLG-07, OA-DLG-08.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

### OA-P08 — Online admission reports

**Route:** `/admin/admission/reports/?source=ONLINE` · **Actor:** Authorized reporting role. Reuse M10 reporting service with explicit online scope

```text
[Original school shell / public navigation]
[Title: Online admission reports]
[Authorized context and breadcrumb]
[Filters]
[status summaries]
[rows]
[authorized exports]
[Current status / safe validation / allowed actions]
[Original footer or action bar]
```

- Sections: OA-P08-S01, OA-P08-S02, OA-P08-S03, OA-P08-S04.
- Fields and controls: OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039.
- Outputs: OA-OUT-015, OA-OUT-016, OA-OUT-017, OA-OUT-018.
- Dialogs: OA-DLG-09.
- Responsive: desktop uses original shell and existing table/form components; narrow screens preserve reading order, labeled controls, keyboard focus, table overflow or stacked rows; no critical action hidden. Use the supplemental explicit section/dialog placement table below; independent review and visual verification remain pending.

## Dialogs and reusable behavior
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| OA-DLG-01 | OA-P02 | Review submission | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-02 | OA-P02 | Upload failure | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-03 | OA-P03 | Confirm saved credential | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-04 | OA-P04 | End tracking session | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-05 | OA-P05 | Confirm correction | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-06 | OA-P06 | Selection import preview | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-07 | OA-P07 | Reissue | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-08 | OA-P07 | Revoke | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-09 | OA-P08 | Export confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

Reuse original shell/navigation, breadcrumb, form field and conditional selector, validation summary, searchable table/filter toolbar, status label, accessible modal/drawer, confirmation, pagination, private file widget and protected report controls where applicable. Every field has label/help/error; visible keyboard focus; never color-only status; accessible modal focus trap/return; no unapproved public display of private data. Common states: loading, authorized empty, no results, dependency unavailable, permission denied, invalid context, validation, stale/conflict, pending approval, success, processing error. Browser visual regression and exact original component match are pending; sketches are text-level requirements only.

## Controlling P05 correction field mapping
OA-P05 additionally reuses OA-IN-005–021 only where explicitly authorized by the exact current-revision correction request; all other existing values remain server-controlled. The section and dialog mappings in the following supplemental register control older page-only maps.

## R1 supplemental explicit section/dialog placement — controlling mapping
| Section ID | Section | Input/control IDs | Output IDs |
| --- | --- | --- | --- |
| OA-P01-S01 | Announcement | — | OA-OUT-002 |
| OA-P01-S02 | session window | OA-IN-001 | OA-OUT-001 |
| OA-P01-S03 | eligibility notice | — | OA-OUT-002 |
| OA-P01-S04 | available application actions | — | OA-OUT-001 |
| OA-P02-S01 | Session & requested class | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-040 | — |
| OA-P02-S02 | student identity | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-013 | — |
| OA-P02-S03 | primary guardian | OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019 | — |
| OA-P02-S04 | address | OA-IN-011, OA-IN-012 | — |
| OA-P02-S05 | documents | OA-IN-020, OA-IN-021 | OA-OUT-004 |
| OA-P02-S06 | declaration | OA-IN-022, OA-IN-023 | — |
| OA-P02-S07 | submit review | OA-IN-024 | OA-OUT-003 |
| OA-P03-S01 | Reference | OA-IN-025 | OA-OUT-005 |
| OA-P03-S02 | submitted time | OA-IN-040, OA-IN-041 | OA-OUT-005 |
| OA-P03-S03 | credential display | OA-IN-026 | OA-OUT-006 |
| OA-P03-S04 | save/print guidance | — | OA-OUT-005 |
| OA-P04-S01 | Tracking form | OA-IN-025, OA-IN-026 | — |
| OA-P04-S02 | verified status | — | OA-OUT-007 |
| OA-P04-S03 | correction instruction | — | OA-OUT-007 |
| OA-P04-S04 | safe error | — | OA-OUT-007 |
| OA-P05-S01 | Requested changes | OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-P05-S02 | allowed fields | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019 | OA-OUT-008 |
| OA-P05-S03 | replacement files | OA-IN-010, OA-IN-020, OA-IN-021 | OA-OUT-008 |
| OA-P05-S04 | declaration | OA-IN-022, OA-IN-023 | — |
| OA-P05-S05 | preview | OA-IN-024 | OA-OUT-008 |
| OA-P06-S01 | Source filter | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040 | OA-OUT-009 |
| OA-P06-S02 | queue | OA-IN-041 | OA-OUT-009 |
| OA-P06-S03 | review links | OA-IN-028, OA-IN-032 | OA-OUT-010, OA-OUT-012 |
| OA-P06-S04 | selection result controls | OA-IN-030, OA-IN-031 | OA-OUT-011 |
| OA-P07-S01 | Application lookup | OA-IN-025 | OA-OUT-013 |
| OA-P07-S02 | token metadata | OA-IN-027 | OA-OUT-013 |
| OA-P07-S03 | identity review | OA-IN-032 | OA-OUT-014 |
| OA-P07-S04 | revoke/reissue | — | OA-OUT-014 |
| OA-P08-S01 | Filters | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038 | — |
| OA-P08-S02 | status summaries | — | OA-OUT-015, OA-OUT-018 |
| OA-P08-S03 | rows | — | OA-OUT-016, OA-OUT-017 |
| OA-P08-S04 | authorized exports | OA-IN-039 | OA-OUT-016, OA-OUT-017 |

| Dialog ID | Page | Dialog | Applicable input IDs | Applicable output IDs |
| --- | --- | --- | --- | --- |
| OA-DLG-01 | OA-P02 | Review submission | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040 | OA-OUT-003 |
| OA-DLG-02 | OA-P02 | Upload failure | OA-IN-010, OA-IN-020, OA-IN-021 | OA-OUT-004 |
| OA-DLG-03 | OA-P03 | Confirm saved credential | OA-IN-025, OA-IN-026 | OA-OUT-005, OA-OUT-006 |
| OA-DLG-04 | OA-P04 | End tracking session | — | OA-OUT-007 |
| OA-DLG-05 | OA-P05 | Confirm correction | OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-DLG-06 | OA-P06 | Selection import preview | OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032 | OA-OUT-011 |
| OA-DLG-07 | OA-P07 | Reissue | OA-IN-025, OA-IN-027, OA-IN-032 | OA-OUT-014 |
| OA-DLG-08 | OA-P07 | Revoke | OA-IN-025, OA-IN-032 | OA-OUT-014 |
| OA-DLG-09 | OA-P08 | Export confirmation | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039 | OA-OUT-016, OA-OUT-017 |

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
