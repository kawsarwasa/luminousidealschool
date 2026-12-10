# M11-03 — Page Structure | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page structure and section register
| Section ID | Page | Section |
| --- | --- | --- |
| OA-P01-S01 | OA-P01 | Announcement |
| OA-P01-S02 | OA-P01 | session window |
| OA-P01-S03 | OA-P01 | eligibility notice |
| OA-P01-S04 | OA-P01 | available application actions |
| OA-P02-S01 | OA-P02 | Session & requested class |
| OA-P02-S02 | OA-P02 | student identity |
| OA-P02-S03 | OA-P02 | primary guardian |
| OA-P02-S04 | OA-P02 | address |
| OA-P02-S05 | OA-P02 | documents |
| OA-P02-S06 | OA-P02 | declaration |
| OA-P02-S07 | OA-P02 | submit review |
| OA-P03-S01 | OA-P03 | Reference |
| OA-P03-S02 | OA-P03 | submitted time |
| OA-P03-S03 | OA-P03 | credential display |
| OA-P03-S04 | OA-P03 | save/print guidance |
| OA-P04-S01 | OA-P04 | Tracking form |
| OA-P04-S02 | OA-P04 | verified status |
| OA-P04-S03 | OA-P04 | correction instruction |
| OA-P04-S04 | OA-P04 | safe error |
| OA-P05-S01 | OA-P05 | Requested changes |
| OA-P05-S02 | OA-P05 | allowed fields |
| OA-P05-S03 | OA-P05 | replacement files |
| OA-P05-S04 | OA-P05 | declaration |
| OA-P05-S05 | OA-P05 | preview |
| OA-P06-S01 | OA-P06 | Source filter |
| OA-P06-S02 | OA-P06 | queue |
| OA-P06-S03 | OA-P06 | review links |
| OA-P06-S04 | OA-P06 | selection result controls |
| OA-P07-S01 | OA-P07 | Application lookup |
| OA-P07-S02 | OA-P07 | token metadata |
| OA-P07-S03 | OA-P07 | identity review |
| OA-P07-S04 | OA-P07 | revoke/reissue |
| OA-P08-S01 | OA-P08 | Filters |
| OA-P08-S02 | OA-P08 | status summaries |
| OA-P08-S03 | OA-P08 | rows |
| OA-P08-S04 | OA-P08 | authorized exports |

## Page control placement and filter applicability
| Page | Fields/control IDs (see Step 04) | Outputs (Step 05) | Filter controls |
| --- | --- | --- | --- |
| OA-P01 | OA-IN-001 | OA-OUT-001, OA-OUT-002 | No independent list filter |
| OA-P02 | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040 | OA-OUT-003, OA-OUT-004 | No independent list filter |
| OA-P03 | OA-IN-025, OA-IN-026, OA-IN-040, OA-IN-041 | OA-OUT-005, OA-OUT-006 | No independent list filter |
| OA-P04 | OA-IN-025, OA-IN-026 | OA-OUT-007 | No independent list filter |
| OA-P05 | OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029 | OA-OUT-008 | No independent list filter |
| OA-P06 | OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032, OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040, OA-IN-041 | OA-OUT-009, OA-OUT-010, OA-OUT-011, OA-OUT-012 | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038 |
| OA-P07 | OA-IN-025, OA-IN-027, OA-IN-032 | OA-OUT-013, OA-OUT-014 | No independent list filter |
| OA-P08 | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039 | OA-OUT-015, OA-OUT-016, OA-OUT-017, OA-OUT-018 | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038 |

Filters never write source data. Context selector validity changes allowed choices, not stored records. Before save, explicit preview/confirmation where required; loading, authorized empty, denied, unavailable, stale/conflict, validation failure and success are distinct.

## Dialog scope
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

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.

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


## R2 dialog namespace and applicability

| R1 historical dialog alias | R2 dialog ID | Page | Purpose |
| --- | --- | --- | --- |
| OA-D01 | OA-DLG-01 | OA-P02 | Review submission |
| OA-D02 | OA-DLG-02 | OA-P02 | Upload failure |
| OA-D03 | OA-DLG-03 | OA-P03 | Confirm saved credential |
| OA-D04 | OA-DLG-04 | OA-P04 | End tracking session |
| OA-D05 | OA-DLG-05 | OA-P05 | Confirm correction |
| OA-D06 | OA-DLG-06 | OA-P06 | Selection import preview |
| OA-D07 | OA-DLG-07 | OA-P07 | Reissue |
| OA-D08 | OA-DLG-08 | OA-P07 | Revoke |
| OA-D09 | OA-DLG-09 | OA-P08 | Export confirmation |

The old alias is historical only; decision IDs OA-D01 etc. are preserved. Filters reset dependent choices when a parent context changes, never silently switch to a different year/section. Preserve last authorized result only when it is marked stale; an unauthorized result is cleared immediately. No mutation on preview/cancel.
