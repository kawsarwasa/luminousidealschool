# M06 — Student Management: Business Rules
- M06-06 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ১১০টি Business Rule, ১২টি Business Decision, ৪০টি Acceptance Test, ১২টি Dependency Finding, Permanent Student Identity ও Duplicate Resolution, Shared Guardian ও Emergency Contact Policy, পাঁচটি Profile Status ও সাতটি Enrollment Status, Effective Date ও Historical Placement, Capacity ও Roll Allocation, Subject Assignment, All-or-Nothing Excel Import ও Idempotency, Private Document ও Report Security, Admission ও Promotion Ownership, M05 Eligibility, Atomic Transaction, Shared Audit/Event Infrastructure, Historical Record Preservation এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-06 Documentation Push করে যাচাই করো। এরপর M06-07 Module Integration-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Functions](01_Function_List.md), [Pages](02_Page_Inventory.md), [Structure](03_Page_Structure.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Master SRS](../../master/School_Management_Master_Plan.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04 business rules](../M04_School_Configuration/06_Business_Rules.md), [M05 business rules](../M05_User_Permission_Management/06_Business_Rules.md).
- 110 business rules, 12 decisions, 40 planned tests, 12 findings. Retain 40 functions, 11 pages, 57 sections, 88 inputs, 56 outputs, 7 baseline table designs. No schema or source change.

## Identity and duplicate review
Separate permanent UUID/code, guardian relationship, enrollment, history, and M05 account/authorization. New code ST-000001 onward, minimum six digits expanding as needed, max 40 chars existing SRS, school-wise atomic sequence, immutable, never reused; sequence gaps acceptable. Authorized valid unique legacy code preserved; no year/class embedded for new format. Re-admission same verified identity. Exact sequence storage M06-08.
Same code blocks duplicate creation; same normalized nonblank birth registration requires blocking review, identical valid number cannot identify two separate students; evidence-supported correction required. Same name+DOB possible duplicate; phone hint only, siblings valid; no automatic merge. Review decisions reuse verified existing identity, evidence-supported separate identity, cancel/correct; audit reason and decision. Missing number not fabricated. Exact normalization/format and conditional requirement remain carry-forward.
Age derived as of explicit reference date, completed years; Feb 29 anniversary last day of February in non-leap year; month-end-adjusted years/months/days where needed. Reference before DOB invalid. Admission-specific official age eligibility policy takes precedence when applicable. No stored mutable age.

## Guardians
Shared guardian master reused for verified same person; father/mother from actual relationship, no fabricated parent data. Active profile exactly one effective primary and valid primary contact. Primary replacement atomic. Emergency designation optional, multiple when appropriate; optional separate student-specific contact, never overwrite shared phone. Shared name/occupation/phone update separate authority and impact review; student relationship change affects only selected student. Unlink validates primary/contact/dependencies; no unauthorized linked student disclosure. No guardian portal. Emergency storage and relationship history M06-08.

## Profile lifecycle
| Value | Meaning |
|---|---|
| active | Effective institution relationship |
| inactive | Temporarily inactive |
| withdrawn | Student left studies |
| transferred_out | Transferred to another institution |
| graduated | Completed applicable institutional program |
Active may inactivate/withdraw/transfer out or graduate through applicable M27 completion workflow. Inactive may reactivate with review or applicable terminal transition. Withdrawn/transferred-out require verified re-admission; graduated exceptional approved correction/re-admission, not ordinary edit. Revalidate identity, current eligibility, guardian, academic context, M05; never restore old session/enrollment automatically. Profile active without selected-year enrollment remains possible. On withdrawal/transfer/inactivation review all applicable effective enrollments and close/transition as authorized, preserve history and published records. No referenced profile hard delete.

## Enrollment lifecycle and dates
| Value | Meaning |
|---|---|
| active | Effective active enrollment within dates |
| inactive | Authorized inactive enrollment |
| completed | Academic enrollment completed |
| replaced | Superseded same-year placement |
| withdrawn | Student withdrew |
| transferred_out | Transferred outside institution |
| cancelled | Invalid registration reversed by authorized correction |
Effective_from inclusive, effective_to exclusive/null open; one effective placement at a time per student/year; no overlapping placement periods. Normal placement/status effect current institution local date; backdated migration/correction requires evidence, authority and dependency review. Future-year enrollment via authorized admission/promotion, no current eligibility before effective date. Example VI-A roll 12 Jan 1 to July 1 exclusive (replaced); VI-B roll 18 from July 1 (active), same student code, original exam candidate/marks remain. No automatic historical rewrite; M20/M21 own corrections. Year activation no promotion; M27 creates new target-year enrollment including repeat or applicable completion. Archived year history available, new operations respect M04 policy.
Check configured M12 class_section capacity for new enrollment/placement, 0 means no seats, missing not zero/unlimited. No silent overcapacity. Concurrent allocation and admission seat reservation contract M06-07/M10/M11/M12. Valid optional dimensions only, no fake sections.

## Roll and subject policy
Manual positive integer 1..2147483647. Automatic highest previously committed roll in same year-specific class_section_id + 1; never reuse prior committed roll for another student in same context; never-used gaps manual allowed. Same student returning to previous context may regain own old roll only after dependency/current context review, no taking another student's roll. New year new context. Preview provisional, final lock/constraint/revalidation. Exam roll M20 separate. Historical roll reservation and non-overlap constraints beyond baseline partial uniques pending M06-08.
M12 authoritative compulsory/group subject list, automatic assignment; optional from valid applicable options, no duplicate assignment. Academic change revalidates subjects and existing exam dependencies. Prior examination/published result subject snapshot unchanged; missing configuration unavailable not success. M06 no GPA/result calculation.

## Import policy
All-or-nothing, 10 MB XLSX, 2000 nonblank data rows, approved versioned template, same validators as manual, no macros/formula execution/arbitrary file links. Complete validation partition total=valid+error+review, error precedence, one count per row. Any blocking issue blocks entire batch. Example 98 valid/2 errors → zero student writes until all resolved. Confirm revalidates authority/revision/identity/roll/capacity/subjects; atomic profile/guardian/enrollment/subject/audit/outbox transaction; failed commit no partial business records. Lifecycle uploaded → validating → review required or ready → committing → committed or failed; expired/cancelled no pending commit. Corrected file revalidated. Repeated committed request returns original authorized outcome, no duplicate writes. Same student repeated within file blocks review; verified existing identity reused only where operation permits, existing same-year effective enrollment blocked, no arbitrary bulk profile overwrite. Duplicate roll within file or DB error. Staging context expires after 24 hours; durable safe outcome and audit remain, retention implementation pending. Performance/security tests later.

## Transactions and ownership
M10/M11 own approved admission/conversion (one canonical reference, idempotent); M06 canonical profile/enrollment service. After admission readiness direct registration limited to authorized existing student/migration. M27 owns promotion and graduation workflow; new enrollment same student/account identity. M05 owns account provisioning/eligibility/auth; account creation not universally required for student registration, separate actual result/retry. M05 re-evaluation on eligibility changes and coordinated current authorization, no stale grant. One registration transaction for applicable profile/guardian/enrollment/roll/subjects/metadata/audit/outbox. Private binary staged outside DB, attach only authorized validated reference, failed transaction orphan cleanup/reconciliation. Commit before dispatch, shared event_outbox/event_deliveries and critical_events, idempotent consumers, current authorization independent of refresh. Self-approval only explicit authority and approved policy; independent review never bypassed. No new shared infrastructure.

## Private media and reports
Photo JPEG/PNG/WebP 5 MB; documents PDF/JPEG/PNG 10 MB/file, stricter shared security applies. Private staging, type/content/MIME/size/decoding/safety checks, authorized attachment, replace/archive dependency and audit, historical references retained. Temporary uploads/import context/generated report artifacts expire 24 hours, not permanent data retention. No public links or unnecessary personal data. Permanent retention/disposal according to approved policy, not arbitrary deletion; issued M04 snapshots unchanged. Report generate/export/download/print separate as applicable, current authorization/filter snapshot, typed Excel formula injection protection, Bangla and approved branding.

## Count classification and historical outputs
Profile active vs non-active (inactive/withdrawn/transferred_out/graduated). Enrollment active within reference period; inactive classification inactive/withdrawn/transferred_out; completed historical not active, replaced historical placement not extra student count, cancelled excluded valid roster. Historical total need not equal active+inactive if completed separate. Distinct authorized student IDs, selected-year count distinct from permanent profile; preserve M03 DASH-KPI-001–006, DASH-INT-005, DASH-EVT-004/005; promotion not new admission. Historical roster reference date/future planning and M03 selected-year semantics carry-forward M06-07/08; no silent changes to approved KPI. Published result/issued marksheet historical context unchanged. Exact gender/relationship list, country-specific birth registration format, permanent retention remain unresolved; no guessed constraints.

## Business rules
### Authorization & common
| ID | Requirement |
|---|---|
| ST-BR-001 | Trusted institution context for all operations |
| ST-BR-002 | Current M05 authentication and authorization mandatory |
| ST-BR-003 | No hardcoded permission by role name |
| ST-BR-004 | Grant-specific academic and object scope |
| ST-BR-005 | Reject cross-school references/operations |
| ST-BR-006 | Separate create/edit/review/approve/apply/export/print authority |
| ST-BR-007 | Self-approval only explicit permission and applicable policy |
| ST-BR-008 | Mandatory independent review cannot be bypassed |
| ST-BR-009 | Confirmation does not confer authority |
| ST-BR-010 | Fail closed on missing security-critical dependency |

### Identity
| ID | Requirement |
|---|---|
| ST-BR-011 | One permanent internal identity per student |
| ST-BR-012 | Institution-wise unique immutable student code |
| ST-BR-013 | New code ST- prefix, minimum six-digit sequence |
| ST-BR-014 | Concurrent-safe allocation; no code reuse |
| ST-BR-015 | Preserve valid unique legacy code in authorized migration |
| ST-BR-016 | No automatic merge by name/DOB/phone |
| ST-BR-017 | No duplicate creation before normalized nonblank birth registration conflict resolved |
| ST-BR-018 | Audit duplicate review reason and decision |
| ST-BR-019 | Verified re-admission reuses identity |
| ST-BR-020 | Age derived from reference date |

### Guardian
| ID | Requirement |
|---|---|
| ST-BR-021 | Reuse verified guardian master |
| ST-BR-022 | Shared phone not proof of identity |
| ST-BR-023 | Father/mother from guardian relationship |
| ST-BR-024 | Active profile exactly one effective primary guardian and valid primary contact |
| ST-BR-025 | Atomic primary guardian replacement |
| ST-BR-026 | Relationship and primary/emergency designation student-specific |
| ST-BR-027 | Separate authority and impact review for shared master edit |
| ST-BR-028 | Separate emergency contact never overwrites shared phone |
| ST-BR-029 | Validate contact/dependencies before unlink |
| ST-BR-030 | No unauthorized linked student disclosure |

### Profile lifecycle
| ID | Requirement |
|---|---|
| ST-BR-031 | Use five approved profile statuses |
| ST-BR-032 | New active profile meets identity and primary contact validation |
| ST-BR-033 | Profile and enrollment status distinct |
| ST-BR-034 | No automatic inactivation for missing new-year enrollment |
| ST-BR-035 | Review all applicable effective enrollments and authorized closure on inactivation/withdrawal/transfer |
| ST-BR-036 | Record status target, reason, effective date, actor |
| ST-BR-037 | Graduation via applicable M27 completion workflow |
| ST-BR-038 | Revalidate eligibility for reactivation/re-admission |
| ST-BR-039 | No automatic restoration of old session or enrollment |
| ST-BR-040 | No hard deletion of referenced profile destroying history |

### Enrollment
| ID | Requirement |
|---|---|
| ST-BR-041 | Valid M04 year |
| ST-BR-042 | Valid enabled M12 context for new assignment |
| ST-BR-043 | Conditional section/shift/group |
| ST-BR-044 | At most one effective placement per student per year at a time |
| ST-BR-045 | No overlapping effective periods; exclusive end |
| ST-BR-046 | Normal changes current local date; backdate controlled migration/correction only |
| ST-BR-047 | Future-year enrollment no premature current eligibility |
| ST-BR-048 | Preserve prior version on same-year placement change |
| ST-BR-049 | Check capacity and concurrent allocation |
| ST-BR-050 | Year activation creates no enrollment or promotion |

### Roll
| ID | Requirement |
|---|---|
| ST-BR-051 | Positive roll within signed integer limit |
| ST-BR-052 | Separate manual/automatic mode |
| ST-BR-053 | Automatic highest committed roll in context + 1 |
| ST-BR-054 | No duplicate active roll in effective class_section_id |
| ST-BR-055 | No reassignment of previously committed roll to another student in same context |
| ST-BR-056 | Manual unused gaps allowed |
| ST-BR-057 | Preview not reservation guarantee |
| ST-BR-058 | Final revalidation and atomic allocation |
| ST-BR-059 | Preserve historical and exam dependencies on roll change |
| ST-BR-060 | Academic roll distinct from M20 examination roll |

### Subjects
| ID | Requirement |
|---|---|
| ST-BR-061 | M12 owns subject master |
| ST-BR-062 | Enrollment-specific assignment |
| ST-BR-063 | Valid compulsory subjects automatically assigned |
| ST-BR-064 | Group subjects follow valid group configuration |
| ST-BR-065 | Optional subject only valid applicable option |
| ST-BR-066 | No duplicate subject assignment per enrollment |
| ST-BR-067 | Revalidate combination on academic context change |
| ST-BR-068 | Missing source not empty successful assignment |
| ST-BR-069 | No silent overwrite of historical subjects/exam dependencies |
| ST-BR-070 | No grade/GPA/result calculation in M06 |

### Documents & privacy
| ID | Requirement |
|---|---|
| ST-BR-071 | Private student photo/documents |
| ST-BR-072 | Validate approved format/content/MIME/size |
| ST-BR-073 | Reject unsafe/executable content |
| ST-BR-074 | Separate upload/view/replace/download/archive authority |
| ST-BR-075 | Replacement preserves required historical reference |
| ST-BR-076 | No archive/delete referenced document without dependency review |
| ST-BR-077 | 24-hour temporary upload expiry; committed reference retained |
| ST-BR-078 | Reconcile staged/orphaned files after failed transaction |
| ST-BR-079 | Minimize sensitive personal data |
| ST-BR-080 | No public URL/unauthorized original file/authentication secret |

### Bulk import
| ID | Requirement |
|---|---|
| ST-BR-081 | Versioned approved XLSX template |
| ST-BR-082 | 10 MB/2000 data row limit retained |
| ST-BR-083 | Same authoritative validation as manual |
| ST-BR-084 | No student writes on upload/preview |
| ST-BR-085 | Distinct valid/error/review-required counts |
| ST-BR-086 | Any blocking error or unresolved review blocks whole batch |
| ST-BR-087 | All-or-nothing business transaction |
| ST-BR-088 | Revalidate batch revision, current authority, identity, roll and capacity at confirmation |
| ST-BR-089 | Repeated committed request does not duplicate records |
| ST-BR-090 | 24-hour temporary import context expiry; durable safe outcome/audit |

### Integration & transaction
| ID | Requirement |
|---|---|
| ST-BR-091 | No duplicate M10/M11 admission approval workflow |
| ST-BR-092 | Canonical admission conversion idempotent |
| ST-BR-093 | M27 owns bulk promotion |
| ST-BR-094 | Promotion new enrollment; stable student/account identity |
| ST-BR-095 | Applicable profile/guardian/enrollment/subject registration changes atomic |
| ST-BR-096 | Separate actual M05 provisioning result |
| ST-BR-097 | Re-evaluate current M05 authorization when student eligibility changes |
| ST-BR-098 | Business change, applicable audit and outbox same transaction |
| ST-BR-099 | Dispatch after commit; idempotent retry |
| ST-BR-100 | Delayed consumer refresh never grants unauthorized access |

### Output, reports & history
| ID | Requirement |
|---|---|
| ST-BR-101 | Separate profile and selected-year enrollment counts |
| ST-BR-102 | Distinct authorized student count |
| ST-BR-103 | Non-active profile = inactive/withdrawn/transferred_out/graduated |
| ST-BR-104 | Cancelled excluded from valid roster; replaced history not duplicate counted |
| ST-BR-105 | Historical output uses historical placement/reference |
| ST-BR-106 | No retroactive overwrite of published result/issued marksheet |
| ST-BR-107 | Current authority and filter snapshot for generation/delivery |
| ST-BR-108 | M04 branding, safe metadata, Bangla rendering and Excel formula injection protection |
| ST-BR-109 | 24-hour temporary report artifact expiry; issued document policy unchanged |
| ST-BR-110 | Original CSS cascade/shared components/design protection retained |

## Business decisions
| ID | Topic | Decision |
|---|---|---|
| ST-DEC-001 | Permanent Student Code | ST- prefix, school sequence, immutable |
| ST-DEC-002 | Duplicate Identity | Authorized review; no automatic merge |
| ST-DEC-003 | Guardian Management | Shared master and student-specific relationships |
| ST-DEC-004 | Profile Lifecycle | Five statuses |
| ST-DEC-005 | Enrollment Lifecycle | Seven statuses and effective dates |
| ST-DEC-006 | Same-year Transfer | Preserve old placement, new effective version |
| ST-DEC-007 | Roll & Capacity | Concurrent-safe allocation; historical roll protected |
| ST-DEC-008 | Subject Assignment | M12-derived compulsory/group/optional |
| ST-DEC-009 | Bulk Import | All-or-nothing, revalidation, idempotency |
| ST-DEC-010 | Private Files & Reports | Restricted access; temporary artifacts expire after 24 hours |
| ST-DEC-011 | Admission, Promotion & Accounts | Canonical workflows with separate ownership |
| ST-DEC-012 | Transactions, Authorization & History | Atomic changes, shared audit/outbox, current access and history |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-BT-001 | Concurrent registration | Unique permanent codes |
| ST-BT-002 | Promotion | Original code retained |
| ST-BT-003 | Legacy code migration | Unique code preserved |
| ST-BT-004 | Same birth registration | Duplicate creation blocked |
| ST-BT-005 | Same name/DOB | Review, no auto merge |
| ST-BT-006 | Same guardian phone | No auto merge |
| ST-BT-007 | Existing guardian link | No duplicate master |
| ST-BT-008 | Shared phone update | Authorized shared effect |
| ST-BT-009 | Student-specific primary change | Other students unchanged |
| ST-BT-010 | Primary removed without replacement | Active profile change rejected |
| ST-BT-011 | Emergency contact change | Shared phone unaffected |
| ST-BT-012 | Cross-school student | Denied |
| ST-BT-013 | Unauthorized academic scope | Denied |
| ST-BT-014 | Unauthorized self-approval | Rejected |
| ST-BT-015 | Mandatory independent review | Self-approval blocked |
| ST-BT-016 | Active profile without new-year enrollment | Profile unchanged |
| ST-BT-017 | Withdrawal | Status/history/eligibility correctly handled |
| ST-BT-018 | Verified re-admission | Same permanent identity |
| ST-BT-019 | Reactivation | Old session not restored |
| ST-BT-020 | Year activation | No automatic promotion |
| ST-BT-021 | Duplicate effective enrollment | Rejected |
| ST-BT-022 | Same-year section transfer | Old placement preserved |
| ST-BT-023 | Overlapping placement periods | Rejected |
| ST-BT-024 | Future effective enrollment | No premature eligibility |
| ST-BT-025 | Capacity exceeded | Blocked |
| ST-BT-026 | Concurrent auto rolls | Unique final allocations |
| ST-BT-027 | Previously used roll to another student | Rejected |
| ST-BT-028 | Invalid optional subject | Rejected |
| ST-BT-029 | Missing compulsory source | No false success |
| ST-BT-030 | Historical result after placement change | Preserved |
| ST-BT-031 | Unauthorized document | Denied |
| ST-BT-032 | Expired upload | No attachment |
| ST-BT-033 | Import one error row | Whole batch blocked |
| ST-BT-034 | Unresolved duplicate import row | No commit |
| ST-BT-035 | Stale import preview | Revalidate |
| ST-BT-036 | Import failure | No partial business records |
| ST-BT-037 | Repeated committed batch | Original result; no duplication |
| ST-BT-038 | Repeated admission conversion | Same canonical outcome |
| ST-BT-039 | Delayed auth refresh | Unauthorized action blocked |
| ST-BT-040 | Revoked report authority | Future delivery blocked |
144 cumulative planned tests (14+24+36+30+40); 206 rule IDs (24+40+32+110); 0 runtime tests. Project-wide 10 design tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| ST-BF-001 | Concurrent code sequence and legacy collision | M06-08 |
| ST-BF-002 | Birth registration normalization and duplicate review persistence | M06-08 |
| ST-BF-003 | Shared guardian authority and student-specific emergency contact | M06-07/08 |
| ST-BF-004 | Profile/enrollment status history representation | M06-08 |
| ST-BF-005 | Same-year versions and effective period constraint | M06-08 |
| ST-BF-006 | Historical roll reservation/reuse | M06-08 |
| ST-BF-007 | Capacity, admission reservation and concurrent enrollment | M06-07/M10/M11/M12 |
| ST-BF-008 | Subject change/exam dependency | M06-07/M12/M20/M21 |
| ST-BF-009 | Import batch/row state, review, idempotency | M06-08 |
| ST-BF-010 | Private file staging/replacement/retention/cleanup | M06-07/08/implementation |
| ST-BF-011 | Canonical conversion/promotion, M05 eligibility and coordinated transaction | M06-07/M10/M11/M27 |
| ST-BF-012 | Exact permission registry, value lists, historical KPI dates, report policy | M06-07/08, STEP 00.07 |
52 recorded findings including prior 40, overlapping not distinct defects. Seven baseline table designs remain; historical roll reservation, effective periods, sequence, emergency contact, document metadata, status history, import batch persistence need M06-08 review. No new table/column approved. Original index.html/dashboard.html/logo, full effective CSS cascade, shared components, DP-001–015/DP-TC-001–010 preserved. Examples conceptual, no implementation. M06-07 proposal authorized only.
