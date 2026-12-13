# M18-01 — Function List | Manual Question Paper Builder

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M18 owns paper lifecycle, ordered selection, rendering and approval. M19 uses same service for generated drafts. Exact approved M17 version only. No fabricated M20 exam context, no AI or student access.

**Dependencies:** M04,M05,M07,M13,M17; M20 examination foundation required before real exam linkage; M19 shares paper owner.

**Master database baseline (logical; not migration):** question_papers, paper_sections, paper_questions, paper_question_options, paper_approvals, paper_artifacts.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MP-F-001 | MP-P-01 | List paper versions | read | exam subject; set; status; search | authorized paper list | M05 confidentiality; M20 context unavailable explicitly | Unauthorized paper title/metadata hidden |
| MP-F-002 | MP-P-01 | Create paper draft | create | exact M20 exam subject; set; title | draft UUID and revision | Real authorized editable exam context required; no fabricated exam | Missing M20 returns SOURCE_UNAVAILABLE |
| MP-F-003 | MP-P-01 | Clone paper version | clone | source version; target context | new draft and provenance | Revalidate all pinned questions and target context | Source approved version unchanged |
| MP-F-004 | MP-P-02 | Resolve exam subject context | read | exam subject ID | year/class/subject/syllabus, marks/duration | M20 authoritative; CS-D05 pinned syllabus | Wrong academic context blocks |
| MP-F-005 | MP-P-02 | Configure paper header | edit | title; language; duration; template; revision | validated header | Positive duration; approved branding/template policy | Zero duration rejected |
| MP-F-006 | MP-P-02 | Configure section | edit_section | section name/type; printed/answer counts; marks | section draft | 0<=answer<=printed; no unapproved optional mark policy | Answer count greater than printed rejected |
| MP-F-007 | MP-P-02 | Edit instructions | edit | rich instructions; revision | safe instruction content | No script; consistency with section choices | Unsafe markup rejected |
| MP-F-008 | MP-P-03 | Search approved eligible bank | read | curriculum/syllabus; section/type; scope | approved eligible version candidates | M17 exact version; M13 pinned hierarchy; M05 scope | Draft question never selectable |
| MP-F-009 | MP-P-03 | Select question versions | add_questions | section; selected version IDs; revision | pinned ordered rows | Eligibility and duplicate policy across paper | Repeated question identity denied by default |
| MP-F-010 | MP-P-03 | Replace selected question | replace | paper question; new version; revision | updated ordered row | Approved compatible version, revalidate marks | Unapproved replacement rejected |
| MP-F-011 | MP-P-03 | Reorder selections | reorder | section; ordered row IDs; revision | deterministic ordering | No duplicate/missing row; stable identity | Reorder with missing ID rejected |
| MP-F-012 | MP-P-03 | Remove draft selection | remove | row; revision | updated draft | Only editable draft; no approved mutation | Approved selection cannot be removed |
| MP-F-013 | MP-P-04 | Calculate answerable marks | validate | sections; selection; optional policy | exact Decimal subtotal/total | Answerable not printed total; unequal optional blocked absent policy | 5 printed x2 answer 3 => printed10 answerable6 |
| MP-F-014 | MP-P-04 | Validate paper eligibility | validate | version; exact exam/syllabus context | blocking issues | Revalidate M17 approved versions, counts, type, duplicates | Archived for new use question blocked before approval as policy |
| MP-F-015 | MP-P-04 | Preview numbering and paper | preview | draft or approved version; view mode | numbered question-only preview | No answer leakage; section numbering deterministic | Preview numbering equals output |
| MP-F-016 | MP-P-04 | Preview answer key/marking scheme | preview_answers | version; answer permission | private key/scheme | Exact question version and option display mapping | Question-only actor denied key |
| MP-F-017 | MP-P-05 | Submit paper for review | submit | draft revision; validation fingerprint | review request | All hard checks pass; bind exact content/option order | Stale review rejected |
| MP-F-018 | MP-P-05 | Return or approve paper | review | review; decision; reason | approval evidence | No default self approval; exact approved snapshot | Edit after review blocks approval |
| MP-F-019 | MP-P-06 | Generate PDF | render | approved version; artifact type | private PDF | Pinned version; no re-read latest bank; Bengali/math layout check deferred | Header/marks/numbering match snapshot |
| MP-F-020 | MP-P-06 | Generate DOCX | render | approved version; artifact type | private DOCX | Same canonical content as PDF; no unapproved file | DOCX and PDF semantic totals match |
| MP-F-021 | MP-P-06 | Export key and scheme | export_answers | approved version; answer permission | private key/marking scheme artifact | Separate permission and artifact type | Unauthorized key download denied |
| MP-F-022 | MP-P-06 | Print/download paper | export | artifact ID; authority | private file receipt | Current authorization each request; no public raw URL | Revoked role denied download |
| MP-F-023 | MP-P-07 | Inspect historical paper | read_history | paper/version ID | pinned questions and artifacts | Immutable approved content | M17 new version does not change history |
| MP-F-024 | MP-P-07 | Create correction revision | revise | approved source; reason | new draft and lineage | No overwrite; M20 correction gate if issued | Old approved artifact remains intact |
| MP-F-025 | MP-P-07 | Report question usage | report | authorized paper/exam scope | pinned version usage | Share authorized usage back to M17; no exam fabricated | Unapproved scope not included |

Total: 25 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
