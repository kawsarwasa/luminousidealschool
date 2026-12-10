# M13-10 — Final Specification V1.0 | Curriculum & Syllabus

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Final review status and counts
| Register | Count |
| --- | --- |
| functions | 34 |
| pages | 9 |
| sections | 39 |
| dialogs | 12 |
| inputs | 37 |
| outputs | 20 |
| rules | 34 |
| contracts | 10 |
| db_objects | 12 |
| event_rows | 4 |
| decisions | 6 |
| planned_tests | 68 |

## Scope / ownership
Curriculum version, curriculum subject, chapter/topic, syllabus builder, review/publication, PDF and later M20 exam-specific link. Immutable approved versions and exact historical references. No AI content generation, question creation, exam engine or invented national curriculum rules.

M13 consumes M04 year/medium and M12 academic applicability; M17 question bank and M18/M19 papers use exact curriculum refs; M20 owns exam subject and apply link; M01/M02 and M25/M26 read authorized published projection only. No assumption that a future M20 service exists now. Proposed lifecycle and PDF/coverage policy require owner acceptance.

## Normative component documents
| Step | File |
| --- | --- |
| 1 | [01_Function_List.md](01_Function_List.md) |
| 2 | [02_Page_Inventory.md](02_Page_Inventory.md) |
| 3 | [03_Page_Structure.md](03_Page_Structure.md) |
| 4 | [04_Input_Specification.md](04_Input_Specification.md) |
| 5 | [05_Output_Specification.md](05_Output_Specification.md) |
| 6 | [06_Business_Rules.md](06_Business_Rules.md) |
| 7 | [07_Module_Integration.md](07_Module_Integration.md) |
| 8 | [08_Database_Mapping.md](08_Database_Mapping.md) |
| 9 | [09_UI_UX_Wireframe.md](09_UI_UX_Wireframe.md) |

## Function-to-page and field/output map
| Page ID | Title | Proposed route | Actor | Purpose | Functions | Inputs | Outputs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CS-P01 | Curriculum list | /admin/curriculum/ | Authorized curriculum role | Manage versioned curriculum records | CS-F-001, CS-F-002, CS-F-003, CS-F-004, CS-F-005 | CS-IN-001, CS-IN-002, CS-IN-003, CS-IN-004, CS-IN-022, CS-IN-030, CS-IN-033, CS-IN-035, CS-IN-036 | CS-OUT-001, CS-OUT-002 |
| CS-P02 | Curriculum subject mapping | /admin/curriculum/subjects/ | Authorized curriculum role | Map curriculum to valid class/subject/medium | CS-F-006, CS-F-007, CS-F-008 | CS-IN-003, CS-IN-005, CS-IN-006, CS-IN-007, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-003, CS-OUT-004 |
| CS-P03 | Chapter manager | /admin/curriculum/chapters/ | Authorized curriculum role | Manage chapter identifiers and sequence | CS-F-009, CS-F-010, CS-F-011, CS-F-012 | CS-IN-005, CS-IN-008, CS-IN-009, CS-IN-010, CS-IN-011, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-005 |
| CS-P04 | Topic manager | /admin/curriculum/topics/ | Authorized curriculum role | Manage topic title/order under chapter | CS-F-013, CS-F-014, CS-F-015, CS-F-016 | CS-IN-005, CS-IN-012, CS-IN-013, CS-IN-014, CS-IN-022, CS-IN-031, CS-IN-032, CS-IN-035, CS-IN-036 | CS-OUT-006 |
| CS-P05 | Syllabus list | /admin/syllabuses/ | Authorized curriculum role | Find and create year-specific syllabus versions | CS-F-017, CS-F-018 | CS-IN-008, CS-IN-015, CS-IN-016, CS-IN-017, CS-IN-021, CS-IN-022, CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036 | CS-OUT-007 |
| CS-P06 | Syllabus builder | /admin/syllabuses/build/ | Authorized editor | Select chapters/topics and optional private PDF | CS-F-019, CS-F-020, CS-F-021, CS-F-022, CS-F-023 | CS-IN-005, CS-IN-008, CS-IN-015, CS-IN-018, CS-IN-019, CS-IN-020, CS-IN-022 | CS-OUT-008, CS-OUT-009, CS-OUT-010 |
| CS-P07 | Review and publish | /admin/syllabuses/review/ | Authorized reviewer/publisher | Review exact version; approve and publish allowed version | CS-F-024, CS-F-025, CS-F-026, CS-F-027, CS-F-028 | CS-IN-004, CS-IN-021, CS-IN-022, CS-IN-023, CS-IN-024, CS-IN-025, CS-IN-030, CS-IN-036 | CS-OUT-011, CS-OUT-012, CS-OUT-013, CS-OUT-014 |
| CS-P08 | Exam syllabus link | /admin/syllabuses/exam-links/ | Authorized curriculum/exam role | Propose/link syllabus to M20 exam subject when service available | CS-F-029, CS-F-030, CS-F-031 | CS-IN-026, CS-IN-027, CS-IN-028, CS-IN-029 | CS-OUT-015, CS-OUT-016, CS-OUT-017 |
| CS-P09 | Curriculum and syllabus reports | /admin/curriculum/reports/ | Authorized reporting role | Generate structure and approved syllabus outputs | CS-F-032, CS-F-033, CS-F-034 | CS-IN-030, CS-IN-031, CS-IN-032, CS-IN-033, CS-IN-034, CS-IN-035, CS-IN-036, CS-IN-037 | CS-OUT-018, CS-OUT-019, CS-OUT-020 |

## Lifecycle and transaction
Proposed curriculum: draft → review → approved → archived/superseded for new-use disable, historical read retained; review return/reject returns to editable draft with evidence. Proposed syllabus: draft → review → approved → published → superseded; return/reject has evidence and requires new fingerprint. Approved content is immutable; corrections create new version. Review/publish actions are separate; exact state vocabulary and current publication context are CS-D01/D04 proposals. Exam link lifecycle belongs to M20; absent service = unavailable, never assumed editable.

Draft save: M05 guard → canonical version/operation lock → current revision and valid hierarchy → validate selected chapter/topic ancestry and private file reference → atomic parent and child writes, audit receipt. Review: bind exact normalized hierarchy/selection/PDF ID fingerprint and revision; material edit invalidates review, cannot approve stale content. Publish: current authorization + series/context lock → re-read approved fingerprint/version → update lifecycle/current projection atomically with protected audit and outbox; old content and references retained. New version clone: source immutable read, lock version series, allocate next unique version, copy children to new identities and provenance; no old question/exam mutation. Exam link: M20 authoritative context/lock/service; no write until available; verify exact year/class/subject/medium and approved version, reject locked exam unless separately approved correction. Shared audit and event envelope; exact physical lock/index designs and tests deferred.

## Business decisions awaiting owner review
| Decision ID | Question | Proposed resolution | Basis | Remaining gate |
| --- | --- | --- | --- | --- |
| CS-D01 | Version lifecycle and immutability | Draft editable; submit/review/approve; approved hierarchy content immutable; new version clone with new IDs and provenance; archive for new-use disable only | Master protects referenced approved curriculum; explicit lifecycle proposal | Approve statuses and clone provenance in STEP00.06 |
| CS-D02 | Academic applicability and hierarchy | M12 class/subject and curriculum medium validated; year-specific applicability at syllabus creation; immutable parent chains for approved hierarchy; deterministic sort | Curriculum baseline has no year on curriculum_subjects | Confirm applicable group/medium policy with AC-D03 |
| CS-D03 | Structured coverage and PDF | Full chapter OR explicit topic subset per chapter; normalize redundant links in preview; PDF supplemental and review against structured selection; block PDF-only publication until policy approved | Master supports selected chapters/topics and optional PDF; exact semantics not defined | Owner confirm coverage, PDF-only and source precedence policy |
| CS-D04 | Review/publication | Bind exact version fingerprint and PDF ref to review; separate approve/publish; propose one current published version per explicitly defined series/context; preserve old links; no automatic M02 publication unless approved | Master status and immutable published; approval/publication persistence gaps | Define publication context, reviewer roles and public whitelist STEP00.06/07 |
| CS-D05 | Exam link | Exact syllabus version matched to exam subject/year/class/medium; one intended current link per exam subject unless later explicit policy; M20 owns apply and historical corrections; unavailable before M20 | Master U(exam_subject_id,syllabus_id) permits multiple; tighter constraint proposal | Reconcile with M20 before migration; no exam implementation now |
| CS-D06 | Retention and media | Archive approved history; draft deletion only explicitly authorized and unreferenced; private source PDF, approved public derivative separate | Preserve question/paper/exam historical refs | Institution retention/size/scan settings and STEP00.06 physical design |

## Integration summary
| Contract ID | Source/consumer | Existing contract or proposal | Minimum payload | Enforcement | Output context | Failure/ownership |
| --- | --- | --- | --- | --- | --- | --- |
| CS-INT-001 | M04 | SC-INT-002/003/008/010 | Academic year, medium, approved document template/localization | New valid year and medium; old references readable; issued template snapshot | Curriculum, syllabus reports | Missing config not approved |
| CS-INT-002 | M05 | Current grant/scope/approval/revision | Actor, school, action, class/subject, auth revision, approval authority | Default deny, independent approval where applicable; no self-approval by default | Review, publish, export | Recheck at apply/download |
| CS-INT-003 | M12 | Canonical academic compatibility | Class, subject, medium, group applicability for year | No duplicate class/subject; no implicit generic/group mapping | Curriculum subject, syllabus, exam choices | Ambiguous context blocked |
| CS-INT-004 | M01/M02 | Approved public projection | Published syllabus exact version and safe fields/file derivative | Public only if existing publication scope permits; no draft/private files | Published syllabus view | Withdraw projection without deleting history |
| CS-INT-005 | M17 | Question curriculum reference | Exact curriculum_subject_id/chapter_id/topic_id and version/status | Immutable hierarchy once approved/referenced; old questions unchanged | Dependency preview | No silent remap |
| CS-INT-006 | M18/M19 | Approved question/paper reference | Pinned question and curriculum version | Paper generation uses approved bank later; no question generation in M13 | Historical report context | No source mutation |
| CS-INT-007 | M20 | Exam syllabus link | Exam subject/year/class/medium/subject and editable state; exact syllabus_id | M20 owns exam context and apply; block published unsafe changes; one intended current link policy CS-D05 | Exam link result | Until M20 available show unavailable; no fake exam rows |
| CS-INT-008 | M21/M22/M23 | Historical exam/result reference | Exact linked syllabus where needed | No changing approved exam/result/issued snapshot | Historical context | Read only authorized |
| CS-INT-009 | M25/M26 | Authorized syllabus read | Own enrollment/actual teacher assignment context, published exact version | M06/M07/M05 determine scope; portal reads shared source; no duplicate content | Published syllabus view | No unapproved portal exposure |
| CS-INT-010 | Shared media/audit/outbox | ST-INT-016/018, B-16 | Opaque file refs, safe entity ID/version/review reference, correlation | Private staged files; append evidence; after-commit event; idempotent consumer | Review/PDF/publication | Rollback no success event |

## Database objects / schema decisions
| DB ID | Table or logical object | Status / owner | Columns (R required/O nullable/C conditional) | Constraints / enforcement | Source / decision |
| --- | --- | --- | --- | --- | --- |
| CS-DB-001 | curricula | M13 baseline | name VARCHAR160 R; version VARCHAR40 R; medium_id UUID FK R; status VARCHAR20 R default draft | U(school_id,name,version,medium_id); approved hierarchy immutable | Master / CS-D01 |
| CS-DB-002 | curriculum_subjects | M13 baseline | curriculum_id UUID FK R; class_id UUID FK R; subject_id UUID FK R | U(curriculum_id,class_id,subject_id); valid M12 applicability | Master / CS-D02 |
| CS-DB-003 | chapters | M13 baseline | curriculum_subject_id UUID FK R; chapter_no VARCHAR20 R; title VARCHAR200 R; sort_order INTEGER R default0 | U(curriculum_subject_id,chapter_no); proposed sort>=0 | Master / CS-D02 |
| CS-DB-004 | topics | M13 baseline | chapter_id UUID FK R; title VARCHAR200 R; sort_order INTEGER R default0 | U(chapter_id,title); exact parent; proposed sort>=0 | Master / CS-D02 |
| CS-DB-005 | syllabuses | M13 baseline | academic_year_id UUID FK R; curriculum_subject_id UUID FK R; title VARCHAR160 R; file_id UUID FK O; version INTEGER R; status VARCHAR20 R default draft | U(year,curriculum_subject,title,version); published immutable; proposed version>0 | Master / CS-D03,D04 |
| CS-DB-006 | syllabus_chapters | M13 baseline | syllabus_id UUID FK R; chapter_id UUID FK R | U(syllabus_id,chapter_id); exact curriculum subject match | Master / CS-D03 |
| CS-DB-007 | syllabus_topics | M13 baseline | syllabus_id UUID FK R; topic_id UUID FK R | U(syllabus_id,topic_id); parent curriculum match | Master / CS-D03 |
| CS-DB-008 | exam_syllabuses | Master baseline; M20 owns apply, M13 shares read | exam_subject_id UUID FK R; syllabus_id UUID FK R | U(exam_subject_id,syllabus_id) baseline; proposed one current link, history design later; subject/year match | Master / CS-D05 |
| CS-DB-009 | curricula / syllabuses version provenance | Proposed extension, not approved | parent_version_id UUID FK O; revision BIGINT R default1 if approved; review_fingerprint VARCHAR128 O | Same series/medium or year/context; no cycles; exact version immutable after approved state | CS-D01/D04, STEP00.06 |
| CS-DB-010 | curriculum_syllabus_reviews | Proposed shared workflow evidence, not approved | entity_kind VARCHAR20 R; curriculum_id UUID FK C; syllabus_id UUID FK C; reviewed_revision BIGINT R; fingerprint VARCHAR128 R; decision VARCHAR30 R; reason VARCHAR1000 C; reviewed_by UUID FK R; reviewed_at TIMESTAMPTZ R; operation_ref UUID R | Exactly one entity reference; append only; U(school_id,operation_ref); reuse shared approval if sufficient | CS-D04, STEP00.06 |
| CS-DB-011 | Publication context/history | Proposed logical register, no physical table approved | Series/context key, exact syllabus_id, review_ref, published_by/at, superseded_ref; approved public projection reference if applicable | One current version per approved context; preserve old links; normalize against M02/shared audit | CS-D04, STEP00.06 |
| CS-DB-012 | classes / subjects / academic_years / school_mediums / media_files / exam_subjects | Existing owner references, no copies | M12 class/subject, M04 year/medium, shared private media, M20 exam subject | Same school; historical refs protected; M20 unavailable blocks exam link | Master / B-16 |

## Planned function acceptance fixtures
| Test ID | Function ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| CS-FT-001 | CS-F-001 | Create curriculum version | Duplicate version tuple rejected | Planned; not executed |
| CS-FT-002 | CS-F-002 | Edit draft curriculum metadata | Approved version not directly editable | Planned; not executed |
| CS-FT-003 | CS-F-003 | Clone curriculum to new version | Referenced questions retain old IDs | Planned; not executed |
| CS-FT-004 | CS-F-004 | Review curriculum version readiness | Unknown dependency not ready | Planned; not executed |
| CS-FT-005 | CS-F-005 | Archive/supersede curriculum | Existing question still resolves original version | Planned; not executed |
| CS-FT-006 | CS-F-006 | Add curriculum subject mapping | Invalid subject/medium rejected | Planned; not executed |
| CS-FT-007 | CS-F-007 | Edit unapproved mapping | Mapping with approved descendants immutable | Planned; not executed |
| CS-FT-008 | CS-F-008 | View curriculum subject dependency | Missing dependency fails closed for unsafe edit | Planned; not executed |
| CS-FT-009 | CS-F-009 | Add chapter | Duplicate chapter number rejected | Planned; not executed |
| CS-FT-010 | CS-F-010 | Edit draft chapter | Approved chapter not overwritten | Planned; not executed |
| CS-FT-011 | CS-F-011 | Reorder chapters | Invalid foreign chapter ID denied | Planned; not executed |
| CS-FT-012 | CS-F-012 | Remove unused draft chapter | Referenced or approved chapter retained | Planned; not executed |
| CS-FT-013 | CS-F-013 | Add topic | Duplicate title under same chapter rejected | Planned; not executed |
| CS-FT-014 | CS-F-014 | Edit draft topic | Topic cannot be moved to unrelated chapter silently | Planned; not executed |
| CS-FT-015 | CS-F-015 | Reorder topics | Concurrent reorder conflict | Planned; not executed |
| CS-FT-016 | CS-F-016 | Remove unused draft topic | Selected published topic cannot be deleted | Planned; not executed |
| CS-FT-017 | CS-F-017 | Create syllabus draft | Duplicate year/subject/title/version rejected | Planned; not executed |
| CS-FT-018 | CS-F-018 | Create new syllabus version | Old PDF and links remain | Planned; not executed |
| CS-FT-019 | CS-F-019 | Select chapters | Other subject chapter rejected | Planned; not executed |
| CS-FT-020 | CS-F-020 | Select topics | Cross-subject topic rejected | Planned; not executed |
| CS-FT-021 | CS-F-021 | Attach optional syllabus PDF | Upload does not approve or publish | Planned; not executed |
| CS-FT-022 | CS-F-022 | Preview syllabus | No hidden inferred topics | Planned; not executed |
| CS-FT-023 | CS-F-023 | Save syllabus draft | Failed child write rolls back | Planned; not executed |
| CS-FT-024 | CS-F-024 | Submit exact version for review | Changed content invalidates prior review | Planned; not executed |
| CS-FT-025 | CS-F-025 | Review/approve/reject curriculum version | Stale or unauthorized review denied | Planned; not executed |
| CS-FT-026 | CS-F-026 | Review/approve/reject syllabus version | PDF replacement invalidates review | Planned; not executed |
| CS-FT-027 | CS-F-027 | Publish approved syllabus | Unapproved syllabus not visible publicly | Planned; not executed |
| CS-FT-028 | CS-F-028 | Supersede published syllabus | Existing exam link unchanged | Planned; not executed |
| CS-FT-029 | CS-F-029 | Resolve compatible exam syllabus | Different subject/year rejected | Planned; not executed |
| CS-FT-030 | CS-F-030 | Link exact approved syllabus to exam subject | Published exam not silently remapped | Planned; not executed |
| CS-FT-031 | CS-F-031 | View exam link history | Old link remains readable | Planned; not executed |
| CS-FT-032 | CS-F-032 | Curriculum hierarchy report | Report matches version | Planned; not executed |
| CS-FT-033 | CS-F-033 | Syllabus preview/print | Draft watermarked; issued approved history preserved | Planned; not executed |
| CS-FT-034 | CS-F-034 | Version history and exports | Unauthorized private download denied | Planned; not executed |

## Planned rule acceptance fixtures
| Test ID | Rule ID | Scenario | Expected | Execution status |
| --- | --- | --- | --- | --- |
| CS-T-001 | CS-BR-001 | Duplicate label same medium | Reject; different approved medium distinct | Planned; not executed |
| CS-T-002 | CS-BR-002 | Edit approved chapter title | Reject direct edit; clone new draft | Planned; not executed |
| CS-T-003 | CS-BR-003 | Clone curriculum with referenced question | Question still points to original IDs | Planned; not executed |
| CS-T-004 | CS-BR-004 | School gives no curriculum content | Readiness incomplete; no fake syllabus | Planned; not executed |
| CS-T-005 | CS-BR-005 | Subject not applicable to curriculum medium | Reject new mapping | Planned; not executed |
| CS-T-006 | CS-BR-006 | Duplicate mapping | Reject | Planned; not executed |
| CS-T-007 | CS-BR-007 | Same chapter_no twice | Reject | Planned; not executed |
| CS-T-008 | CS-BR-008 | Topic belongs to different chapter/subject | Reject link/edit | Planned; not executed |
| CS-T-009 | CS-BR-009 | Foreign child ID or stale list | Reject; no partial reorder | Planned; not executed |
| CS-T-010 | CS-BR-010 | Published syllabus references topic | Reject deletion | Planned; not executed |
| CS-T-011 | CS-BR-011 | Concurrent new version allocation | Distinct locked versions or conflict, no duplicates | Planned; not executed |
| CS-T-012 | CS-BR-012 | Chapter from another subject | Reject | Planned; not executed |
| CS-T-013 | CS-BR-013 | Topic under another version | Reject | Planned; not executed |
| CS-T-014 | CS-BR-014 | Chapter full plus one topic under same chapter | Show redundant selection and require explicit normalized apply | Planned; not executed |
| CS-T-015 | CS-BR-015 | PDF uploaded with no selections | Block publish pending explicit approved PDF-only policy | Planned; not executed |
| CS-T-016 | CS-BR-016 | PDF contradicts selected topics | Reviewer returns for correction | Planned; not executed |
| CS-T-017 | CS-BR-017 | File named PDF with executable content | Reject/quarantine | Planned; not executed |
| CS-T-018 | CS-BR-018 | New PDF attached to draft | Draft remains private | Planned; not executed |
| CS-T-019 | CS-BR-019 | Replace file after review | Cannot publish with prior approval | Planned; not executed |
| CS-T-020 | CS-BR-020 | Unauthorized or stale approval | Denied; no publication | Planned; not executed |
| CS-T-021 | CS-BR-021 | Edit published content | Reject direct edit | Planned; not executed |
| CS-T-022 | CS-BR-022 | New version published | Old exam link unchanged | Planned; not executed |
| CS-T-023 | CS-BR-023 | Concurrent publish for same series/context | One current pointer or conflict; exact constraint later | Planned; not executed |
| CS-T-024 | CS-BR-024 | Direct private PDF URL from public request | Denied | Planned; not executed |
| CS-T-025 | CS-BR-025 | Exam class differs | Reject | Planned; not executed |
| CS-T-026 | CS-BR-026 | M20 unavailable | Show unavailable; no write | Planned; not executed |
| CS-T-027 | CS-BR-027 | New syllabus published after exam link | Exam remains pinned | Planned; not executed |
| CS-T-028 | CS-BR-028 | Try replace link on locked exam | Reject; preserve historical reference | Planned; not executed |
| CS-T-029 | CS-BR-029 | Archive old version with question refs | Historical read still works | Planned; not executed |
| CS-T-030 | CS-BR-030 | Cross-tenant curriculum ID | Deny | Planned; not executed |
| CS-T-031 | CS-BR-031 | Permission revoked after preview | Deny; no success event | Planned; not executed |
| CS-T-032 | CS-BR-032 | Rollback injected | No committed publish event | Planned; not executed |
| CS-T-033 | CS-BR-033 | Grant revoked after report generation | Denied on download | Planned; not executed |
| CS-T-034 | CS-BR-034 | Print draft | Clearly not published/issued | Planned; not executed |

## Carry-forward findings
- Explicit section and dialog mapping is present below; its semantic completeness, permission action matrix, endpoint schemas, database column and constraint normalization, and independent parity with M06 remain to be verified. Page-level mappings and explicit functional registers are included; no claim that they reach full M06 depth.
- Reconcile proposed decisions with institution-specific policy and STEP00.06/00.07 before implementation. No automatic approval of proposed new schema or status vocabulary.
- Original CSS and browser-computed style verification deferred to approved implementation. Runtime/concurrency/security/load tests are planned, not executed.
- GitHub checkpoint for owner-accepted M07–M10 remains blocked; M11–M13 prepared locally under later owner request, not canonical accepted repo baseline. Do not mark STEP00.03 complete until owner acceptance and verified docs-only push.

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


## R2 consolidation and acceptance gate

Verified predecessor: [M07–M10 checkpoint](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). The 19 decisions across this batch remain owner-review candidates, including explicitly deferred institutional parameters. Read 02 candidate action matrix, 06 R2 decision enforcement, 07 typed operation contracts, 08 database clarification, and 09 state/regression acceptance as the controlling R2 supplements. No physical schema, API or implementation approval implied.

| Decision | Topic | Controlling proposed enforcement | Function refs | Acceptance / pending policy |
| --- | --- | --- | --- | --- |
| CS-D01 | Curriculum immutability | Draft mutable; reviewed fingerprint frozen; approved version and child IDs immutable. Clone new version with fresh IDs, exact lineage; archive/supersede only disables new use; never changes old refs. | CS-F-001/002/003/005/025 | Edit approved chapter denied; clone preserves old question reference and new IDs. Reject/return records evidence and invalidates review. |
| CS-D02 | Applicability | Validate canonical M12 class/subject/medium without inventing year on curriculum_subjects; year-specific applicability at syllabus creation and publication. Reject mixed parent chain; stable sort by order then ID. | CS-F-006/007/009/013/017 | Topic under other curriculum subject rejected; unavailable exact academic context blocks approval. |
| CS-D03 | Coverage and attachment | Structured selection authoritative: full chapter OR explicit subset of its topics. Preview normalizes duplicate links only with explicit confirmation; cross-parent rejected. Optional PDF supplementary, reviewed exact file. No PDF-only publication unless future owner policy. | CS-F-019/020/021/022/023 | Full chapter + its subset flagged redundant; 0 chapters/topics blocks publish; mismatched PDF held for review, not silently accepted. |
| CS-D04 | Publication context | Separate approval from publish; current series key proposed school/year/curriculum_subject/title plus explicit audience context, to normalize in 00.06. Bind review fingerprint and exact PDF; one current publication per approved context, supersede atomically and preserve old version. | CS-F-024/025/026/027/028 | Two concurrent publications serialize; unapproved or stale review cannot publish. Missing audience policy prevents public projection. |
| CS-D05 | Exam linkage | M20 owns mutation; exact exam subject/year/class/medium/subject and applicability; link exact approved syllabus ID. No new exam rows or automatic relink; current-link uniqueness and correction history resolved at M20/00.06. | CS-F-029/030/031 | Wrong year or subject denied; absent M20 = SOURCE_UNAVAILABLE; old issued exam unchanged after new syllabus. |
| CS-D06 | Retention | Protected approved hierarchy and issued outputs; deletion only for unreferenced, unapproved owned drafts under explicit authority. Source PDF private; public derivative only approved projection; no raw media URL. | CS-F-012/016/021/032/033/034 | Referenced approved draft history cannot be deleted; unauthorized download denied. Retention/file limits still institutional. |
