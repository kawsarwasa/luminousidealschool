# M17-01 — Function List | Question Bank

> **Owner acceptance: ACCEPTED — 2026-12-13.** The owner accepted all 60 R1 requirements/design documents and 13 decisions. Original review-candidate wording below is retained as historical evidence; references to draft/pending owner acceptance are superseded by this acceptance record. Technical findings remain open. No runtime, migration or implementation acceptance. See [Acceptance](../../progress/batches/M14-M19_R1/ACCEPTANCE.md).


**Status:** R1 FINAL REVIEW CANDIDATE / STEP 00.04, not approved and not pushed. Source: [Master SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/School_AI_Master_Prompt.txt), [M06 baseline](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md), [M14–M19 batch policy](https://github.com/kawsarwasa/luminousidealschool/blob/96e4026b7139552f9f78a011ad9fa3681c398ec6/docs/master/BATCH_DOCUMENTATION_POLICY_M14-M19.md), pinned HEAD `96e4026b7139552f9f78a011ad9fa3681c398ec6`. Original source/CSS/logo protected; proposed identifiers and page structures only. No coding, routes, migrations, runtime tests or feature expansion. Final acceptance is batch-level.

**Scope / ownership:** M17 owns question identity, immutable approved version, answers and media; M18/M19 pin approved versions. No student access, AI question generation, or external AI API. Preserve Master QB-001–030 input IDs for Step04.

**Dependencies:** M05,M07,M12,M13; M18/M19 consumers; M20/M26 future.

**Master database baseline (logical; not migration):** question_types, questions, question_versions, question_options, question_subparts, question_answers, question_stimuli, question_stimulus_links, question_media, question_sources, question_tags, question_tag_links, question_reviews.

Each action uses M05 current actor/action/object scope; the action names below are proposed logical names, not granted permissions. Mutation requests require authoritative state, expected revision and operation receipt where applicable; default deny. Examples below are planned acceptance fixtures, not test results.

| Function ID | Page ID | Function | Logical action | Input / context | Output | Enforcement | Acceptance fixture |
| --- | --- | --- | --- | --- | --- | --- | --- |
| QB-F-001 | QB-P-01 | Search question bank | read | curriculum; class; subject; chapter/topic; type; difficulty; state | scope-filtered rows | M05 class/subject permission and private question scope | Unassigned class questions excluded |
| QB-F-002 | QB-P-01 | Read exact question version | read | question ID; version ID | content preview if authorized | Do not silently use latest version | Old paper preview retains pinned version |
| QB-F-003 | QB-P-02 | Create question identity/draft | create | academic hierarchy; question type | question code and draft version | M13 approved hierarchy and M12 exact applicability | Wrong parent chain rejected |
| QB-F-004 | QB-P-02 | Edit draft content | edit | rich content; language; revision | new draft revision | Sanitize rich content; no script/unsafe external fetch | Script removed/rejected under approved policy |
| QB-F-005 | QB-P-02 | Set marks and difficulty | edit | decimal marks; allowed difficulty | validated values | Marks>0 exact Decimal; difficulty is human tag | Negative marks rejected |
| QB-F-006 | QB-P-02 | Set source and tags | edit | source/year; tags | metadata refs | Do not infer source or provenance; valid year | Invalid future/policy year flagged |
| QB-F-007 | QB-P-02 | Save optional topic association | edit | chapter/topic IDs | validated hierarchy | Topic belongs to exact chapter/version | Topic from other chapter rejected |
| QB-F-008 | QB-P-03 | Edit MCQ options | edit_components | ordered option content; correct choice | option rows | Unique order; type policy correct count; stable identities | Correct option outside list rejected |
| QB-F-009 | QB-P-03 | Edit creative/written subparts | edit_components | labels; content; marks | subparts and total | Unique labels; exact mark sum | 4+5 vs total10 fails |
| QB-F-010 | QB-P-03 | Edit answer/explanation | edit_answer | question/subpart; answer; explanation | private answer | Parent matches; distinct permission | Unauthorized answer read denied |
| QB-F-011 | QB-P-03 | Edit marking scheme | edit_answer | scheme; component refs | marking scheme draft | Consistent with exact marks and type | Scheme sum inconsistent flagged |
| QB-F-012 | QB-P-03 | Link stimulus version | edit_components | approved/referenceable stimulus ID | version-pinned link | Referenced stimulus immutable | Edit referenced stimulus blocked |
| QB-F-013 | QB-P-03 | Attach image/media | edit_media | file; purpose; revision | private media ref | Type/size/scan policy; no raw public URL | Wrong file or unscoped staged file rejected |
| QB-F-014 | QB-P-03 | Set graph/table structure | edit_components | validated structured data | renderable graph/table | Schema bounds and safe renderer; no executable payload | Invalid axes/rows rejected |
| QB-F-015 | QB-P-03 | Set math/LaTeX content | edit_components | equation markup | safe render preview | Allowlisted rendering, no shell/network | Unsafe macro rejected |
| QB-F-016 | QB-P-04 | Validate question structure | validate | version; type policy | component errors | Required components by approved type | MCQ without valid correct answer blocks |
| QB-F-017 | QB-P-04 | Preview question and answer | preview | version; authorized view type | question-only/answer preview | Answer permission separate; no draft public access | Question-only output omits answers |
| QB-F-018 | QB-P-04 | Run duplicate hint | read | content fingerprint; scope | possible duplicate candidates | Advisory, no automatic merge or approval | Duplicate hint not destructive |
| QB-F-019 | QB-P-05 | Submit for review | submit | draft revision; validation fingerprint | review request | Exact content/media fingerprint; assigned reviewer scope | Missing component prevents submit |
| QB-F-020 | QB-P-05 | Return with comment | review | review; reason; revision | returned state and record | Append-only reviewer evidence | Stale review cannot return later revision |
| QB-F-021 | QB-P-05 | Approve question version | approve | review; exact revision | approved immutable version | Human correctness review, no default self approval | Self approval denied absent explicit policy |
| QB-F-022 | QB-P-06 | Create revision of approved question | revise | approved source version | new draft version | Old version and usages remain intact | Existing paper unchanged |
| QB-F-023 | QB-P-06 | Archive for new use | archive | question/version; reason; revision | archive state | No new selection; old pinned paper history kept | Previously issued paper can render old version |
| QB-F-024 | QB-P-06 | Inspect usage history | read_history | question version; permitted usage scope | paper/exam references | M18/M19 usage; M20 future source unavailable not zero | Unpublished paper details hidden if unauthorized |
| QB-F-025 | QB-P-07 | Manage question type policy | configure | type code; component rules | typed classification | No extra generation capability; policy changes versioned | Referenced type cannot destructively mutate old validation |
| QB-F-026 | QB-P-07 | Manage tags and sources | configure | metadata; archive reason | classification list | Protect historical references | Used tag archive leaves history |
| QB-F-027 | QB-P-08 | Report bank coverage | report | academic/type/status scope | counts by approved/pending/type/chapter | Authorized count and data freshness | Unknown source not zero |
| QB-F-028 | QB-P-08 | Report teacher contribution | report | teacher/date/academic scope | authored/reviewed counts | Distinct author/reviewer and version definition | Unauthorized teacher details omitted |
| QB-F-029 | QB-P-08 | Restricted export | export | exact version selection; purpose; format | private export receipt | Export authorization; answers separate; no student access | Question-only export excludes answer keys |

Total: 29 function IDs. Detailed Field IDs, output IDs, formal business rules, integration contracts, database mappings and wireframes are linked in Steps 04–10; not approved until batch acceptance.
