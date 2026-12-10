# M06 — Student Management: Input Specification
- M06-04 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ৮৮টি Input/Control ID (৩০টি Baseline, ২৩টি Additional, ১৯টি Filter/Context ও ১৬টি Automatic), Personal Information, Age Calculation, Shared Guardian Relationship, Emergency Contact, Conditional Academic Enrollment, Roll ও Subject Assignment, Private Document ও Excel Import Validation, ১১টি Page ও ১২টি Dialog Input Mapping, Preliminary Storage Mapping, ৪০টি Validation Rule, ৩৬টি Acceptance Test, ১০টি Dependency Finding, Data Security এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-04 Documentation Push করে যাচাই করো। এরপর M06-05 Output Specification-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Structure](03_Page_Structure.md), [Master SRS](../../master/School_Management_Master_Plan.md), [M05](../M05_User_Permission_Management/10_Final_Specification_V1.0.md).
- 88 unique IDs (30+23+19+16), 11 page mappings, 12 dialog mappings, 40 validation rules, 36 planned tests, 10 findings. All approved 40 functions, 57 sections, 24 filter rules retained. No new DB schema approved.
- R required, O optional, C conditional, A automatic, RO read-only, T transient, FK authoritative reference. Operation-dependent requiredness; existing guardian reuse not repetitive input.

## Baseline inputs
| ID | Field | Type | Applicability | Validation/default |
|---|---|---|---|---|
| ST-001 | Bangla name | Text | R | 200 chars; Unicode and valid name punctuation; nonblank |
| ST-002 | English name | Text | R | 200 chars; Unicode and valid name punctuation; nonblank |
| ST-003 | DOB | Date | R | Valid date <= local today |
| ST-004 | Birth registration | Text | C | 32 chars; preserve text; duplicate review; no invented value |
| ST-005 | Gender | Select | R | Approved value list |
| ST-006 | Blood group | Select | O | Valid ABO/Rh; no invented default |
| ST-007 | Religion | Text/select | O | 60 chars; no invented default |
| ST-008 | Photo | Image | O | Private validated JPEG/PNG/WebP, max 5 MB |
| ST-009 | Father name | Text | C | 200 chars; actual known/applicable relationship |
| ST-010 | Father occupation | Text | O | 120 chars |
| ST-011 | Mother name | Text | C | 200 chars; actual known/applicable relationship |
| ST-012 | Mother occupation | Text | O | 120 chars |
| ST-013 | Guardian phone | Text | R | 32 chars; valid contact, retain leading zero; reuse valid existing contact |
| ST-014 | Present address | Textarea | R | 2000 chars |
| ST-015 | Permanent address | Textarea | O | 2000 chars; optional copy |
| ST-016 | Class | FK select | R | M12 valid combination |
| ST-017 | Section | FK select | C | M12 applicable only |
| ST-018 | Academic year | FK select | R | M04 valid active default |
| ST-019 | Admission date | Date | R | Current local date only for authorized current registration; not before DOB; future policy-controlled; migration actual date |
| ST-020 | Previous school | Text | O | 200 chars |
| ST-021 | Guardian name | Text | R | 200 chars; required for new guardian; existing link reuses |
| ST-022 | Guardian relationship | Select | R | Approved list max 30 |
| ST-023 | Emergency contact | Text | O | Valid contact max 32; no shared phone overwrite |
| ST-024 | Medium | FK select | R | M04/M12; auto-select only one valid option |
| ST-025 | Shift | FK select | C | M12 applicable only |
| ST-026 | Group | FK select | C | M12 applicable only |
| ST-027 | Optional subject | FK select | C | M12 applicable valid choice |
| ST-028 | Roll | Integer | R/A | Positive integer; manual required or automatic at commit; approved range |
| ST-029 | Documents | File/collection | O | Private PDF/JPEG/PNG max 10 MB per file |
| ST-030 | Student profile status | Select | R | Active default subject to validation; exact enum M06-06 |
No fabricated parent/name/registration/religion/blood group. Unicode preserved. Age not independently editable or stored as a fixed age; explicit reference date, month-end/leap-year boundary tests. Current local date or report/admission reference date, valid DOB <= reference date. Exact calendar boundary convention to be verified at implementation. Birth registration conditional, text, duplicate review. 
Guardian names/occupations including father and mother derive from actual linked guardian records and relationship. Primary and emergency designation student-specific, not assumed by relationship. Active profile required valid primary contact; one primary. Existing authorized master reused, no identity from phone alone. Shared changes require applicable authority/impact; no unintended disclosure. Emergency contact-specific number storage unresolved; never overwrite shared phone as shortcut. Same-address control copies value at save, no permanent synchronization.

## Academic and file input policies
Year default valid M04 active year; absent source show selection/unavailable. Medium auto-selected only one valid option. Class unselected unless context determines; section/shift/group/optional subject conditional per M12, no hardcoded classes. Resolve authoritative class_section_id for year/class/medium/nullable dimensions; no fake section. Admission date actual for migration; current date default only authorized current registration. Profile edit retains permanent ID and historical enrollment. Positive integer roll, manual vs automatic, concurrency check at commit; preview not guarantee; exact range and reuse policy M06-06. M12 compulsory/group list automatic; optional selection validated; no silent overwrite of prior exam/result dependencies. Profile status ST-030 distinct from enrollment status X-015; exact enum and transitions M06-06.
Photo JPEG/PNG/WebP max 5 MB; document PDF/JPEG/PNG max 10 MB/file; import XLSX max 10 MB/file. Stricter shared policy prevails. Verify extension/MIME/content/size, image decoding, malware/unsafe content, authorized private storage; reject macro-enabled/executable/unsafe content, do not execute Excel formulas, require data values. No arbitrary URL/local path imports. File upload != committed student creation.

## Additional controls
| ID | Name | Type | Applicability | Default/behavior |
|---|---|---|---|---|
| ST-X-001 | Guardian Input Mode | Select/T | C | Create/link; no implicit creation |
| ST-X-002 | Existing Guardian Reference | FK | C | Authorized existing guardian |
| ST-X-003 | Student–Guardian Relationship Reference | FK | C | Selected authorized relationship |
| ST-X-004 | Guardian Occupation | Text | O | 120 chars |
| ST-X-005 | Primary Guardian Designation | Boolean | C | Explicit student-specific designation |
| ST-X-006 | Emergency Contact Designation | Boolean | C | Explicit student-specific designation |
| ST-X-007 | Same Address Control | Boolean/T | O | Unchecked; copy at save, no permanent synchronization |
| ST-X-008 | Registration Source Mode | Context/T | C | Trusted authorized registration/migration/conversion; not self-granted |
| ST-X-009 | Duplicate Candidate Reference | FK | C | Authorized review candidate |
| ST-X-010 | Duplicate Review Decision | Select | C | Unresolved until authorized review; exact dispositions M06-06 |
| ST-X-011 | Change/Review Reason | Textarea | C | 1000 chars; empty until required |
| ST-X-012 | Effective Date | Date | C | Current date only where policy permits |
| ST-X-013 | Roll Allocation Mode | Select/T | R/C | Configured mode or explicit manual/automatic |
| ST-X-014 | Status Change Target | Select/T | C | Explicit profile/enrollment target |
| ST-X-015 | Enrollment Status | Select | C | Active default for valid new enrollment subject to policy |
| ST-X-016 | Document Type | Select | C | Approved type max 40 |
| ST-X-017 | Selected Document Reference | FK | C | Authorized view/replace/archive |
| ST-X-018 | Excel Import File | File/T | R | XLSX max 10 MB; max 2000 data rows; only import |
| ST-X-019 | Import Row Reference | Reference/T | C | Specific batch row |
| ST-X-020 | Action Confirmation | Boolean/T | C | Unchecked; never grants authority |
| ST-X-021 | Report Output Format | Select/T | C | PDF/Excel/Print |
| ST-X-022 | Guardian Change Context | Select/T | C | Master/relationship |
| ST-X-023 | Age Reference Date | Date/T | C | Current local date or explicit report/admission date |
Duplicate review may reuse existing identity, cancel registration or evidence-supported separate identity subject to final business policy. No automatic merge. Reason required for identity decision as applicable. Registration source trusted workflow, no bypass of M10/M11 or M27.

## Filters and contexts
| ID | Name | Type | Default/validation |
|---|---|---|---|
| ST-FLT-001 | Student Search | Text | Empty; max 200; code, authorized Bangla/English name, contextual roll |
| ST-FLT-002 | Academic Year | FK | Applicable active year; no guess if missing |
| ST-FLT-003 | Medium | FK | All authorized |
| ST-FLT-004 | Class | FK | All authorized |
| ST-FLT-005 | Section | FK | All applicable |
| ST-FLT-006 | Shift | FK | All applicable |
| ST-FLT-007 | Group | FK | All applicable |
| ST-FLT-008 | Gender | Select | All authorized |
| ST-FLT-009 | Profile Status | Select | All applicable |
| ST-FLT-010 | Enrollment Status | Select | All applicable |
| ST-FLT-011 | Student Context | FK/route | Validated target |
| ST-FLT-012 | Enrollment Context | FK/route | Validated same-student enrollment |
| ST-FLT-013 | Guardian Lookup | Search | Empty; max 200 |
| ST-FLT-014 | Import Batch Context | Reference | Validated batch |
| ST-FLT-015 | Import Row Validation State | Select | All rows |
| ST-FLT-016 | Report Type | Select | Applicable report |
| ST-FLT-017 | Effective Date Range | Date pair | No unnecessary restriction; from <= to |
| ST-FLT-018 | Pagination | Integer | Page 1, size 25; 10/25/50 max 50 |
| ST-FLT-019 | Sorting | Select | Allowlisted per page; stable tie-break |
All 19 applicability mappings in M06-03 remain binding. Search reset page 1 on filter change; clear returns authorized default. P01 student code asc; P09 source row number asc; P10 applicable year/effective date desc; P11 report-specific, stable ID tie-break. No invalid academic child options. Date pair valid; maximum date span not set. Guardian lookup limited to authorized data.

## Automatic fields
| ID | Name | Type | Source |
|---|---|---|---|
| ST-A-001 | Institution Context | UUID/RO | Trusted M04/M05 |
| ST-A-002 | Acting User Reference | UUID/RO | M05 actor |
| ST-A-003 | Student Internal ID | UUID/RO | Student master |
| ST-A-004 | Permanent Student Code | Text/RO | Generation service |
| ST-A-005 | Calculated Student Age | Derived/RO | DOB + reference date |
| ST-A-006 | Resolved Class-section Reference | UUID/RO | M12 valid combination |
| ST-A-007 | Compulsory/Group Subject Assignment | Derived/RO | M12 |
| ST-A-008 | Linked User Account Context | Derived/RO | M05 relationship |
| ST-A-009 | Current Profile/Enrollment Status Context | Derived/RO | Current authorized source |
| ST-A-010 | Import Batch Reference | UUID/RO | Import service |
| ST-A-011 | Import Validation Summary | Derived/RO | Validated batch rows |
| ST-A-012 | Revision/Conflict Guard | Protected/RO | Current record validation |
| ST-A-013 | Created At | Timestamp/RO | Server |
| ST-A-014 | Updated At | Timestamp/RO | Server |
| ST-A-015 | Canonical Conversion Reference | Reference/RO | Approved M10/M11/M27 workflow |
| ST-A-016 | Dependency Impact | Derived/RO | Owning module services |
A-001/002/012/015 backend context, never editable. A-003/004 stable identity; example ST-000125 only, format/sequence/migration policy later. A-005 age as-of; A-006/007 resolved academic/subject; A-008 M05 link, no password/role management; A-009 status context; A-010/011 import batch/summary; A-013/014 timestamps; A-016 dependency impact. Not all automatic values stored columns.

## Excel template and validation
Identity: Bangla/English names, DOB, birth registration, gender. Optional personal: blood group, religion, previous school. Parents: father/mother names and occupations. Guardian: name, phone, relationship, emergency contact. Address: present/permanent. Academic: year, medium, class, section, shift, group. Enrollment: admission date, roll, optional subject, status. Versioned instructions; explicit date format, text phone/registration (no scientific notation or lost zeros), roll integer, blank optional null/empty. Photo/document via authorized upload only. Max 2000 data rows, 10 MB XLSX; performance/security verification later. Template → upload → same authoritative validators as manual → error/duplicate review → authorized confirmation/current revision → commit/audit/result. All-or-nothing vs approved valid-row policy M06-06; no invalid or unresolved rows committed. No direct unchecked inserts.

## Page input mapping
ST prefix implied; FLT column IDs abbreviated; applicable dialogs inherit protected context.
| Page | Baseline/additional | Filter/context |
|---|---|---|
| ST-P01 | 030; status/export dialog inputs | 001–010/018/019 |
| ST-P02 | 001–030; X-001–013/016/020/023 applicable | 011/013 |
| ST-P03 | 008/030; X-011/012/014/015/020/021/023 | 011 |
| ST-P04 | 009–013/021–023; X-001–006/011/020/022 | 011/013 |
| ST-P05 | 016–018/024–026/028/030; X-011–015/020 | 002/011/012 |
| ST-P06 | 027; X-011/020 applicable | 011/012 |
| ST-P07 | 029; X-011/016/017/020 | 011 |
| ST-P08 | X-018 | Trusted context |
| ST-P09 | Baseline row values; X-009–011/019/020 | 014/015/018/019 |
| ST-P10 | X-021 and export dialog context | 002/011/012/017–019 |
| ST-P11 | X-020/021 | Report-specific subset |
A-001/002 all protected operations; A-003/004 P02/P03/contextual; A-005 P02/P03; A-006/007 P02/P05/P06/P09; A-008 P03-S05; A-009 P01/P03/P05/P10; A-010/011 P08/P09; A-012 writes/confirmation; A-013/014 authorized record details; A-015 shared conversion/promotion; A-016 applicable change/status/import review. P01/P03/P10 export fixed or authorized MD-012 report context, not additional page filter. Original 30 placements in M06-03 retained; editor edit mode does not change history. All page inputs operation-specific, not unconditional.

## Dialog input mapping
| ID | Dialog | Applicable inputs |
|---|---|---|
| ST-MD-001 | Duplicate Student Review | X-009/010/011/019/020 |
| ST-MD-002 | Student Photo Upload/Replace | 008 |
| ST-MD-003 | Create or Link Guardian | 013/021/022; X-001/002/004/005/006; FLT-013 |
| ST-MD-004 | Edit Guardian & Relationship | 013/021/022; X-002/003/004/011/020/022 |
| ST-MD-005 | Primary Guardian & Emergency Contact | 023; X-003/005/006 |
| ST-MD-006 | Change Academic Placement | 016–018/024–026/028; X-011/012/013/020 |
| ST-MD-007 | Assign/Change Roll | 028; X-013/011/020; FLT-012 |
| ST-MD-008 | Upload/Edit Student Document | 029; X-016/017 |
| ST-MD-009 | Remove/Archive Document Reference | X-017/011/020 |
| ST-MD-010 | Change Student Status | 030 or X-015; X-011/012/014/020 |
| ST-MD-011 | Confirm Student Import | FLT-014; X-020; A-011/012 |
| ST-MD-012 | Report Export Options | Applicable report context; X-020/021 |
Father/mother-specific inputs use same authoritative guardian name/occupation/relationship validation. Revalidate current actor/target/revision/dependencies; confirmation not authority.

## Preliminary storage mapping
| Source | Inputs |
|---|---|
| students | 001–007,014/015/019/020/030,A-003/004; photo_id via ST-008 media reference |
| guardians | 009–013/021,X-004 |
| student_guardians | 022,X-003/005/006 |
| student_enrollments | 018/028,X-012/015,A-006 |
| student_subjects | 027,A-007 |
| student_documents | 029,X-016/017 |
| student_status_history | 030,X-012 and applicable history context |
| media_files | 008/029 private shared references |
| M05 user_profiles | A-008 account link |
| critical_events | X-011 applicable sanitized audit reason |
016/017/024/025/026 resolve A-006 from M12, not duplicate columns. Workflow modes, same address, roll mode, review reference, confirmation, report format, filters, age and impact are not independent business columns; audit/import persistence where needed later. Gaps: emergency number, same-year placement history, import batch/row review, duplicate review evidence, document archive/replacement, profile vs enrollment history, concurrent code generation. No schema addition now.

## Validation rules
| ID | Requirement |
|---|---|
| ST-IV-001 | All inputs validated on backend |
| ST-IV-002 | Required/optional/conditional checked separately |
| ST-IV-003 | Trusted institution source |
| ST-IV-004 | Reject cross-school reference |
| ST-IV-005 | Required name and length |
| ST-IV-006 | DOB not future |
| ST-IV-007 | Age from valid reference date |
| ST-IV-008 | Birth registration stored as text |
| ST-IV-009 | Potential duplicate birth registration reviewed |
| ST-IV-010 | No automatic merge by name/phone |
| ST-IV-011 | Gender approved list |
| ST-IV-012 | No fabricated optional blood group/religion default |
| ST-IV-013 | Preserve leading zero in guardian phone |
| ST-IV-014 | Authorize existing guardian link |
| ST-IV-015 | Active profile required primary contact |
| ST-IV-016 | At most one effective primary guardian |
| ST-IV-017 | Shared guardian edit authority and impact |
| ST-IV-018 | Emergency contact must not overwrite shared phone |
| ST-IV-019 | Address length and copy validation |
| ST-IV-020 | Admission date not before DOB; future policy-controlled |
| ST-IV-021 | Year and medium valid source |
| ST-IV-022 | Valid class/section/shift/group combination |
| ST-IV-023 | Unconfigured dimensions not mandatory |
| ST-IV-024 | Reset invalid child selections |
| ST-IV-025 | No duplicate effective enrollment per year |
| ST-IV-026 | Positive integer roll |
| ST-IV-027 | No duplicate roll in effective context |
| ST-IV-028 | Revalidate auto roll at final save |
| ST-IV-029 | Compulsory subjects from M12 |
| ST-IV-030 | Reject invalid optional subject |
| ST-IV-031 | Validate file type/content/size |
| ST-IV-032 | Authorize private reference and ownership |
| ST-IV-033 | Validate Excel structure and rows before import |
| ST-IV-034 | No direct commit of invalid/unresolved duplicate row |
| ST-IV-035 | Revalidate batch and revision at confirmation |
| ST-IV-036 | Separate profile/enrollment status targets |
| ST-IV-037 | Validate applicable reason/date/confirmation |
| ST-IV-038 | Automatic fields not client-editable |
| ST-IV-039 | No unintended historical enrollment/exam/result overwrite |
| ST-IV-040 | No partial business update or false success on invalid operation |

## Input acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-IT-001 | Baseline field coverage | All 30 retained |
| ST-IT-002 | Missing required name | Rejected |
| ST-IT-003 | Bangla Unicode name | Preserved |
| ST-IT-004 | Future DOB | Rejected |
| ST-IT-005 | Age reference date | Correct age |
| ST-IT-006 | Leap-year/month-end DOB | Correct boundary |
| ST-IT-007 | Duplicate birth registration | Review required |
| ST-IT-008 | Same name different student | No automatic merge |
| ST-IT-009 | Optional blood group/religion | Blank allowed |
| ST-IT-010 | Phone leading zero | Preserved |
| ST-IT-011 | Existing guardian link | No duplicate master |
| ST-IT-012 | Cross-school guardian | Rejected |
| ST-IT-013 | Duplicate primary guardian | Rejected |
| ST-IT-014 | Missing required primary contact | Rejected |
| ST-IT-015 | Shared guardian edit | Authorized impact only |
| ST-IT-016 | Emergency contact change | No unintended shared overwrite |
| ST-IT-017 | Same address | Correct copy |
| ST-IT-018 | Admission before DOB | Rejected |
| ST-IT-019 | Invalid academic year | Rejected |
| ST-IT-020 | No section configured | Not required |
| ST-IT-021 | No shift/group configured | Not required |
| ST-IT-022 | Invalid academic combination | Rejected |
| ST-IT-023 | Duplicate effective enrollment | Rejected |
| ST-IT-024 | Roll zero/negative/fractional | Rejected |
| ST-IT-025 | Duplicate roll | Rejected |
| ST-IT-026 | Concurrent allocation | Unique valid roll |
| ST-IT-027 | Missing compulsory subject source | Unavailable |
| ST-IT-028 | Invalid optional subject | Rejected |
| ST-IT-029 | Invalid/oversized file | Rejected |
| ST-IT-030 | Unauthorized document reference | Rejected |
| ST-IT-031 | Invalid Excel structure | No import |
| ST-IT-032 | Invalid/unreviewed row | Not committed |
| ST-IT-033 | Stale preview | Revalidate |
| ST-IT-034 | Invalid status target/change | Rejected |
| ST-IT-035 | Automatic field tampering | Rejected or safely ignored |
| ST-IT-036 | Failed dependent save | No unintended partial update |
74 cumulative planned tests (14+24+36); 64 rule IDs (24+40); zero executed; 10 separate project-wide design tests.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| ST-IF-001 | Birth registration applicability/duplicate resolution | M06-06/08 |
| ST-IF-002 | Gender/religion/relationship approved values | M06-06 |
| ST-IF-003 | Father/mother/shared guardian mapping | M06-08 |
| ST-IF-004 | Emergency contact storage | M06-06/08 |
| ST-IF-005 | Admission/effective dates/historical correction | M06-06/08 |
| ST-IF-006 | Roll allocation/sequence/reuse | M06-06/08 |
| ST-IF-007 | Academic combination/subject eligibility | M12/M06-07/08 |
| ST-IF-008 | Import template/batch/idempotency | M06-05/06/08 |
| ST-IF-009 | Private file validation/retention/replacement | M06-06/08 |
| ST-IF-010 | Revision guard/account eligibility/canonical conversion | M05/M06-07/08/M10/M11/M27 |
30 recorded findings including previous 20; overlapping, not distinct runtime defects.

## Original design and status
Full original effective CSS cascade authoritative; DP-001–015/DP-TC-001–010. White cards, navy headings, original red primary/blue secondary actions, Segoe UI, required indicator, field-level error/read-only distinction, mobile stacked forms; logo/sidebar/topbar/waves and original responsive behavior unchanged. All previews conceptual. M06-05 proposal authorized only. No source, migration, schema or runtime tests.
