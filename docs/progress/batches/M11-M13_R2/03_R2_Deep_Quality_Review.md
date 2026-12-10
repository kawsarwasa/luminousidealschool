# M11–M13 R2 — Deep quality review and change log

Status: requirements/design review candidate, not accepted. The previous M07–M10 checkpoint is verified on GitHub main at `0282cfdb395dfba26ead620bd5f94e8623add9a5`. This R2 is local only; no source code, migrations, runtime tests or draft push.

## Actual findings and changes
| Finding | R1 problem / gap | R2 correction | Limit |
|---|---|---|---|
| R2-01 | Dialog IDs collided with decision IDs | Separate DLG namespace across inventory, structure, wireframe and consolidation; keep all decision IDs stable | Historical aliases only |
| R2-02 | Stale predecessor checkpoint status | All 30 module headers identify verified M07–M10 commit | M11–M13 still unaccepted |
| R2-03 | Permission register too coarse | 97 function-specific candidate action rows, exact owner/context and guard | Final M05 action names/role assignments STEP00.07 |
| R2-04 | Contract descriptions lacked concrete operation fields | 15 typed operation request/response contracts and lock/failure details | Endpoint types/event registry implementation later |
| R2-05 | Shared M10 schema risk | Explicit accepted owner precedence and token columns/index/serialization | Credential policy/implementation still open |
| R2-06 | Academic FK targets implicit | Explicit Master FK targets, null-safe uniqueness, candidate indexes | 00.06 physical dictionary |
| R2-07 | Curriculum FK targets implicit | Exact ancestry/FK mapping, version and publish constraints | 00.06 plus M20 decision |
| R2-08 | Decision solutions not fully operational | All 19 have concrete enforcement, function refs, and acceptance examples | School-specific settings not invented |
| R2-09 | UI state/filters, trust boundaries underdefined | Explicit state matrix and field/response controls | Browser tests not run |
| R2-10 | Capacity & approval/version edge cases | Reconciled B-11/B-14/B-16, own hold example, immutable source projection | Real concurrency/runtime tests pending |

## M06 quality standard comparison
M06 10-step structure, stable ID linkage, explicit owner, historical invariants, request/response, DB and permissions are the comparison baseline. R2 adds concrete action matrices, namespace reconciliation, typed operations, FK/constraint guidance and decision-level acceptance fixtures. Original 97 functions, 127 inputs, 61 outputs, 106 business rules, 31 integration contracts and 203 planned tests preserved. M06 has 302 total rules and 256 tests for a different scope; counts do not establish parity. R2 does not claim exhaustive independent semantic verification, all 26 module-by-module mappings, complete physical dictionary, approved exact permissions, visual comparison or runtime tests. Those remain 00.06/00.07 and subsequent approved implementation gates; do not treat R2 as technical acceptance.

## Actual R2 static checks
| Check | Result |
| --- | --- |
| M11: 9 distinct dialog IDs | PASS |
| M11: all function rows extracted | PASS |
| OA-F-001 action classification | PASS |
| OA-F-002 action classification | PASS |
| OA-F-003 action classification | PASS |
| OA-F-004 action classification | PASS |
| OA-F-005 action classification | PASS |
| OA-F-006 action classification | PASS |
| OA-F-007 action classification | PASS |
| OA-F-008 action classification | PASS |
| OA-F-009 action classification | PASS |
| OA-F-010 action classification | PASS |
| OA-F-011 action classification | PASS |
| OA-F-012 action classification | PASS |
| OA-F-013 action classification | PASS |
| OA-F-014 action classification | PASS |
| OA-F-015 action classification | PASS |
| OA-F-016 action classification | PASS |
| OA-F-017 action classification | PASS |
| OA-F-018 action classification | PASS |
| OA-F-019 action classification | PASS |
| OA-F-020 action classification | PASS |
| OA-F-021 action classification | PASS |
| OA-F-022 action classification | PASS |
| OA-F-023 action classification | PASS |
| OA-F-024 action classification | PASS |
| OA-F-025 action classification | PASS |
| OA-F-026 action classification | PASS |
| OA-F-027 action classification | PASS |
| OA-F-028 action classification | PASS |
| M12: 14 distinct dialog IDs | PASS |
| M12: all function rows extracted | PASS |
| AC-F-001 action classification | PASS |
| AC-F-002 action classification | PASS |
| AC-F-003 action classification | PASS |
| AC-F-004 action classification | PASS |
| AC-F-005 action classification | PASS |
| AC-F-006 action classification | PASS |
| AC-F-007 action classification | PASS |
| AC-F-008 action classification | PASS |
| AC-F-009 action classification | PASS |
| AC-F-010 action classification | PASS |
| AC-F-011 action classification | PASS |
| AC-F-012 action classification | PASS |
| AC-F-013 action classification | PASS |
| AC-F-014 action classification | PASS |
| AC-F-015 action classification | PASS |
| AC-F-016 action classification | PASS |
| AC-F-017 action classification | PASS |
| AC-F-018 action classification | PASS |
| AC-F-019 action classification | PASS |
| AC-F-020 action classification | PASS |
| AC-F-021 action classification | PASS |
| AC-F-022 action classification | PASS |
| AC-F-023 action classification | PASS |
| AC-F-024 action classification | PASS |
| AC-F-025 action classification | PASS |
| AC-F-026 action classification | PASS |
| AC-F-027 action classification | PASS |
| AC-F-028 action classification | PASS |
| AC-F-029 action classification | PASS |
| AC-F-030 action classification | PASS |
| AC-F-031 action classification | PASS |
| AC-F-032 action classification | PASS |
| AC-F-033 action classification | PASS |
| AC-F-034 action classification | PASS |
| AC-F-035 action classification | PASS |
| M13: 12 distinct dialog IDs | PASS |
| M13: all function rows extracted | PASS |
| CS-F-001 action classification | PASS |
| CS-F-002 action classification | PASS |
| CS-F-003 action classification | PASS |
| CS-F-004 action classification | PASS |
| CS-F-005 action classification | PASS |
| CS-F-006 action classification | PASS |
| CS-F-007 action classification | PASS |
| CS-F-008 action classification | PASS |
| CS-F-009 action classification | PASS |
| CS-F-010 action classification | PASS |
| CS-F-011 action classification | PASS |
| CS-F-012 action classification | PASS |
| CS-F-013 action classification | PASS |
| CS-F-014 action classification | PASS |
| CS-F-015 action classification | PASS |
| CS-F-016 action classification | PASS |
| CS-F-017 action classification | PASS |
| CS-F-018 action classification | PASS |
| CS-F-019 action classification | PASS |
| CS-F-020 action classification | PASS |
| CS-F-021 action classification | PASS |
| CS-F-022 action classification | PASS |
| CS-F-023 action classification | PASS |
| CS-F-024 action classification | PASS |
| CS-F-025 action classification | PASS |
| CS-F-026 action classification | PASS |
| CS-F-027 action classification | PASS |
| CS-F-028 action classification | PASS |
| CS-F-029 action classification | PASS |
| CS-F-030 action classification | PASS |
| CS-F-031 action classification | PASS |
| CS-F-032 action classification | PASS |
| CS-F-033 action classification | PASS |
| CS-F-034 action classification | PASS |
| M11 exactly 10 files | PASS |
| M11_Online_Admission/07_Module_Integration.md changed | PASS |
| 07_Module_Integration.md preserved OA-F-\d{3} | PASS |
| 07_Module_Integration.md preserved OA-IN-\d{3} | PASS |
| 07_Module_Integration.md preserved OA-OUT-\d{3} | PASS |
| 07_Module_Integration.md preserved OA-BR-\d{3} | PASS |
| 07_Module_Integration.md preserved OA-INT-\d{3} | PASS |
| 07_Module_Integration.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/05_Output_Specification.md changed | PASS |
| 05_Output_Specification.md preserved OA-F-\d{3} | PASS |
| 05_Output_Specification.md preserved OA-IN-\d{3} | PASS |
| 05_Output_Specification.md preserved OA-OUT-\d{3} | PASS |
| 05_Output_Specification.md preserved OA-BR-\d{3} | PASS |
| 05_Output_Specification.md preserved OA-INT-\d{3} | PASS |
| 05_Output_Specification.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/03_Page_Structure.md changed | PASS |
| 03_Page_Structure.md preserved OA-F-\d{3} | PASS |
| 03_Page_Structure.md preserved OA-IN-\d{3} | PASS |
| 03_Page_Structure.md preserved OA-OUT-\d{3} | PASS |
| 03_Page_Structure.md preserved OA-BR-\d{3} | PASS |
| 03_Page_Structure.md preserved OA-INT-\d{3} | PASS |
| 03_Page_Structure.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/02_Page_Inventory.md changed | PASS |
| 02_Page_Inventory.md preserved OA-F-\d{3} | PASS |
| 02_Page_Inventory.md preserved OA-IN-\d{3} | PASS |
| 02_Page_Inventory.md preserved OA-OUT-\d{3} | PASS |
| 02_Page_Inventory.md preserved OA-BR-\d{3} | PASS |
| 02_Page_Inventory.md preserved OA-INT-\d{3} | PASS |
| 02_Page_Inventory.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/01_Function_List.md changed | PASS |
| 01_Function_List.md preserved OA-F-\d{3} | PASS |
| 01_Function_List.md preserved OA-IN-\d{3} | PASS |
| 01_Function_List.md preserved OA-OUT-\d{3} | PASS |
| 01_Function_List.md preserved OA-BR-\d{3} | PASS |
| 01_Function_List.md preserved OA-INT-\d{3} | PASS |
| 01_Function_List.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/06_Business_Rules.md changed | PASS |
| 06_Business_Rules.md preserved OA-F-\d{3} | PASS |
| 06_Business_Rules.md preserved OA-IN-\d{3} | PASS |
| 06_Business_Rules.md preserved OA-OUT-\d{3} | PASS |
| 06_Business_Rules.md preserved OA-BR-\d{3} | PASS |
| 06_Business_Rules.md preserved OA-INT-\d{3} | PASS |
| 06_Business_Rules.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/10_Final_Specification_V1.0_DRAFT.md changed | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-F-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-IN-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-OUT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-BR-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-INT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/08_Database_Mapping.md changed | PASS |
| 08_Database_Mapping.md preserved OA-F-\d{3} | PASS |
| 08_Database_Mapping.md preserved OA-IN-\d{3} | PASS |
| 08_Database_Mapping.md preserved OA-OUT-\d{3} | PASS |
| 08_Database_Mapping.md preserved OA-BR-\d{3} | PASS |
| 08_Database_Mapping.md preserved OA-INT-\d{3} | PASS |
| 08_Database_Mapping.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/04_Input_Specification.md changed | PASS |
| 04_Input_Specification.md preserved OA-F-\d{3} | PASS |
| 04_Input_Specification.md preserved OA-IN-\d{3} | PASS |
| 04_Input_Specification.md preserved OA-OUT-\d{3} | PASS |
| 04_Input_Specification.md preserved OA-BR-\d{3} | PASS |
| 04_Input_Specification.md preserved OA-INT-\d{3} | PASS |
| 04_Input_Specification.md preserved OA-DB-\d{3} | PASS |
| M11_Online_Admission/09_UI_UX_Wireframe.md changed | PASS |
| 09_UI_UX_Wireframe.md preserved OA-F-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved OA-IN-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved OA-OUT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved OA-BR-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved OA-INT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved OA-DB-\d{3} | PASS |
| M11 decision coverage | PASS |
| M11 final decision coverage | PASS |
| M11 exact source checkpoint | PASS |
| M12 exactly 10 files | PASS |
| M12_Class_Subject_Management/07_Module_Integration.md changed | PASS |
| 07_Module_Integration.md preserved AC-F-\d{3} | PASS |
| 07_Module_Integration.md preserved AC-IN-\d{3} | PASS |
| 07_Module_Integration.md preserved AC-OUT-\d{3} | PASS |
| 07_Module_Integration.md preserved AC-BR-\d{3} | PASS |
| 07_Module_Integration.md preserved AC-INT-\d{3} | PASS |
| 07_Module_Integration.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/05_Output_Specification.md changed | PASS |
| 05_Output_Specification.md preserved AC-F-\d{3} | PASS |
| 05_Output_Specification.md preserved AC-IN-\d{3} | PASS |
| 05_Output_Specification.md preserved AC-OUT-\d{3} | PASS |
| 05_Output_Specification.md preserved AC-BR-\d{3} | PASS |
| 05_Output_Specification.md preserved AC-INT-\d{3} | PASS |
| 05_Output_Specification.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/03_Page_Structure.md changed | PASS |
| 03_Page_Structure.md preserved AC-F-\d{3} | PASS |
| 03_Page_Structure.md preserved AC-IN-\d{3} | PASS |
| 03_Page_Structure.md preserved AC-OUT-\d{3} | PASS |
| 03_Page_Structure.md preserved AC-BR-\d{3} | PASS |
| 03_Page_Structure.md preserved AC-INT-\d{3} | PASS |
| 03_Page_Structure.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/02_Page_Inventory.md changed | PASS |
| 02_Page_Inventory.md preserved AC-F-\d{3} | PASS |
| 02_Page_Inventory.md preserved AC-IN-\d{3} | PASS |
| 02_Page_Inventory.md preserved AC-OUT-\d{3} | PASS |
| 02_Page_Inventory.md preserved AC-BR-\d{3} | PASS |
| 02_Page_Inventory.md preserved AC-INT-\d{3} | PASS |
| 02_Page_Inventory.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/01_Function_List.md changed | PASS |
| 01_Function_List.md preserved AC-F-\d{3} | PASS |
| 01_Function_List.md preserved AC-IN-\d{3} | PASS |
| 01_Function_List.md preserved AC-OUT-\d{3} | PASS |
| 01_Function_List.md preserved AC-BR-\d{3} | PASS |
| 01_Function_List.md preserved AC-INT-\d{3} | PASS |
| 01_Function_List.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/06_Business_Rules.md changed | PASS |
| 06_Business_Rules.md preserved AC-F-\d{3} | PASS |
| 06_Business_Rules.md preserved AC-IN-\d{3} | PASS |
| 06_Business_Rules.md preserved AC-OUT-\d{3} | PASS |
| 06_Business_Rules.md preserved AC-BR-\d{3} | PASS |
| 06_Business_Rules.md preserved AC-INT-\d{3} | PASS |
| 06_Business_Rules.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/10_Final_Specification_V1.0_DRAFT.md changed | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-F-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-IN-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-OUT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-BR-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-INT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/08_Database_Mapping.md changed | PASS |
| 08_Database_Mapping.md preserved AC-F-\d{3} | PASS |
| 08_Database_Mapping.md preserved AC-IN-\d{3} | PASS |
| 08_Database_Mapping.md preserved AC-OUT-\d{3} | PASS |
| 08_Database_Mapping.md preserved AC-BR-\d{3} | PASS |
| 08_Database_Mapping.md preserved AC-INT-\d{3} | PASS |
| 08_Database_Mapping.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/04_Input_Specification.md changed | PASS |
| 04_Input_Specification.md preserved AC-F-\d{3} | PASS |
| 04_Input_Specification.md preserved AC-IN-\d{3} | PASS |
| 04_Input_Specification.md preserved AC-OUT-\d{3} | PASS |
| 04_Input_Specification.md preserved AC-BR-\d{3} | PASS |
| 04_Input_Specification.md preserved AC-INT-\d{3} | PASS |
| 04_Input_Specification.md preserved AC-DB-\d{3} | PASS |
| M12_Class_Subject_Management/09_UI_UX_Wireframe.md changed | PASS |
| 09_UI_UX_Wireframe.md preserved AC-F-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved AC-IN-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved AC-OUT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved AC-BR-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved AC-INT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved AC-DB-\d{3} | PASS |
| M12 decision coverage | PASS |
| M12 final decision coverage | PASS |
| M12 exact source checkpoint | PASS |
| M13 exactly 10 files | PASS |
| M13_Curriculum_Syllabus/07_Module_Integration.md changed | PASS |
| 07_Module_Integration.md preserved CS-F-\d{3} | PASS |
| 07_Module_Integration.md preserved CS-IN-\d{3} | PASS |
| 07_Module_Integration.md preserved CS-OUT-\d{3} | PASS |
| 07_Module_Integration.md preserved CS-BR-\d{3} | PASS |
| 07_Module_Integration.md preserved CS-INT-\d{3} | PASS |
| 07_Module_Integration.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/05_Output_Specification.md changed | PASS |
| 05_Output_Specification.md preserved CS-F-\d{3} | PASS |
| 05_Output_Specification.md preserved CS-IN-\d{3} | PASS |
| 05_Output_Specification.md preserved CS-OUT-\d{3} | PASS |
| 05_Output_Specification.md preserved CS-BR-\d{3} | PASS |
| 05_Output_Specification.md preserved CS-INT-\d{3} | PASS |
| 05_Output_Specification.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/03_Page_Structure.md changed | PASS |
| 03_Page_Structure.md preserved CS-F-\d{3} | PASS |
| 03_Page_Structure.md preserved CS-IN-\d{3} | PASS |
| 03_Page_Structure.md preserved CS-OUT-\d{3} | PASS |
| 03_Page_Structure.md preserved CS-BR-\d{3} | PASS |
| 03_Page_Structure.md preserved CS-INT-\d{3} | PASS |
| 03_Page_Structure.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/02_Page_Inventory.md changed | PASS |
| 02_Page_Inventory.md preserved CS-F-\d{3} | PASS |
| 02_Page_Inventory.md preserved CS-IN-\d{3} | PASS |
| 02_Page_Inventory.md preserved CS-OUT-\d{3} | PASS |
| 02_Page_Inventory.md preserved CS-BR-\d{3} | PASS |
| 02_Page_Inventory.md preserved CS-INT-\d{3} | PASS |
| 02_Page_Inventory.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/01_Function_List.md changed | PASS |
| 01_Function_List.md preserved CS-F-\d{3} | PASS |
| 01_Function_List.md preserved CS-IN-\d{3} | PASS |
| 01_Function_List.md preserved CS-OUT-\d{3} | PASS |
| 01_Function_List.md preserved CS-BR-\d{3} | PASS |
| 01_Function_List.md preserved CS-INT-\d{3} | PASS |
| 01_Function_List.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/06_Business_Rules.md changed | PASS |
| 06_Business_Rules.md preserved CS-F-\d{3} | PASS |
| 06_Business_Rules.md preserved CS-IN-\d{3} | PASS |
| 06_Business_Rules.md preserved CS-OUT-\d{3} | PASS |
| 06_Business_Rules.md preserved CS-BR-\d{3} | PASS |
| 06_Business_Rules.md preserved CS-INT-\d{3} | PASS |
| 06_Business_Rules.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/10_Final_Specification_V1.0_DRAFT.md changed | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-F-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-IN-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-OUT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-BR-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-INT-\d{3} | PASS |
| 10_Final_Specification_V1.0_DRAFT.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/08_Database_Mapping.md changed | PASS |
| 08_Database_Mapping.md preserved CS-F-\d{3} | PASS |
| 08_Database_Mapping.md preserved CS-IN-\d{3} | PASS |
| 08_Database_Mapping.md preserved CS-OUT-\d{3} | PASS |
| 08_Database_Mapping.md preserved CS-BR-\d{3} | PASS |
| 08_Database_Mapping.md preserved CS-INT-\d{3} | PASS |
| 08_Database_Mapping.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/04_Input_Specification.md changed | PASS |
| 04_Input_Specification.md preserved CS-F-\d{3} | PASS |
| 04_Input_Specification.md preserved CS-IN-\d{3} | PASS |
| 04_Input_Specification.md preserved CS-OUT-\d{3} | PASS |
| 04_Input_Specification.md preserved CS-BR-\d{3} | PASS |
| 04_Input_Specification.md preserved CS-INT-\d{3} | PASS |
| 04_Input_Specification.md preserved CS-DB-\d{3} | PASS |
| M13_Curriculum_Syllabus/09_UI_UX_Wireframe.md changed | PASS |
| 09_UI_UX_Wireframe.md preserved CS-F-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved CS-IN-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved CS-OUT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved CS-BR-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved CS-INT-\d{3} | PASS |
| 09_UI_UX_Wireframe.md preserved CS-DB-\d{3} | PASS |
| M13 decision coverage | PASS |
| M13 final decision coverage | PASS |
| M13 exact source checkpoint | PASS |
| 19 proposed decisions | PASS |
| capacity 50/35/8 and 20/12/3 | PASS |
| conversion capacity arithmetic | PASS |
| capacity threshold 42 vs 43 | PASS |

Total executed assertions: 329; all passed. These are register/ID preservation, file presence, source reference and arithmetic checks only. They are not 97 executed function tests, SQL enforcement proof or full independent semantic review. R1 83 checks are historical and not counted again as new checks.
