# Historical R1 validation report — superseded current status by R2 review

Original R1 results below are preserved for audit; the historical GitHub blocker is resolved at 0282cfdb395dfba26ead620bd5f94e8623add9a5. No old reported test is represented as newly executed.

# M11–M13 — Static validation and quality review

| Module | Check | Actual outcome |
| --- | --- | --- |
| M11 | ten markdown files | PASS |
| M11 | unique function IDs | PASS |
| M11 | unique input IDs | PASS |
| M11 | unique output IDs | PASS |
| M11 | unique rule IDs | PASS |
| M11 | unique contract IDs | PASS |
| M11 | all functions reference known pages | PASS |
| M11 | all inputs reference known pages | PASS |
| M11 | all outputs reference known pages | PASS |
| M11 | each page has at least one function and output | PASS |
| M11 | every rule fixture present | PASS |
| M11 | every function fixture present | PASS |
| M11 | all proposal references resolve | PASS |
| M11 | all section IDs unique | PASS |
| M11 | all dialog IDs unique | PASS |
| M11 | all final spec internal step links exist | PASS |
| M11 | register IDs present: 01_Function_List | PASS |
| M11 | register IDs present: 04_Input_Specification | PASS |
| M11 | register IDs present: 05_Output_Specification | PASS |
| M11 | register IDs present: 06_Business_Rules | PASS |
| M11 | register IDs present: 07_Module_Integration | PASS |
| M11 | register IDs present: 08_Database_Mapping | PASS |
| M12 | ten markdown files | PASS |
| M12 | unique function IDs | PASS |
| M12 | unique input IDs | PASS |
| M12 | unique output IDs | PASS |
| M12 | unique rule IDs | PASS |
| M12 | unique contract IDs | PASS |
| M12 | all functions reference known pages | PASS |
| M12 | all inputs reference known pages | PASS |
| M12 | all outputs reference known pages | PASS |
| M12 | each page has at least one function and output | PASS |
| M12 | every rule fixture present | PASS |
| M12 | every function fixture present | PASS |
| M12 | all proposal references resolve | PASS |
| M12 | all section IDs unique | PASS |
| M12 | all dialog IDs unique | PASS |
| M12 | all final spec internal step links exist | PASS |
| M12 | register IDs present: 01_Function_List | PASS |
| M12 | register IDs present: 04_Input_Specification | PASS |
| M12 | register IDs present: 05_Output_Specification | PASS |
| M12 | register IDs present: 06_Business_Rules | PASS |
| M12 | register IDs present: 07_Module_Integration | PASS |
| M12 | register IDs present: 08_Database_Mapping | PASS |
| M13 | ten markdown files | PASS |
| M13 | unique function IDs | PASS |
| M13 | unique input IDs | PASS |
| M13 | unique output IDs | PASS |
| M13 | unique rule IDs | PASS |
| M13 | unique contract IDs | PASS |
| M13 | all functions reference known pages | PASS |
| M13 | all inputs reference known pages | PASS |
| M13 | all outputs reference known pages | PASS |
| M13 | each page has at least one function and output | PASS |
| M13 | every rule fixture present | PASS |
| M13 | every function fixture present | PASS |
| M13 | all proposal references resolve | PASS |
| M13 | all section IDs unique | PASS |
| M13 | all dialog IDs unique | PASS |
| M13 | all final spec internal step links exist | PASS |
| M13 | register IDs present: 01_Function_List | PASS |
| M13 | register IDs present: 04_Input_Specification | PASS |
| M13 | register IDs present: 05_Output_Specification | PASS |
| M13 | register IDs present: 06_Business_Rules | PASS |
| M13 | register IDs present: 07_Module_Integration | PASS |
| M13 | register IDs present: 08_Database_Mapping | PASS |
| Batch | B-14 physical/aware/quota example | PASS |
| Batch | Own hold consumed preserves aware/quota | PASS |
| Batch | Capacity below occupancy/holds blocked fixture | PASS |
| Batch | All 19 decision IDs unique | PASS |
| Batch | Exactly 30 module markdown files | PASS |

These checks were executed against generated draft registers. Arithmetic checks are fixtures, not a concurrent DB/runtime test.

## M06 comparison and unresolved depth
M06 approved final baseline: 40 functions, 11 pages, 57 sections, 88 inputs, 56 outputs, 302 rules across categories, 18 integration contracts/event families, 20 DB object designs, 256 planned tests and 84 findings/decisions. M11–M13 are new, different-scope modules; counts alone do not determine quality. This package has complete ten-step file structure, real module-specific rules/fixtures and page-level ID traceability, baseline master DB objects and candidate changes, but includes supplemental explicit section/dialog field placement; still lacks independent line-by-line semantic audit, detailed permission/action registry, exhaustive DB column/FK/index normalization and API/event/request schemas. It is **R1 review draft**, not independently verified M06 quality parity or implementation readiness.

## Blocking findings
- GitHub previous M07–M10 checkpoint cannot be uploaded from this local runtime (git ls-remote failed DNS resolution; connector does not read local ZIP bytes directly). Existing HEAD remains the verified reference until a new connector read proves otherwise. No partial remote commit created.
- M11–M13 final acceptance and checkpoint remain pending. Latest instruction to finish and push does not establish approval of unseen proposed decisions; existing explicit acceptance gate retained.
- Proposed DB extensions (declaration evidence, academic status/applicability/preview, curriculum review/provenance/publication) need STEP00.06 normalization and physical designs; not migrations.
- Exact public tracking lifetime, school-specific eligibility/selection, file sizes/rates, M12 group applicability, M13 publication context and PDF-only policy remain owner/institution decisions.
- Runtime, browser visual and concurrency tests are planned only.

## Supplemental mapping checks
| Module | Executed check | Result |
| --- | --- | --- |
| M11 | all section and dialog IDs mapped | PASS |
| M11 | all page input IDs covered by section placement | PASS |
| M11 | all page output IDs covered by section placement | PASS |
| M11 | section/dialog references limited to exact page IDs | PASS |
| M12 | all section and dialog IDs mapped | PASS |
| M12 | all page input IDs covered by section placement | PASS |
| M12 | all page output IDs covered by section placement | PASS |
| M12 | section/dialog references limited to exact page IDs | PASS |
| M13 | all section and dialog IDs mapped | PASS |
| M13 | all page input IDs covered by section placement | PASS |
| M13 | all page output IDs covered by section placement | PASS |
| M13 | section/dialog references limited to exact page IDs | PASS |

These are structural ID-coverage checks, not independent semantic verification. Correction UI reuses exact allowlisted OA fields; token, placement, decision and immutable identity fields cannot be edited.
