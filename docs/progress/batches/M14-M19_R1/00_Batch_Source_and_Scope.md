# STEP 00.04 — M14–M19 batch source and scope register

**Baseline:** verified `main` checkpoint `96e4026b7139552f9f78a011ad9fa3681c398ec6`; STEP 00.03 accepted, 13/27 requirements modules. Owner authorized six-module batch without step approvals. This is local initial design only, no push before Final Acceptance. Master SRS/DB and original roadmap remain authoritative; only latest explicit owner decisions supersede conflicting older drafts.

- [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md): M14–M19 scope lines 248–354; routine and ID table definitions lines 1913–2142, question/paper table families from 2143 onward.
- [Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/roadmap/README.md); [batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md); [M11–M13 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/progress/batches/M11-M13_R2/ACCEPTANCE.md); [M07–M10 acceptance](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/progress/batches/M07-M10_R3/ACCEPTANCE.md).
- [M07 integration](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M07_Teacher_Management/07_Module_Integration.md) TC-INT-009/010/011; [M09 integration](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M09_HR_Management/07_Module_Integration.md) HR-INT-005/007 and B-05; [M12 integration](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M12_Class_Subject_Management/07_Module_Integration.md) AC-INT-008/009; [M13 integration](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M13_Curriculum_Syllabus/07_Module_Integration.md) CS-INT-005/006/007.
- M16 override: Printable ID Card Generator. The older master RFID alternative heading is superseded by the owner-approved scope in Architecture, AI Master Prompt and tracker. Only id_card_templates and issued_id_cards proposed baseline; no RFID tables/devices/scans/attendance.
- M04 weekday is zero-based Mon=0..Sun=6, not ISO. B-05 requires explicit teacher availability and workload policy, no implicit unlimited; approved leave flags future impact, not a rewrite. AC-D05 weekly NULL unknown differs from explicit zero; AC-D03 NULL group is not wildcard.
- M17 pins exact approved M13 curriculum/chapter/topic; M18/19 use approved bank versions; question identity and approved version are distinct. M20 owns real exam context and exact syllabus link. M20 is not accepted yet; service unavailable is a blocker, never fabricate exam rows.
- M18 owns manual and generated paper lifecycle; M19 only selects existing approved versions under constraints. M14 owns manual and generated routine lifecycle; M15 generates proposals only. No AI generation, no automatic publish.

## Initial draft inventory
| Module | Name | Functions | Pages | Sections | Draft steps | Remaining steps |
| --- | --- | --- | --- | --- | --- | --- |
| M14 | Manual Class Routine | 29 | 7 | 28 | 3 | 7 |
| M15 | Automatic Class Routine | 26 | 7 | 28 | 3 | 7 |
| M16 | Printable ID Card Generator | 23 | 7 | 28 | 3 | 7 |
| M17 | Question Bank | 29 | 8 | 32 | 3 | 7 |
| M18 | Manual Question Paper Builder | 25 | 7 | 28 | 3 | 7 |
| M19 | Automatic Question Generator | 30 | 8 | 32 | 3 | 7 |

## Work order (one batch, not separate approval requests)

Reconcile M14/M15 shared service first; M16 identity/template scope in parallel; M17 question version and hierarchy before M18/M19 paper ownership and generation constraints. Use proposed interface only for future M20. Complete Step04 input register (retain QB-001–030), Step05 output registry, Step06 business rules, Step07 integration, Step08 logical DB mapping, Step09 wireframes, Step10 consolidated specification for each module. Run cross-module traceability and deep review at batch level. No source changes.


R1: initial 18 files retained with status updated; remaining 42 generated as detailed candidates. Verified current GitHub HEAD 96e4026b7139552f9f78a011ad9fa3681c398ec6.
