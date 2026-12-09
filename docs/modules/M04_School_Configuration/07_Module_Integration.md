# M04 — School Configuration: Module Integration
- Step M04-07 / Phase 00 — STEP 00.02; Revision 01
- APPROVED by owner 2026-12-09
- Approval: “M04-এর প্রস্তাবিত ২৬টি Module Mapping, ১৫টি Integration Contract, ১৬টি Event Family, ১৪টি Event Payload Field, ১২টি Request ও ১২টি Response Field, ৯টি Response Status, ৫১টি Output Traceability, ৩০টি Integration Rules, ২৪টি Integration Acceptance Test, ১০টি Dependency Findings এবং Security, Version Protection ও Integration Architecture অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-07 Documentation Push করে যাচাই করো। এরপর M04-08 Database Mapping-এর কাজ শুরু করো।”
- References: [M04-01](01_Function_List.md), [M04-02](02_Page_Inventory.md), [M04-03](03_Page_Structure.md), [M04-04](04_Input_Specification.md), [M04-05](05_Output_Specification.md), [M04-06](06_Business_Rules.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M01](../M01_Public_Website_Final_Specification_V1.0.md), [M02](../M02_Content_Management_System_Final_Specification_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md).
- Shared Django modular monolith logical service contracts, not 26 separate APIs/microservices or required new broker. Four modes: live configuration read, default inheritance for new records, pinned version reference, historical issued snapshot. No source or schema changes.

## Related modules (26, excluding M04)
| Module | Name | Configuration | Behavior |
|---|---|---|---|
| M01 | Public Website | Identity/logo/medium/calendar | Approved public projection |
| M02 | CMS | Identity/medium/locale | Editorial content and filters |
| M03 | Admin Dashboard | Identity/year/medium/calendar/history | Refresh authorized context and outputs |
| M05 | User & Permission | Institution context | Bidirectional authorization |
| M06 | Student | Year/medium | Enrollment defaults and validation |
| M07 | Teacher | Medium/year/locale | Assignment context; supplies staff references |
| M08 | Employee | Identity/locale | Display; supplies staff references |
| M09 | HR | Working days/holidays | HR policy owns leave; designation references |
| M10 | Manual Admission | Year/medium | Context and dependency validation |
| M11 | Online Admission | Year/medium/identity | Public applicable options |
| M12 | Class & Subject | Year/enabled mediums | Owns class/shift and applicability references |
| M13 | Curriculum & Syllabus | Medium | Academic scope |
| M14 | Manual Class Routine | Calendar/period/shift | New draft defaults |
| M15 | Automatic Class Routine | Calendar/period/shift | Generation constraints |
| M16 | Printable ID Card | Identity/template/signatory | New card generation |
| M17 | Question Bank | Medium/locale | Curriculum-based context; M13 owns classification context |
| M18 | Manual Question Paper | Identity/template | New paper layout |
| M19 | Automatic Question Generator | Identity/template | Generated paper branding |
| M20 | Examination | Year/calendar/grading/exam defaults | Approved configuration and version reference |
| M21 | Automatic Result | Grading/exam rule references | Pinned M20 version, not live defaults |
| M22 | Marksheet | Template/branding/signatory | Published result document |
| M23 | Admit Card | Template/branding/signatory | Exam candidate document |
| M24 | Automatic Seat Plan | Template/branding | Applicable print layout |
| M25 | Student Portal | Identity/year/locale | Authorized student context |
| M26 | Teacher Portal | Identity/year/locale | Authorized teacher context |
| M27 | Student Promotion | Source/target year/medium | Eligibility context, no auto-promotion |

## Logical integration contracts
| ID | Name | Direction | Trace | Logical fields | Behavior |
|---|---|---|---|---|---|
| SC-INT-001 | Institution Identity & Branding | Outbound M04 → M01/M02/M03/documents | SC-001–009; OUT-002 | institution_id UUID; name_bn text; name_en nullable text; eiin nullable text; education_board reference; logo_reference media reference; established_year nullable integer; official_address text; official_phone/email nullable text; configuration_version integer | Live read or issued snapshot; public projection only approved fields |
| SC-INT-002 | Academic Year Context | Outbound → M03,M06,M10–M12,M14/M15,M20,M25–M27 | SC-010–012; OUT-003,SUM-001,TBL-001 | academic_year_id UUID; academic_year_name text; start_date/end_date date; lifecycle_status enum; is_default_active derived bool | Default context + explicit year reference; existing records/drafts and selected URL context unchanged |
| SC-INT-003 | Academic Medium Registry | Outbound → M01/M02/M03,M06/M07,M10–M13 | SC-013/014; OUT-004,SUM-002/006 | medium_id UUID; medium_code/name text; is_enabled bool; is_default derived bool | Validated enabled options intersect M12 applicability; history can resolve disabled mediums |
| SC-INT-004 | Academic Calendar | Outbound → M01,M03,M09,M14/M15,M20 | SC-015–019,FLT-002; OUT-005/006,SUM-003/007–010,AO-002/003 | academic_year_id; scope_start_date/end_date; weekly_working_days; effective_holidays; weekly_closed_dates; unique_holiday_dates; effective_working_days; calendar_version_reference | Shared date-scoped calculation; HR leave policy stays M09; public policy applies |
| SC-INT-005 | Period & Break Defaults | Outbound → M14/M15 | SC-021–025,X-007,FLT-002/007; OUT-007,TBL-005,AO-004 | academic_year_id; shift_id nullable; period_count; duration_minutes; start_time; break_after; break_duration; generated_periods; total_teaching_minutes; ending_time | New draft/generation defaults; not teacher/subject/room assignment |
| SC-INT-006 | Grading Scale Version | Outbound → M20/M21/M22 | SC-026–030,X-003; OUT-008/009,TBL-006/007 | grading_scale_id; grading_scale_version_id; version_number; applicable_class_ids; grade_rules; maximum_gp if applicable; pass_percentage version-specific; gpa_precision version-specific; status | Immutable approved reference pinned by exam; no retroactive result changes |
| SC-INT-007 | Examination Defaults | M04/M20 → M20/M21 | SC-031–033; OUT-010 | default_pass_percentage; default_gpa_precision; default_exam_rule_profile_id; configuration_version | New defaults only; approved exam-specific rules > selected approved rule version > school defaults; no invalid overrides; M20 owns profiles |
| SC-INT-008 | Document Template Version | Outbound → M16,M18/M19,M22–M24,reports | SC-034–040,043,X-004/008; OUT-011/012,AO-007 | template_id; template_version_reference; document_type; template_name; paper_size; header_text; footer_text; show_logo; signatory_assignments; seal_reference restricted; is_effective_default | Approved version + issued snapshot; source owns actual content/layout |
| SC-INT-009 | Authorized Signature & Seal | Restricted outbound → authorized document services | SC-040–042,X-001/002/004/008; OUT-013 | authorized_signatory_id; staff_id; designation_id; authorization_status; effective_from/to; asset_reference internal; document_type; position | Protected renderer only; no original file/private URL in normal response; reprint original snapshot |
| SC-INT-010 | Localization Settings | Outbound → applicable modules | SC-044–047,A-005; OUT-014 | default_ui_language; document_language; date_format; time_format; timezone | School defaults; permitted M05 user preference may override personal UI only; official doc policy source |
| SC-INT-011 | Configuration Readiness, Version & History | Restricted outbound → M03/M05/operational services | OUT-001/015,SUM-004/005,TBL-010,AO-008 | configuration_version; effective_at; configuration_category; readiness_status; change_reference; workflow_status; actor_reference; authorized_actions | Permission scoped; only actual submitted reviews count as pending; no new dashboard KPI |
| SC-INT-012 | User & Permission Context | Inbound M05 → M04 | Authorization | Current user; institution scope; effective permissions; approval policy | Server derived; no duplicate roles |
| SC-INT-013 | Academic Structure References | Inbound M12 → M04 | Class/shift scope | Class ID; shift ID; medium applicability; effective status | No duplicate academic master |
| SC-INT-014 | Staff & Designation References | Inbound M07/M08/M09 → M04 | Signatory eligibility | Staff ID; designation; employment status; effective appointment | No duplicate staff |
| SC-INT-015 | Operational Dependency Validation | Inbound source modules → M04 | Blocking actions | Operational dependency; blocking records; published conflicts | Clear/Warning/Blocked/Unavailable; unavailable never clear |
Prefixes abbreviated in trace are SC-. Field names logical, not final columns or endpoints. M05/M12/M07/M08/M09/M20 provide source references; never create duplicate masters. M01 INT-002, M02 CMS-INT-003, M03 DASH-INT-003 preserved.

### Operational dependency checks (SC-INT-015)
| Action | Sources |
|---|---|
| Year archive | M06,M10/M11,M14/M15,M20/M21,M27 |
| Medium disable | M06/M07,M10–M13, applicable exam/routine sources |
| Working days/holiday change | M14/M15,M20,M09 |
| Period change | M14/M15 |
| Grading assignment | M12,M20/M21 |
| Signature authorization | M07/M08/M09,M05 |
| Template replacement | Relevant document modules |
Clear = verified no blocker; Warning = impact/review; Blocked = cannot apply; Unavailable = source not verified, never clear. Recheck before apply.

## Event families
| ID | Event | Owner | Effect |
|---|---|---|---|
| SC-EVT-001 | InstitutionIdentityChanged | M04 | Website/CMS/dashboard/new docs |
| SC-EVT-002 | AcademicYearLifecycleChanged | M04 | Academic context refresh |
| SC-EVT-003 | AcademicMediumAvailabilityChanged | M04 | Enabled medium options |
| SC-EVT-004 | DefaultMediumChanged | M04 | New default medium |
| SC-EVT-005 | WorkingDaysChanged | M04 | Calendar/routine/HR context |
| SC-EVT-006 | HolidayConfigurationChanged | M04 | Calendar refresh/schedule conflict |
| SC-EVT-007 | PeriodDefaultsChanged | M04 | New routine defaults |
| SC-EVT-008 | GradingConfigurationChanged | M04 | New exam grading options |
| SC-EVT-009 | ExaminationDefaultsChanged | M04 | New exam defaults |
| SC-EVT-010 | DocumentTemplateChanged | M04 | New template resolution |
| SC-EVT-011 | SignatoryAuthorizationChanged | M04 | New issuance validation |
| SC-EVT-012 | SealReferenceChanged | M04 | New applicable docs |
| SC-EVT-013 | LocalizationSettingsChanged | M04 | Display/doc defaults |
| SC-EVT-014 | ConfigurationWorkflowChanged | M04 | Authorized approval/activity only; not effective settings |
| SC-EVT-015 | UserAuthorizationChanged | M05 | M04 permission refresh |
| SC-EVT-016 | StaffEligibilityChanged | Staff/HR source | Signatory eligibility recheck |
001–013 effective configuration events; 014 workflow event (not effective config); 015/016 inbound owned by source, not republished by M04 as new masters.
M03 DASH-EVT-001 maps to 001,003,004,007–013 where applicable; DASH-EVT-002 maps to 002,005,006. 014 supplies authorized workflow activity via source. No duplicate dashboard updates or unapproved new KPI/family.

### Common event envelope (14 fields)
| Field | Type | Purpose |
|---|---|---|
| event_id | UUID | Unique event |
| event_type | Text | Registry name |
| schema_version | Integer | Contract version |
| institution_id | UUID | School scope |
| source_module | Text | Owning module |
| entity_type | Text | Record type |
| entity_id | UUID | Record reference |
| configuration_version | Integer/nullable | Effective version where applicable |
| academic_scope | Object/nullable | Year/medium/shift etc. |
| changed_fields | Text array | Changed keys |
| actor_id | UUID/nullable | Actor |
| occurred_at | Timestamp | Event time |
| correlation_id | UUID | Operation correlation |
| change_reference | UUID/nullable | Change/audit reference |
Example: AcademicYearLifecycleChanged, schema_version 1, source_module M04, entity_type academic_year, entity_id new year UUID, configuration_version 12, academic_scope academic_year_id, changed_fields status/default_active_year, actor/event/correlation/change UUIDs, occurred_at 2027-01-01T09:00:00+06:00 (fictional). Related event families share correlation and applicable version. No private images, URLs, secrets or full staff data.
Validate/authorize/recheck → atomic effective settings + version + audit → commit → deliver event → consumers refresh. Rollback no effective event; delivery failure retry/reconciliation without reapplying source. Durable delivery required; reuse shared event mechanism or consider transactional outbox; actual storage/architecture pending M04-08/Phase 01. No new table approved here.

## Common requests and responses
| ID | Field | Type |
|---|---|---|
| SC-REQ-001 | Institution ID | UUID |
| SC-REQ-002 | Requesting User / Service Identity | Trusted reference |
| SC-REQ-003 | Consumer Module | Text |
| SC-REQ-004 | Contract ID | Text |
| SC-REQ-005 | Academic Year ID | Nullable UUID |
| SC-REQ-006 | Medium ID | Nullable UUID |
| SC-REQ-007 | Class ID | Nullable UUID |
| SC-REQ-008 | Shift ID | Nullable UUID |
| SC-REQ-009 | Document Type | Nullable enum |
| SC-REQ-010 | Selected Entity / Version Reference | Nullable reference |
| SC-REQ-011 | Effective Date / Date Range | Nullable date scope |
| SC-REQ-012 | Effective Permission Scope | Server-derived context |

| ID | Field | Type |
|---|---|---|
| SC-RES-001 | Contract ID | Text |
| SC-RES-002 | Response Status | Enum |
| SC-RES-003 | Authorized Data | Object/collection |
| SC-RES-004 | Institution Scope | Authorized reference |
| SC-RES-005 | Applied Academic Context | Object |
| SC-RES-006 | Effective Version | Version reference |
| SC-RES-007 | Data As Of | Timestamp |
| SC-RES-008 | Source Reference | Entity/version reference |
| SC-RES-009 | Dependency Findings | Authorized collection |
| SC-RES-010 | Validation Result | Object |
| SC-RES-011 | Error Code | Nullable text |
| SC-RES-012 | Display Message | Nullable text |
Not additional manual inputs/columns. Institution and scope server-derived. Apply only relevant fields to each contract.
| Status | Meaning | Consumer behavior |
|---|---|---|
| Success | Valid effective data | Use |
| Empty | No records in valid scope | Empty state |
| Not Configured | Setting unset | Guidance |
| Not Applicable | Not required | Hide inapplicable control |
| Unavailable | Source unavailable | Limit affected operation |
| Forbidden | No permission | Deny |
| Conflict | Version/dependency conflict | Review/correct |
| Error | Processing failed | Retry/error |
| Stale | Previously verified cache where permitted | Timestamp/warning |
Stale permitted only for authorized noncritical display, with timestamp; never for activation, grading apply, authorization or official issuance.

## Output traceability (51 unique approved IDs, shared uses overlap)
| Group | Output IDs | Contracts |
|---|---|---|
| Configuration Overview | OUT-001,SUM-001–005 | INT-001/002/003/004/011 |
| School Profile | OUT-002,RPT-001 | INT-001 |
| Academic Year | OUT-003,TBL-001,AO-001,RPT-002 | INT-002 |
| Academic Medium | OUT-004,SUM-002/006,TBL-002 | INT-003 |
| Weekly Working Days | OUT-005,SUM-003/007,TBL-003 | INT-004 |
| Academic Calendar | OUT-006,SUM-008–010,TBL-004,AO-002/003,RPT-003 | INT-004 |
| Period Structure | OUT-007,SUM-011/012,TBL-005,AO-004,RPT-004 | INT-005 |
| Grading | OUT-008/009,TBL-006/007,AO-005/006,RPT-005 | INT-006/013 |
| Exam Defaults | OUT-010 | INT-007 |
| Document Template | OUT-011/012,TBL-008,AO-007 | INT-001/008/009/010 |
| Signature & Seal | OUT-013,TBL-009 | INT-009/014 |
| Localization | OUT-014 | INT-010 |
| History & Approval | OUT-015,SUM-004/005,TBL-010,AO-008,RPT-006 | INT-011/012 |
All prefixes SC-. INT-012 authorization applies throughout; INT-015 dependency where relevant. SUM-001/004/005 repeated uses covered by overview; RPT-006 history/overview reuse.

## Effects and protection
| Change | Current display | New records | Historical |
|---|---|---|---|
| Name/logo | Refresh approved projections | New branding | Unchanged issued snapshots |
| Active year | Default context | New default | Existing enrollments/exams/drafts/explicit selected year unchanged |
| Medium disable | Options refresh | Disabled not offered | Reference preserved |
| Holiday | Calendar refresh | New calendar rules | Published schedules not rewritten; issued snapshots unchanged |
| Period | Preview refresh | New routine defaults | Published routine unchanged |
| Grading revision | Version list refresh | Applicable new version | Old exam/result pinned |
| Exam defaults | Defaults refresh | New exam defaults | Old exam rules unchanged |
| Template replacement | Default pointer refresh | New version | Old issued snapshot unchanged |
| Signatory revocation | Eligibility refresh | Block new issuance | Existing issued document unchanged |
| Locale | Format refresh | New display defaults | Stored timestamp unchanged |
Holiday example: fictional 2027-02-15; routine/exam conflicts require review, no auto rewrite. Additional working day loss 0 if already closed, else 1. M01 publication policy; M09 new applicable calculation only. Grading example: V1 A+ threshold 80, V2 90, 85% old A+, new A (sample lower threshold 70); not recalculation of old result.

## Integration rules
| ID | Rule |
|---|---|
| SC-IR-001 | M04 single authoritative school configuration source. |
| SC-IR-002 | No duplicate consumer master records. |
| SC-IR-003 | M04 does not directly change other module masters. |
| SC-IR-004 | All integration scoped to authorized institution. |
| SC-IR-005 | Shared services implement logical contracts. |
| SC-IR-006 | Operational services use effective configuration only. |
| SC-IR-007 | Draft/pending/approved-but-not-applied not effective. |
| SC-IR-008 | New default does not rewrite old record references. |
| SC-IR-009 | Year activation does not create promotion. |
| SC-IR-010 | Protect historical exams, grading and issued document versions. |
| SC-IR-011 | Deliver effective events after successful commit. |
| SC-IR-012 | No effective change event on rollback. |
| SC-IR-013 | Repeated events do not duplicate effects. |
| SC-IR-014 | Out-of-order/old events cannot overwrite new effective configuration. |
| SC-IR-015 | Related events use correlation reference. |
| SC-IR-016 | Consumer refresh failure does not reapply source change. |
| SC-IR-017 | Safe retry and reconciliation for delivery failures. |
| SC-IR-018 | Effective version and audit part of successful apply transaction. |
| SC-IR-019 | Missing source never creates fictitious reference/default. |
| SC-IR-020 | Check operational dependencies before medium disable/year archive/important apply. |
| SC-IR-021 | Unavailable dependency never clear. |
| SC-IR-022 | All consumers share calendar calculation. |
| SC-IR-023 | Detect published routine/exam conflicts without rewriting. |
| SC-IR-024 | M20/M21 follow pinned approved grading/exam rule versions. |
| SC-IR-025 | Backend checks consumer permissions and school scope. |
| SC-IR-026 | No secret/private asset content/unnecessary personal data in events. |
| SC-IR-027 | Revalidate cached authorization on permission/signatory eligibility change. |
| SC-IR-028 | Public website consumes approved public projection only. |
| SC-IR-029 | Consistent applicable versions/scope across screen/report/document. |
| SC-IR-030 | Separate approval for new integration/persistent table/architecture changes. |

## Roadmap dependency / bootstrap
Phase 01 core, 02 M04/M05, 03 M12/M13, 04 M06–M09, 05–07 admission/website/routine, 08–13 questions/exams/results/documents, 14–16 dashboard/portals/promotion/tests. Existing roadmap unchanged. Profile/locale can be configured first; year draft allowed, apply requires relevant checks; medium bootstrap requires trusted setup state proving no operational records; year calendar valid context; period shift requires M12 where applicable; grade draft possible but assignment needs M12; signatory cannot activate without staff; M20 profile unavailable until ready; common template draft possible but specialized validation later. Unimplemented verified bootstrap is not the same as failed dependency lookup.

## Dependency findings
| ID | Finding | Resolution stage |
|---|---|---|
| SC-IG-001 | Academic year lifecycle/non-default mapping | M04-08 |
| SC-IG-002 | Holiday cancellation/calendar version history | M04-08 |
| SC-IG-003 | School-level pass/GPA defaults | M04-08 |
| SC-IG-004 | Grade-only, applicability and pinned versions | M04-08,M20/M21 |
| SC-IG-005 | Signatory dates/revocation/document scope | M04-08,M05,input revision |
| SC-IG-006 | Workflow draft/pending/returned/approved persistence | M04-08 |
| SC-IG-007 | Durable delivery/idempotency/retry storage | M04-08,Phase 01 |
| SC-IG-008 | M03 two event families compatibility | M03/M04 integration verification |
| SC-IG-009 | Safe bootstrap with missing modules | M04-08,Phase 02 |
| SC-IG-010 | Template identity/version/historical snapshot | M04-08,document modules |
Retain earlier DF/IF/OF/BF findings; consolidate overlapping issues, no duplicate schema.

## Integration acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-ITG-001 | Approved identity update | Applicable M01/M02/M03 refresh |
| SC-ITG-002 | Draft profile | Effective consumer data unchanged |
| SC-ITG-003 | Logo replacement | New doc logo; old snapshot unchanged |
| SC-ITG-004 | Year activation | New default context |
| SC-ITG-005 | Year change existing enrollment | Old enrollment unchanged |
| SC-ITG-006 | Medium disable active dependency | Block |
| SC-ITG-007 | Historical disabled medium | Label resolvable |
| SC-ITG-008 | Calendar consistency | M03/M04/M14 same scope |
| SC-ITG-009 | Overlapping holidays | Unique dates all consumers |
| SC-ITG-010 | Holiday/exam conflict | Warning; no rewrite |
| SC-ITG-011 | Period defaults change | New routine draft defaults |
| SC-ITG-012 | Published routine | Unchanged |
| SC-ITG-013 | Grade revision | Old exam version preserved |
| SC-ITG-014 | School exam defaults change | Approved exam-specific rule unchanged |
| SC-ITG-015 | New default template | Correct new doc template |
| SC-ITG-016 | Staff authorization revoked | Block new signature use |
| SC-ITG-017 | Locale update | Display changes; stored time unchanged |
| SC-ITG-018 | Permission revocation | No stale permission access |
| SC-ITG-019 | Cross-school reference | Deny |
| SC-ITG-020 | Unavailable dependency | Block, not clear |
| SC-ITG-021 | Rollback | No effective event |
| SC-ITG-022 | Duplicate/out-of-order event | No duplicate/stale overwrite |
| SC-ITG-023 | Consumer refresh failure | Retry/reconcile, source apply once |
| SC-ITG-024 | Screen/report version | Consistent scope/version |
Cumulative planned tests 145 (121+24), none executed.

## Architecture
Keep frontend/public website/admin dashboard/student and teacher portals separate from backend. Planned schools services profile, academic_year, medium, calendar, period, grading, documents, configuration; permissions M05 integration; selectors authorized source reads. Shared event/dependency contracts reuse common architecture first; contracts.py/dependencies.py/events.py only candidates, not authorized file creation. Preserve logo and approved dashboard design. No code or migration. M04-08 proposal authorized, not approved.
