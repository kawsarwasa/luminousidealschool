# M13-03 — Page Structure | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page structure and section register
| Section ID | Page | Section |
| --- | --- | --- |
| CS-P01-S01 | CS-P01 | Filters |
| CS-P01-S02 | CS-P01 | versions |
| CS-P01-S03 | CS-P01 | create |
| CS-P01-S04 | CS-P01 | readiness |
| CS-P01-S05 | CS-P01 | history |
| CS-P02-S01 | CS-P02 | Version context |
| CS-P02-S02 | CS-P02 | mappings |
| CS-P02-S03 | CS-P02 | create/edit |
| CS-P02-S04 | CS-P02 | dependencies |
| CS-P03-S01 | CS-P03 | Curriculum subject context |
| CS-P03-S02 | CS-P03 | chapter list |
| CS-P03-S03 | CS-P03 | reorder |
| CS-P03-S04 | CS-P03 | edit |
| CS-P04-S01 | CS-P04 | Chapter selector |
| CS-P04-S02 | CS-P04 | topics |
| CS-P04-S03 | CS-P04 | reorder |
| CS-P04-S04 | CS-P04 | edit |
| CS-P05-S01 | CS-P05 | Year/class/subject filters |
| CS-P05-S02 | CS-P05 | list |
| CS-P05-S03 | CS-P05 | create |
| CS-P05-S04 | CS-P05 | history |
| CS-P06-S01 | CS-P06 | Context |
| CS-P06-S02 | CS-P06 | chapter/topic tree |
| CS-P06-S03 | CS-P06 | selection preview |
| CS-P06-S04 | CS-P06 | PDF |
| CS-P06-S05 | CS-P06 | save draft |
| CS-P07-S01 | CS-P07 | Review queue |
| CS-P07-S02 | CS-P07 | content preview |
| CS-P07-S03 | CS-P07 | dependencies |
| CS-P07-S04 | CS-P07 | approval/publication history |
| CS-P08-S01 | CS-P08 | Exam context |
| CS-P08-S02 | CS-P08 | compatible published versions |
| CS-P08-S03 | CS-P08 | current link |
| CS-P08-S04 | CS-P08 | history |
| CS-P09-S01 | CS-P09 | Filters |
| CS-P09-S02 | CS-P09 | chapter/topic rows |
| CS-P09-S03 | CS-P09 | syllabus preview |
| CS-P09-S04 | CS-P09 | version history |
| CS-P09-S05 | CS-P09 | export |

## Page control placement and filter applicability
| Page | Fields/control IDs (see Step 04) | Outputs (Step 05) | Filter controls |
| --- | --- | --- | --- |
| CS-P01 | CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-004, CS-IN-022, CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036 | CS-OUT-001, CS-OUT-002 | CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036 |
| CS-P02 | CS-IN-003, CS-IN-005, CS-IN-006, CS-IN-007, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-003, CS-OUT-004 | CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 |
| CS-P03 | CS-IN-005, CS-IN-008, CS-IN-009, CS-IN-010, CS-IN-011, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-005 | CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 |
| CS-P04 | CS-IN-005, CS-IN-012, CS-IN-013, CS-IN-014, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-006 | CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 |
| CS-P05 | CS-IN-008, CS-IN-015, CS-IN-016, CS-IN-017, CS-IN-021, CS-IN-022, CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 | CS-OUT-007 | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 |
| CS-P06 | CS-IN-005, CS-IN-008, CS-IN-015, CS-IN-018, CS-IN-019, CS-IN-020, CS-IN-022 | CS-OUT-008, CS-OUT-009, CS-OUT-010 | No independent list filter |
| CS-P07 | CS-IN-004, CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025, CS-IN-030, CS-IN-036 | CS-OUT-011, CS-OUT-012, CS-OUT-013, CS-OUT-014 | CS-IN-030, CS-IN-036 |
| CS-P08 | CS-IN-026, CS-IN-027, CS-IN-028, CS-IN-029 | CS-OUT-015, CS-OUT-016, CS-OUT-017 | No independent list filter |
| CS-P09 | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036, CS-IN-037 | CS-OUT-018, CS-OUT-019, CS-OUT-020 | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 |

Filters never write source data. Context selector validity changes allowed choices, not stored records. Before save, explicit preview/confirmation where required; loading, authorized empty, denied, unavailable, stale/conflict, validation failure and success are distinct.

## Dialog scope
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

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.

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


## R2 dialog namespace and applicability

| R1 historical dialog alias | R2 dialog ID | Page | Purpose |
| --- | --- | --- | --- |
| CS-D01 | CS-DLG-01 | CS-P01 | Curriculum editor |
| CS-D02 | CS-DLG-02 | CS-P02 | Subject mapping |
| CS-D03 | CS-DLG-03 | CS-P03 | Chapter editor |
| CS-D04 | CS-DLG-04 | CS-P04 | Topic editor |
| CS-D05 | CS-DLG-05 | CS-P05 | New syllabus version |
| CS-D06 | CS-DLG-06 | CS-P06 | Remove selection |
| CS-D07 | CS-DLG-07 | CS-P06 | Upload/replace PDF |
| CS-D08 | CS-DLG-08 | CS-P07 | Review decision |
| CS-D09 | CS-DLG-09 | CS-P07 | Publish |
| CS-D10 | CS-DLG-10 | CS-P07 | Supersede |
| CS-D11 | CS-DLG-11 | CS-P08 | Link confirmation |
| CS-D12 | CS-DLG-12 | CS-P09 | Export |

The old alias is historical only; decision IDs CS-D01 etc. are preserved. Filters reset dependent choices when a parent context changes, never silently switch to a different year/section. Preserve last authorized result only when it is marked stale; an unauthorized result is cleared immediately. No mutation on preview/cancel.
