# M12-03 — Page Structure | Class & Subject Management

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page structure and section register
| Section ID | Page | Section |
| --- | --- | --- |
| AC-P01-S01 | AC-P01 | Year context |
| AC-P01-S02 | AC-P01 | readiness summary |
| AC-P01-S03 | AC-P01 | dependencies |
| AC-P01-S04 | AC-P01 | quick links |
| AC-P02-S01 | AC-P02 | List |
| AC-P02-S02 | AC-P02 | class form |
| AC-P02-S03 | AC-P02 | level order |
| AC-P02-S04 | AC-P02 | dependency history |
| AC-P03-S01 | AC-P03 | Sections |
| AC-P03-S02 | AC-P03 | shifts |
| AC-P03-S03 | AC-P03 | groups |
| AC-P03-S04 | AC-P03 | applicability |
| AC-P03-S05 | AC-P03 | dependency view |
| AC-P04-S01 | AC-P04 | List |
| AC-P04-S02 | AC-P04 | subject editor |
| AC-P04-S03 | AC-P04 | reference history |
| AC-P04-S04 | AC-P04 | archive |
| AC-P05-S01 | AC-P05 | Year/class filters |
| AC-P05-S02 | AC-P05 | combinations |
| AC-P05-S03 | AC-P05 | create/edit |
| AC-P05-S04 | AC-P05 | dependency preview |
| AC-P06-S01 | AC-P06 | Year/medium/group filters |
| AC-P06-S02 | AC-P06 | subject matrix |
| AC-P06-S03 | AC-P06 | editor |
| AC-P06-S04 | AC-P06 | impact preview |
| AC-P07-S01 | AC-P07 | Room list |
| AC-P07-S02 | AC-P07 | room editor |
| AC-P07-S03 | AC-P07 | capacity |
| AC-P07-S04 | AC-P07 | dependency preview |
| AC-P08-S01 | AC-P08 | Class section |
| AC-P08-S02 | AC-P08 | compatible subjects |
| AC-P08-S03 | AC-P08 | teacher assignments |
| AC-P08-S04 | AC-P08 | class teacher |
| AC-P08-S05 | AC-P08 | history |
| AC-P09-S01 | AC-P09 | Source and target year |
| AC-P09-S02 | AC-P09 | mapping preview |
| AC-P09-S03 | AC-P09 | conflicts |
| AC-P09-S04 | AC-P09 | apply outcome |
| AC-P10-S01 | AC-P10 | Filters |
| AC-P10-S02 | AC-P10 | summaries |
| AC-P10-S03 | AC-P10 | result tables |
| AC-P10-S04 | AC-P10 | exports |

## Page control placement and filter applicability
| Page | Fields/control IDs (see Step 04) | Outputs (Step 05) | Filter controls |
| --- | --- | --- | --- |
| AC-P01 | AC-IN-001, AC-IN-042 | AC-OUT-001 | AC-IN-042 |
| AC-P02 | AC-IN-002, AC-IN-003, AC-IN-004, AC-IN-005, AC-IN-006, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-002 | AC-IN-046, AC-IN-047 |
| AC-P03 | AC-IN-006, AC-IN-007, AC-IN-008, AC-IN-009, AC-IN-010, AC-IN-011, AC-IN-012, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-003, AC-OUT-004 | AC-IN-046, AC-IN-047 |
| AC-P04 | AC-IN-006, AC-IN-013, AC-IN-014, AC-IN-015, AC-IN-016, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-005 | AC-IN-046, AC-IN-047 |
| AC-P05 | AC-IN-001, AC-IN-017, AC-IN-018, AC-IN-019, AC-IN-020, AC-IN-021, AC-IN-022, AC-IN-023, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 | AC-OUT-006, AC-OUT-007, AC-OUT-008, AC-OUT-009, AC-OUT-010 | AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 |
| AC-P06 | AC-IN-001, AC-IN-017, AC-IN-020, AC-IN-021, AC-IN-024, AC-IN-025, AC-IN-026, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047 | AC-OUT-011, AC-OUT-012, AC-OUT-013 | AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-046, AC-IN-047 |
| AC-P07 | AC-IN-006, AC-IN-027, AC-IN-028, AC-IN-029, AC-IN-030, AC-IN-040, AC-IN-041, AC-IN-046, AC-IN-047 | AC-OUT-014, AC-OUT-015 | AC-IN-046, AC-IN-047 |
| AC-P08 | AC-IN-001, AC-IN-031, AC-IN-032, AC-IN-033, AC-IN-034, AC-IN-035, AC-IN-040, AC-IN-041, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047 | AC-OUT-016, AC-OUT-017 | AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047 |
| AC-P09 | AC-IN-036, AC-IN-037, AC-IN-038, AC-IN-039, AC-IN-040, AC-IN-041 | AC-OUT-018, AC-OUT-019 | No independent list filter |
| AC-P10 | AC-IN-001, AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-048, AC-IN-049 | AC-OUT-020, AC-OUT-021, AC-OUT-022, AC-OUT-023 | AC-IN-042, AC-IN-043, AC-IN-044, AC-IN-045, AC-IN-046, AC-IN-047, AC-IN-049 |

Filters never write source data. Context selector validity changes allowed choices, not stored records. Before save, explicit preview/confirmation where required; loading, authorized empty, denied, unavailable, stale/conflict, validation failure and success are distinct.

## Dialog scope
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

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.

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


## R2 dialog namespace and applicability

| R1 historical dialog alias | R2 dialog ID | Page | Purpose |
| --- | --- | --- | --- |
| AC-D01 | AC-DLG-01 | AC-P02 | Class editor |
| AC-D02 | AC-DLG-02 | AC-P02 | Archive confirmation |
| AC-D03 | AC-DLG-03 | AC-P03 | Section |
| AC-D04 | AC-DLG-04 | AC-P03 | Shift |
| AC-D05 | AC-DLG-05 | AC-P03 | Group |
| AC-D06 | AC-DLG-06 | AC-P04 | Subject editor |
| AC-D07 | AC-DLG-07 | AC-P05 | Combination editor |
| AC-D08 | AC-DLG-08 | AC-P05 | Capacity adjustment |
| AC-D09 | AC-DLG-09 | AC-P06 | Combination editor |
| AC-D10 | AC-DLG-10 | AC-P07 | Room editor |
| AC-D11 | AC-DLG-11 | AC-P08 | M07 assignment |
| AC-D12 | AC-DLG-12 | AC-P08 | End assignment |
| AC-D13 | AC-DLG-13 | AC-P09 | Apply annual mapping |
| AC-D14 | AC-DLG-14 | AC-P10 | Export |

The old alias is historical only; decision IDs AC-D01 etc. are preserved. Filters reset dependent choices when a parent context changes, never silently switch to a different year/section. Preserve last authorized result only when it is marked stale; an unauthorized result is cleared immediately. No mutation on preview/cancel.
