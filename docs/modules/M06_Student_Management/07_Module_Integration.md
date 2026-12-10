# M06 — Student Management: Module Integration
- M06-07 / Phase 00 STEP 00.02 / Revision 01; APPROVED 2026-12-10.
- Owner approval: “M06-এর প্রস্তাবিত ২৬টি Module Integration Mapping, ১৮টি Integration Contract, ১৮টি Event Family, ১৪টি Shared Event Payload Field, ১২টি Request ও ১২টি Response Field, ১০টি Integration Status, ৫৬টি Output Integration Mapping, ৩২টি Integration Rule, ৩৬টি Acceptance Test, ১২টি Dependency Finding, Canonical Admission Conversion, Capacity ও Reservation Integration, M05 Account ও Eligibility, Examination ও Historical Result Integration, Promotion ও Portal Integration, Historical Reference Date, M03 KPI Compatibility, Atomic Transaction, Idempotency, Shared Audit/Event Infrastructure, Existing Contract Compatibility এবং Original Design Protection অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M06-07 Documentation Push করে যাচাই করো। এরপর M06-08 Database Mapping-এর কাজ শুরু করো। কোনো Source Code পরিবর্তন করবে না।”
- References: [Business rules](06_Business_Rules.md), [Inputs](04_Input_Specification.md), [Outputs](05_Output_Specification.md), [Master SRS](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md), [M04 integration](../M04_School_Configuration/07_Module_Integration.md), [M05 integration](../M05_User_Permission_Management/07_Module_Integration.md), [M05 DB](../M05_User_Permission_Management/08_Database_Mapping.md).
- 26 module mappings, 18 contracts, 18 event families (11 M06-originated/7 inbound), 14 existing envelope fields, 12 request/12 response fields, 10 statuses, 56 output mappings, 32 rules, 36 tests, 12 findings. No new module/table/source change.

## Architecture and ownership
Django modular monolith with central PostgreSQL; internal service contracts not mandatory separate REST servers or microservices. M04 institution/year, M05 account/auth, M06 permanent student/guardian/enrollment/assigned subject/history, M07 teacher/assignment, M10/M11 admission approval, M12 academic master/capacity, M20 exam candidate/roll/marks, M21 result/publication, M22 issued marksheet, M23 admit card, M24 seat assignment, M27 promotion decisions. Consumers use authoritative refs; issued/published historical snapshots are not duplicate masters. Purpose-specific minimal projection. M16 printable ID only; excluded RFID/attendance/fees/accounts/guardian portal remain excluded.

## Module mappings
| Module | Name | Type | Responsibility |
|---|---|---|---|
| M01 | Public Website | Restricted/indirect | Approved public aggregates and admission/result links; no private students |
| M02 | CMS | Indirect | Approved aggregate content; no student master |
| M03 | Admin Dashboard | Direct | Student counts, distribution, enrollment, capacity |
| M04 | School Configuration | Direct | Year, medium, timezone, branding, dependency checks |
| M05 | User & Permission | Direct | Account link, authorization, eligibility, security revision |
| M07 | Teacher Management | Contextual | Authorized teaching-assignment roster |
| M08 | Employee Management | None | No direct student dependency |
| M09 | HR Management | None | No direct student dependency |
| M10 | Manual Admission | Direct | Approved conversion, profile/enrollment creation |
| M11 | Online Admission | Direct/shared | Same canonical conversion |
| M12 | Class & Subject | Direct | Structure, capacity, subject combinations |
| M13 | Curriculum & Syllabus | Indirect | Applicable curriculum from enrollment |
| M14 | Manual Class Routine | Indirect | Valid class context to published routine |
| M15 | Automatic Class Routine | Indirect | Published routine; no M06 solver input |
| M16 | Printable ID Card | Direct | Student code/name/photo/academic context; no RFID |
| M17 | Question Bank | None | No individual student data |
| M18 | Manual Question Paper | Indirect | M20 exam context only |
| M19 | Automatic Question Generator | Indirect | Approved M17/M18/M20 context |
| M20 | Examination | Direct | Eligible enrollment/subjects/candidate validation |
| M21 | Automatic Result | Direct | Historical identity/enrollment; M21 owns results |
| M22 | Marksheet | Direct | Authorized historical context |
| M23 | Admit Card | Direct | Student identity/M20 candidate |
| M24 | Automatic Seat Plan | Indirect via M20 | Approved candidate reference |
| M25 | Student Portal | Direct | Own authorized profile/subjects/history |
| M26 | Teacher Portal | Contextual | Grant-specific class/subject roster |
| M27 | Student Promotion | Direct | Source/target enrollment/history |

## Integration contracts
| ID | Contract | Direction | Principal data |
|---|---|---|---|
| ST-INT-001 | Institution & Academic Year Context | M04 → M06 | Institution/year ID, year lifecycle, medium, timezone |
| ST-INT-002 | Authentication & Authorization | M05 → M06 | Actor, authentication state, action, grant scope, authorization revision |
| ST-INT-003 | Student Identity & Profile | M06 → authorized consumers | Student UUID, permanent code, authorized identity fields, profile status |
| ST-INT-004 | Guardian & Relationship Context | M06 → authorized consumers | Guardian ref, relationship, authorized contact, primary/emergency designation |
| ST-INT-005 | Academic Structure & Capacity | M12 → M06 | Valid class-section, year, medium, optional dimensions, capacity, configuration state |
| ST-INT-006 | Enrollment & Historical Placement | M06 → consumers | Enrollment/student/year, roll, effective dates, status, previous placement |
| ST-INT-007 | Student Subject Assignment | M06 ↔ M12 | Enrollment, class-subject refs, classification, assignment result |
| ST-INT-008 | Student Statistics & Distribution | M06 → M03 | Distinct authorized student/enrollment counts, distribution, reference date, admission context |
| ST-INT-009 | Account Link & Student Eligibility | M06 ↔ M05 | Student, applicable eligibility, linked user, actual provisioning outcome |
| ST-INT-010 | Canonical Admission Conversion | M10/M11 ↔ M06 | Canonical conversion ref, approved application, student/enrollment result |
| ST-INT-011 | Promotion & Completion | M27 ↔ M06 | Approved promotion ref, source enrollment, target context, actual outcome |
| ST-INT-012 | Examination Eligibility & Dependency | M06 ↔ M20 | Student/enrollment/subject refs, exam eligibility, dependency result |
| ST-INT-013 | Result & Historical Academic Context | M06 ↔ M21 | Historical enrollment, authorized result/publication ref |
| ST-INT-014 | Printable Academic Documents | M06 → M16/M22/M23 | Authorized identity/photo, historical context, document ref |
| ST-INT-015 | Student & Teacher Portal Context | M06 → M25/M26 | Own student context or grant-specific roster |
| ST-INT-016 | Private Media & Document Service | M06 ↔ shared service | Validated private reference, metadata, lifecycle |
| ST-INT-017 | Report & Branding Context | M06 ↔ M04/M05 | Approved template/version, filters, safe dataset, delivery authority |
| ST-INT-018 | Audit, Event & Dependency Coordination | M06 ↔ shared services/consumers | Safe audit ref, envelope, correlation, dependency status |

## Admission conversion and capacity
M10/M11 share approval/conversion workflow, one canonical conversion reference. Verify approved application, identity, guardian, academic context, capacity/reservation/roll/subjects. M06 applicable profile/enrollment writes and M10/M11 admission confirmation atomic in central DB, plus audit/outbox. Failure of enrollment or confirmation rolls back new business writes; no confirmed admission without valid enrollment. Repeat conversion returns same authorized outcome. Account provisioning M05 separate authorized operation and actual outcome/retry; reuse UP-DB-018 account_provisioning_requests. No duplicate account table. After admission readiness direct registration limited to authorized migration/existing student workflow per M06-06.
Capacity available=max(0,C-O-R), C M12 configured capacity, O effective M06 occupancy, R valid unconsumed M10/M11 reservations in same context/date. Missing source not zero/unlimited; zero capacity means no seat. Reservation conversion increments occupancy and consumes reservation atomically, not counted twice; C50 O35 R8 available7 → O36 R7 available7. Without reservation valid direct enrollment decreases available by 1. Coordinate locks for enrollment, reservations and capacity changes; overcapacity blocks new operation. Reservation expiry/lifecycle M10/M11; do not invent reservation schema here.

## Examination, history, promotion and portals
M20 final exam-specific eligibility requires applicable identity/enrollment/subjects, current M05 actor. M06 provides historical reference not exam roll/marks. Example VI-A EN-001 roll12 → VI-B EN-002 roll18, same student ID; previous exam candidate/history preserved, future eligibility rechecked. M21 authoritative result/publication, M22 issued snapshot, M23 authorized candidate, M24 indirect via M20. No M06 GPA calculation or retroactive rewrite.
M27 owns recommendation/preview/review/approval/apply, M06 validates target year/context/capacity/roll/subjects, preserves identity/account/history. Promote/repeat new target enrollment; graduation applicable completion no target; unapproved no committed transition. Repeated approved reference no duplicate. Bulk promotion transaction policy M27. M04 year activation never auto-promotes.
M05 UP-INT-003/008/012 and UP-EVT-013 reused; profile status distinct from account status; current eligibility reevaluated, no old session restored. M25 own authorized records and published results; M26 valid complete grant path plus current M07/M12 assignments, not Cartesian combination; VI-A math + VII-B English does not grant VI-A English. No private roster in public/CMS or unauthorized counts.

## Event families
| ID | Canonical family | Producer | Consumer | Effect |
|---|---|---|---|---|
| ST-EVT-001 | StudentProfileCreated | M06 | M03/M05/M25 | Identity context available |
| ST-EVT-002 | StudentProfileUpdated | M06 | M16/M20/M25/M26 | Current authorized profile refresh |
| ST-EVT-003 | StudentGuardianRelationshipChanged | M06 | M06/M25 | Relationship context |
| ST-EVT-004 | GuardianMasterChanged | M06 | M06/M25 | Authorized shared guardian refresh |
| ST-EVT-005 | StudentEnrollmentChanged | M06 | M03/M05/M20/M25/M26 | Enrollment/capacity/roster/eligibility |
| ST-EVT-006 | StudentStatusChanged | M06 | M03/M05/M20/M25 | Status-dependent reevaluation |
| ST-EVT-007 | StudentRollChanged | M06 | M16/M20/M25/M26 | Academic roll context |
| ST-EVT-008 | StudentSubjectAssignmentChanged | M06 | M20/M25/M26 | Applicable subject context |
| ST-EVT-009 | StudentDocumentChanged | M06 | M06/M16/M25 | Document/photo metadata |
| ST-EVT-010 | StudentImportCommitted | M06 | M06/M03 | Committed batch outcome and aggregate refresh |
| ST-EVT-011 | StudentEligibilityChanged | M06 | M05 | Current eligibility; existing UP-EVT-013 |
| ST-EVT-012 | AcademicYearLifecycleChanged | M04 | M06 | Year context |
| ST-EVT-013 | AcademicMediumAvailabilityChanged | M04 | M06 | Enabled options |
| ST-EVT-014 | UserProfileLinkChanged | M05 | M06 | Account link context |
| ST-EVT-015 | UserAuthorizationChanged | M05 | M06 | Authorization/visibility |
| ST-EVT-016 | AcademicStructureChanged | M12 proposed | M06 | Combination/capacity recheck |
| ST-EVT-017 | AdmissionConfirmedOrReversed | M10/M11 proposed | M06/M03 | Canonical outcome reference |
| ST-EVT-018 | StudentPromotionAppliedOrCorrected | M27 proposed | M06/M03/M25 | Committed promotion outcome |
001–011 M06-originated, 012–018 inbound. M12/M10/M11/M27 names proposed, align later with existing DASH contracts; no duplicate canonical event, no cyclic reapplication. Batch and row events trigger reconciliation not additive double counts.

## Shared event envelope
| Field | Type | Responsibility |
|---|---|---|
| event_id | UUID | Unique event |
| event_type | Text | Registered canonical name |
| schema_version | Integer | Contract version |
| source_module | Text | Producer |
| institution_id | UUID | Trusted school |
| entity_type | Text | Entity category |
| entity_id | UUID | Authoritative entity ref |
| configuration_version | Nullable integer | M04 version only |
| academic_scope | Nullable object | Academic ref |
| changed_fields | Structured data | Safe changed-field identifiers |
| actor_id | Nullable UUID | Trusted actor |
| occurred_at | Timestamp | Actual occurrence |
| correlation_id | UUID | Related operation |
| change_reference | Nullable UUID | Authorized change ref |
Reuse SC-DB-021/022, UP-DB-020/021 event_outbox/event_deliveries, shared critical_events, UP-DB-015 authorization_revision, UP-DB-018 provisioning requests. event_id maps outbox.id and institution_id maps school_id. configuration_version M04 only, not student revision or authorization revision. No raw student name/registration/guardian phone/private URL/secret in envelope; authorized safe change reference and current/historical context refresh affected scopes. Example StudentEnrollmentChanged entity student_enrollment, academic_scope year/class_section, changed_fields class_section_id/roll_no/effective_from, correlation and change refs.
Authorize/revalidate sources/revision → coordinated locks → business records + audit + outbox → commit → dispatch → idempotent consumer processing. Rollback no committed effective event; delivery failure retry/reconcile, duplicate no repeated effect, out-of-order re-read current authorized source; at-least-once not exactly-once guarantee. Consumer failure does not undo valid committed source; show pending/retry separately. Security-critical source unavailable fail closed; delayed event never permits stale access. Applicable authorization-affecting changes coordinate M05 revision atomically.

## Request fields
| ID | Field | Type |
|---|---|---|
| ST-REQ-001 | Institution Context | Trusted UUID |
| ST-REQ-002 | Acting User/Service Identity | Trusted reference |
| ST-REQ-003 | Consumer/Source Module | Registered code |
| ST-REQ-004 | Integration Contract ID | Registered code |
| ST-REQ-005 | Requested Action | Registered action |
| ST-REQ-006 | Target Entity Type | Allowlisted type |
| ST-REQ-007 | Target Entity Reference | Applicable UUID/reference |
| ST-REQ-008 | Academic & Reference Date Context | Structured object |
| ST-REQ-009 | Trusted Authentication Context | Protected context |
| ST-REQ-010 | Approved Workflow & Operation Data | Applicable structured request |
| ST-REQ-011 | Expected Record Revision | Nullable revision |
| ST-REQ-012 | Correlation & Idempotency Reference | Structured reference |
Applicable protected internal request; client status does not prove authority/approval. Reuse M05 authentication.

## Response fields
| ID | Field | Type |
|---|---|---|
| ST-RES-001 | Integration Contract ID | Text |
| ST-RES-002 | Response Status | Registered status |
| ST-RES-003 | Authorization Decision | Allowed/Denied/Unavailable |
| ST-RES-004 | Authorized Data/Operation Result | Structured object |
| ST-RES-005 | Validated Institution Context | Authorized reference |
| ST-RES-006 | Applied Academic/Object Scope | Structured object |
| ST-RES-007 | Current Record & Authorization Revision | Applicable references |
| ST-RES-008 | Effective Business State | Safe structured state |
| ST-RES-009 | Data As Of | Timestamp/reference date |
| ST-RES-010 | Authorized Dependency Findings | Collection |
| ST-RES-011 | Safe Reason/Error Code | Nullable code |
| ST-RES-012 | Display Message | Safe text |
Authorization decision separate from service success; safe messages, no unauthorized existence disclosure.

## Integration statuses
| Status | Meaning |
|---|---|
| SUCCESS | Applicable operation successful; authorized empty collection permitted |
| DENIED | Insufficient current authority |
| INVALID_CONTEXT | Invalid institution/student/enrollment |
| AUTH_REQUIRED | Authentication required |
| SECURITY_STEP_REQUIRED | Applicable M05 security step |
| VALIDATION_FAILED | Business/dependency validation failed |
| CONFLICT | Record/revision changed |
| SOURCE_UNAVAILABLE | Required source unavailable |
| NOT_APPLICABLE | Contract not applicable |
| PROCESSING_ERROR | Operation failed |
Empty authorized collection SUCCESS; import pending/provisioning failed are separate business state, not new integration status.

## Dashboard and historical reference
DASH-KPI-001 distinct selected-year student; 002 effective active; 003 approved inactive; 004/005 scoped gender; 006 confirmed new admissions not promotion. Profile count separate, no duplicate join/batch counts. Reference dates: current institution-local date; explicit authorized historical as-of; completed-year roster applicable year-end; future planning explicit date and planned/effective distinction; M20 approved exam reference; issued result/document original snapshot. Year membership count not replaced by single-day roster. Historical status/effective period representation M06-08. Original M03 KPI definitions retained.

## Output traceability
| Output ID | ST-INT contract numbers |
|---|---|
| ST-OUT-001 | 002/003/006/008 |
| ST-OUT-002 | 001/002/003/004/005/006/007/010/018 |
| ST-OUT-003 | 002/003/004/006/007/009/013/016 |
| ST-OUT-004 | 002/004/018 |
| ST-OUT-005 | 001/002/005/006/012/018 |
| ST-OUT-006 | 002/006/007/012 |
| ST-OUT-007 | 002/003/016 |
| ST-OUT-008 | 002/003/005/016 |
| ST-OUT-009 | 002/003/004/005/006/007/018 |
| ST-OUT-010 | 002/006/013/018 |
| ST-OUT-011 | 002/003/006/017 |
| ST-SUM-001 | 002/003/008 |
| ST-SUM-002 | 002/003/008 |
| ST-SUM-003 | 002/003/008 |
| ST-SUM-004 | 002/006/008 |
| ST-SUM-005 | 002 + applicable dataset |
| ST-SUM-006 | 002/004 |
| ST-SUM-007 | 002/007 |
| ST-SUM-008 | 002/016 |
| ST-SUM-009 | 002/018 — import service |
| ST-SUM-010 | 002/018 — import service |
| ST-SUM-011 | 002/018 — import service |
| ST-SUM-012 | 002/018 — import service |
| ST-TBL-001 | 002/003/006 |
| ST-TBL-002 | 002/004 |
| ST-TBL-003 | 001/002/005/006 |
| ST-TBL-004 | 002/006/007 |
| ST-TBL-005 | 002/016 |
| ST-TBL-006 | 002/003/005/018 |
| ST-TBL-007 | 002/003/018 |
| ST-TBL-008 | 002/003/006/018 |
| ST-TBL-009 | 002/006/007 |
| ST-TBL-010 | 002/003/006/018 |
| ST-TBL-011 | 002/006/013 |
| ST-TBL-012 | 002/017 + selected dataset |
| ST-AO-001 | 003/010 |
| ST-AO-002 | 003 |
| ST-AO-003 | 001/005/006 |
| ST-AO-004 | 007 |
| ST-AO-005 | 009 |
| ST-AO-006 | 003/006/009 |
| ST-AO-007 | 005/006 |
| ST-AO-008 | 003/018 |
| ST-AO-009 | 004/018 |
| ST-AO-010 | 005/006/007/012/018 |
| ST-AO-011 | 003/006/009/012/018 |
| ST-AO-012 | 016 |
| ST-AO-013 | 002/018 |
| ST-AO-014 | 003/006/018 |
| ST-AO-015 | Applicable authoritative source |
| ST-AO-016 | 017 |
| ST-RPT-001 | 002/003/006/017 |
| ST-RPT-002 | 002/005/006/017 |
| ST-RPT-003 | 002/003/004/006/007/017 |
| ST-RPT-004 | 002/006/007/018/017 |
| ST-RPT-005 | 002/018/017 |
All protected outputs require INT-002 even if not repeated; sensitive media INT-016 and field authority as applicable.

## Existing contract compatibility
| Existing | M06 mapping |
|---|---|
| DASH-INT-005 | ST-INT-003/006/008 |
| DASH-EVT-004 | ST-EVT-005 |
| DASH-EVT-005 | ST-EVT-006 |
| DASH-EVT-012 | ST-EVT-017 applicable outcome |
| DASH-EVT-020 | ST-EVT-018 applicable outcome |
| SC-INT-002 | ST-INT-001 |
| SC-INT-003 | ST-INT-001/005 |
| SC-INT-008 | ST-INT-017 |
| SC-INT-010 | ST-INT-001/017 |
| SC-INT-015 | ST-INT-005/006/018 |
| SC-EVT-002 | ST-EVT-012 |
| SC-EVT-003 | ST-EVT-013 |
| UP-INT-003 | ST-INT-003/009 |
| UP-INT-004/005 | ST-INT-002 |
| UP-INT-008 | ST-INT-009 |
| UP-INT-010/011 | ST-INT-002/017 |
| UP-INT-012 | ST-INT-009/010 |
| UP-INT-013 | ST-INT-013/015 |
| UP-INT-015 | ST-INT-002/009/018 |
| UP-EVT-002 | ST-EVT-014 |
| UP-EVT-008 | ST-EVT-015 |
| UP-EVT-013 | ST-EVT-011 |
Prior IDs/meaning/ownership unchanged.

## Integration rules
| ID | Requirement |
|---|---|
| ST-IR-001 | M06 authoritative permanent student identity |
| ST-IR-002 | No duplicate student master in consumers |
| ST-IR-003 | Trusted institution scope |
| ST-IR-004 | Current M05 action/object/grant-specific authorization |
| ST-IR-005 | Fail closed if security-critical dependency missing |
| ST-IR-006 | Purpose-specific minimum projection |
| ST-IR-007 | M04 year lifecycle/enabled medium rules |
| ST-IR-008 | M12 structure/capacity authoritative |
| ST-IR-009 | No double count of capacity/occupancy/reservations |
| ST-IR-010 | Coordinated enrollment/reservation/capacity changes |
| ST-IR-011 | Student identity and applicable admission confirmation atomic |
| ST-IR-012 | Manual/online same canonical conversion |
| ST-IR-013 | Repeated conversion no duplicate |
| ST-IR-014 | M05 provisioning outcome separate |
| ST-IR-015 | Eligibility change current authorization reevaluation |
| ST-IR-016 | M27 approved promotion new enrollment stable identity |
| ST-IR-017 | Repeated promotion no duplicate target |
| ST-IR-018 | M20 final exam eligibility owner |
| ST-IR-019 | Academic roll never overwrites exam roll |
| ST-IR-020 | Preserve historical exam/marks/result context |
| ST-IR-021 | M21 result calculation/publication ownership |
| ST-IR-022 | M25 own authorized records only |
| ST-IR-023 | M26 valid grant-specific class/subject roster |
| ST-IR-024 | No private student records in public/CMS projection |
| ST-IR-025 | Reuse 14-field envelope |
| ST-IR-026 | Business change/audit/outbox same transaction |
| ST-IR-027 | Dispatch after successful commit |
| ST-IR-028 | Retry/duplicate delivery idempotent |
| ST-IR-029 | Out-of-order re-resolve authority |
| ST-IR-030 | Event delay never bypasses current authorization |
| ST-IR-031 | Separate M03 KPI/reference-date/profile count semantics |
| ST-IR-032 | Existing contracts/infrastructure/design/excluded scope retained |

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| ST-INT-T001 | Module coverage | 26 classified |
| ST-INT-T002 | Contract coverage | 18 mapped |
| ST-INT-T003 | Output coverage | 56 mapped |
| ST-INT-T004 | Cross-school | Denied |
| ST-INT-T005 | Missing auth context | Blocked |
| ST-INT-T006 | Unrelated action/scope | Denied |
| ST-INT-T007 | Disabled medium | New enrollment blocked |
| ST-INT-T008 | Invalid class-section | Rejected |
| ST-INT-T009 | Missing capacity | Unavailable not unlimited |
| ST-INT-T010 | Reservation converted | No double count |
| ST-INT-T011 | Concurrent last seat | No overcapacity |
| ST-INT-T012 | Manual conversion | Canonical profile/enrollment |
| ST-INT-T013 | Online conversion | Same canonical service |
| ST-INT-T014 | Repeat conversion | No duplicate |
| ST-INT-T015 | Admission confirmation failure | No partial new enrollment |
| ST-INT-T016 | Provisioning failure | Admission retained; retry |
| ST-INT-T017 | Withdrawal | Eligibility reevaluated |
| ST-INT-T018 | Promotion | Same identity/new target enrollment |
| ST-INT-T019 | Repeat promotion | No duplicate |
| ST-INT-T020 | Same-year transfer | History preserved |
| ST-INT-T021 | Subject change | Future exam dependency reviewed |
| ST-INT-T022 | Academic roll change | Exam roll unchanged |
| ST-INT-T023 | Published result after transfer | Preserved |
| ST-INT-T024 | Unauthorized portal | Other students denied |
| ST-INT-T025 | Cross-class subject grant | Denied |
| ST-INT-T026 | Public projection | No private disclosure |
| ST-INT-T027 | Payload | 14 fields retained |
| ST-INT-T028 | Source rollback | No effective event |
| ST-INT-T029 | Consumer failure | Durable retry; no source reapply |
| ST-INT-T030 | Duplicate delivery | No repeated effect |
| ST-INT-T031 | Out-of-order delivery | Current authorized source |
| ST-INT-T032 | Revoked before refresh | Immediately denied |
| ST-INT-T033 | Batch and row events | Count once |
| ST-INT-T034 | Historical as-of | Correct placement |
| ST-INT-T035 | Year activation | No promotion |
| ST-INT-T036 | Compatibility and design | No incompatible change |
180 cumulative planned tests (144+36), 238 rule IDs (206+32), 0 executed; 10 project-wide design tests separate.

## Dependency findings
| ID | Topic | Carry-forward |
|---|---|---|
| ST-IGF-001 | Canonical conversion persistence/unique reference | M06-08/M10/M11 |
| ST-IGF-002 | Admission confirmation transaction boundary | M10/M11/Implementation |
| ST-IGF-003 | Seat reservation ownership/expiry/locking | M10/M11/M12 |
| ST-IGF-004 | Effective period and historical roster | M06-08 |
| ST-IGF-005 | Historical roll reservation/atomic allocation | M06-08 |
| ST-IGF-006 | M05 eligibility/coordinated authorization revision | M06-08/Phase 01 |
| ST-IGF-007 | Promotion source/target/idempotency | M27/M06-08 |
| ST-IGF-008 | Exam reference date/placement dependency | M20/M21 |
| ST-IGF-009 | Historical identity/issued document snapshot | M16/M22/M23 |
| ST-IGF-010 | Private media/import staging/reconciliation | M06-08/Implementation |
| ST-IGF-011 | Future canonical event/consumer registry | Relevant modules/STEP 00.07 |
| ST-IGF-012 | Historical KPI/reporting/exact access registry | M06-08/STEP 00.07 |
64 recorded findings including previous 52; overlapping not distinct defects. M06-08 review seven baseline tables, code sequence, guardian history/emergency, effective placement, roll ownership, subject/status history, private document metadata, batch/row persistence, canonical conversion and revision. No new table count approved. Future module details/registry pending.
Original index.html/dashboard.html/logo and full effective CSS cascade authoritative; DP-001–015/DP-TC-001–010 retained. Distinguish committed business operation from pending consumer/account status. Conceptual examples only. M06-08 proposal authorized only. No source, migration or runtime tests.
