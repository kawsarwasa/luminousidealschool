# M04 — School Configuration: Business Rules
- Step M04-06 / Phase 00 — STEP 00.02; Revision 01
- APPROVED by owner 2026-12-09
- Approval: “M04-এর প্রস্তাবিত ১১০টি Business Rules, ৪০টি Business Rule Acceptance Test, ১২টি Business Decision, ৮টি Dependency Findings, Configuration Readiness, Approval Applicability Matrix, Version Management এবং Security Specification অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-06 Documentation Push করে যাচাই করো। এরপর M04-07 Module Integration-এর কাজ শুরু করো।”
- Sources: [M04-01](01_Function_List.md), [M04-02](02_Page_Inventory.md), [M04-03](03_Page_Structure.md), [M04-04](04_Input_Specification.md), [M04-05](05_Output_Specification.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md).
- 110 rules in 11 groups; 40 planned tests; 12 decisions; 8 findings. Previous 18 filter, 30 input, 24 output rules retained. No implementation/schema change.
 
## Business rules
### General Configuration

| ID | Rule |
|---|---|
| SC-BR-001 | M04 is authoritative central school-level configuration. |
| SC-BR-002 | No duplicate manual entry in consumer modules. |
| SC-BR-003 | Operational modules consume effective configuration only. |
| SC-BR-004 | Draft/pending configuration not effective. |
| SC-BR-005 | Every configuration institution-scoped. |
| SC-BR-006 | Inapplicable configuration not mandatory. |
| SC-BR-007 | Missing setting uses approved default or Not Configured, never invented values. |
| SC-BR-008 | Protect historical configuration from unauthorized changes. |
| SC-BR-009 | Basic package prioritizes necessary settings, avoids complexity. |
| SC-BR-010 | Unavailable dependency limits only affected operation, not whole software. |

### School Identity & Branding

| ID | Rule |
|---|---|
| SC-BR-011 | School name and official address required for initial setup. |
| SC-BR-012 | English name required for applicable English publication/document. |
| SC-BR-013 | EIIN and board required only where applicable. |
| SC-BR-014 | Valid unique EIIN; preserve leading zero. |
| SC-BR-015 | M04 central identity; no duplicate M01/M02 identity. |
| SC-BR-016 | Editorial About Us/Vision/Mission remains M02. |
| SC-BR-017 | Existing logo unchanged without authorized replacement. |
| SC-BR-018 | Validate and preview logo before replacement. |
| SC-BR-019 | Effective profile changes feed new website/dashboard/document outputs subject to publication policy. |
| SC-BR-020 | Previously issued identity/logo/branding snapshots unchanged. |

### Academic Year

| ID | Rule |
|---|---|
| SC-BR-021 | At most one default active year per institution. |
| SC-BR-022 | Year name unique within institution. |
| SC-BR-023 | End date not before start date. |
| SC-BR-024 | New year starts draft, not active. |
| SC-BR-025 | Overlapping date ranges warn and require dependency review; overlap alone not automatic rejection. |
| SC-BR-026 | Activate new year in one authorized transaction withdrawing old default active status. |
| SC-BR-027 | Activation does not trigger promotion, class creation, routine copy or exam creation. |
| SC-BR-028 | Referenced year never hard-deleted; significant date changes require dependency review. |
| SC-BR-029 | Current active year cannot be archived; critical unfinished work blocks archive. |
| SC-BR-030 | Archived year available for historical view and authorized report. |

### Academic Medium

| ID | Rule |
|---|---|
| SC-BR-031 | Bangla Version, English Version, English Medium from approved registry. |
| SC-BR-032 | Multiple mediums may coexist. |
| SC-BR-033 | At least one enabled medium for effective institution. |
| SC-BR-034 | Default must be enabled. |
| SC-BR-035 | Sole enabled medium may be auto-selected. |
| SC-BR-036 | Changing default among multiple requires authorized configuration action. |
| SC-BR-037 | Before disable check active enrollment, admission, classes and other operational dependencies. |
| SC-BR-038 | Block disable if operational dependency exists; historical-only references may remain while disabling. |
| SC-BR-039 | Disabled medium not offered for new enrollment/assignment; historical label preserved. |
| SC-BR-040 | Academic medium independent of UI/document language. |

### Academic Calendar

| ID | Rule |
|---|---|
| SC-BR-041 | Working days configured by academic year. |
| SC-BR-042 | Seven effective weekday states for configured year. |
| SC-BR-043 | At least one regular weekly working day. |
| SC-BR-044 | Holiday start/end within selected year; spanning years split into separate year records. |
| SC-BR-045 | End not before start; single-day holiday valid. |
| SC-BR-046 | Overlapping holidays allowed with warning. |
| SC-BR-047 | Count unique holiday and closure dates once. |
| SC-BR-048 | Canceled holiday excluded from effective calendar; history preserved. |
| SC-BR-049 | Detect published routine/exam conflicts on calendar changes; no automatic rewrite. |
| SC-BR-050 | Website/dashboard/HR/routine/report share effective calendar service. |

### Period & Break

| ID | Rule |
|---|---|
| SC-BR-051 | Period defaults scoped to year and applicable shift. |
| SC-BR-052 | Shift nullable if institution has no shift. |
| SC-BR-053 | One effective period configuration per year/shift context. |
| SC-BR-054 | Count, duration and start required when configured. |
| SC-BR-055 | Positive integer count and duration. |
| SC-BR-056 | No effective break values when break disabled. |
| SC-BR-057 | Valid break position and positive duration; no intermediate break for one period. |
| SC-BR-058 | Default period structure ends within same local day; invalid or midnight-crossing structure cannot apply. |
| SC-BR-059 | Break excluded from teaching time and teacher teaching periods. |
| SC-BR-060 | Changed defaults affect new routine draft/generation only; published routine requires separate M14/M15 action. |

### Grading & Examination

| ID | Rule |
|---|---|
| SC-BR-061 | Grading scales and rules managed by approved version. |
| SC-BR-062 | Threshold within 0–100%. |
| SC-BR-063 | No duplicate minimum threshold or grade label per version. |
| SC-BR-064 | 0% threshold and full 0–100 coverage. |
| SC-BR-065 | GP scale requires GP for every grade, within maximum GP. |
| SC-BR-066 | Grade-only missing GP not interpreted as zero. |
| SC-BR-067 | Approved grading versions immutable; revise via new version. |
| SC-BR-068 | No conflicting effective default grading assignment for same applicable class scope. |
| SC-BR-069 | School exam defaults initialize new applicable configuration; approved exam-specific rules take precedence. |
| SC-BR-070 | M20/M21 pin grading and exam rule versions; new version does not change old results. |

### Document Templates

| ID | Rule |
|---|---|
| SC-BR-071 | Document type from authorized source registry. |
| SC-BR-072 | Stable template identity and version. |
| SC-BR-073 | At most one effective default per document type. |
| SC-BR-074 | Draft template cannot be effective default. |
| SC-BR-075 | Paper size/layout valid for document type. |
| SC-BR-076 | Preview synthetic data with sample/draft marker. |
| SC-BR-077 | Do not edit content version used by issued document. |
| SC-BR-078 | Replace default pointer on new approved default; old version content unchanged. |
| SC-BR-079 | Missing required template/signatory blocks official issuance; no fabricated data. |
| SC-BR-080 | Reprint uses original approved snapshot/artifact; corrections follow source revision policy. |

### Signature & Seal

| ID | Rule |
|---|---|
| SC-BR-081 | Signatory references verified same-school staff. |
| SC-BR-082 | Verify designation from effective staff record. |
| SC-BR-083 | Approval required before signatory authorization and signature file become active. |
| SC-BR-084 | Signature/seal private media storage. |
| SC-BR-085 | No public original URL, normal report export or website gallery access. |
| SC-BR-086 | At issuance verify current authorization, effective dates and applicable document type. |
| SC-BR-087 | No conflicting assignments at same template position. |
| SC-BR-088 | Replacement creates new approved asset reference; never overwrite used assets. |
| SC-BR-089 | Inactive, expired or revoked signatory barred from new issuance. |
| SC-BR-090 | Authorized preview, issuance, replacement and revocation recorded in appropriate audit trail. |

### Approval & Version

| ID | Rule |
|---|---|
| SC-BR-091 | Risk/category determines direct apply vs review-required. |
| SC-BR-092 | Direct apply still requires validation, permission, applicable confirmation, version and audit. |
| SC-BR-093 | Important changes first saved as draft and validated. |
| SC-BR-094 | Review-required change explicitly submitted; draft save is not submit/apply. |
| SC-BR-095 | Review shows previous/proposed values, validation and dependency impact. |
| SC-BR-096 | Separate submit/approve permissions; independent reviewer for high-risk changes when approved institutional workflow requires it. |
| SC-BR-097 | Return for revision requires remarks; effective configuration unchanged. |
| SC-BR-098 | Before approve/apply revalidate latest source state, version and dependencies. |
| SC-BR-099 | Successful apply creates new effective version/audit; failed apply no partial changes. |
| SC-BR-100 | Restore old configuration as new revision after current dependency validation; no history deletion. |

### Security & Integration

| ID | Rule |
|---|---|
| SC-BR-101 | Backend permission checks for view/edit/review/apply/export. |
| SC-BR-102 | Determine authorized school context server-side; distrust client school ID. |
| SC-BR-103 | No cross-school records, media or references. |
| SC-BR-104 | Detect concurrent edit version conflicts; stale draft cannot overwrite current effective state. |
| SC-BR-105 | Idempotent apply and event handling. |
| SC-BR-106 | Send configuration change event only after successful DB commit. |
| SC-BR-107 | Refresh affected caches/derived outputs without duplicate masters. |
| SC-BR-108 | Locale changes affect display/document defaults only; stored timestamp unchanged; timezone Asia/Dhaka. |
| SC-BR-109 | Generation/download enforce permissions, version, filters and sensitive data protection. |
| SC-BR-110 | Audit important changes with actor,time, previous/proposed references, result and effective version. |

## Approved decisions
| ID | Topic | Decision |
|---|---|---|
| SC-DEC-001 | Active Academic Year | One default active year |
| SC-DEC-002 | Year Transition | Previous non-default; no automatic archive |
| SC-DEC-003 | Year Overlap | Warning and review; multiple years may be prepared |
| SC-DEC-004 | Medium Disable | Block operational dependencies; preserve history |
| SC-DEC-005 | Holiday Calculation | Unique dates |
| SC-DEC-006 | Published Schedule | No automatic rewrite |
| SC-DEC-007 | Grade-only Scale | Support; GP/GPA NULL/N/A where inapplicable |
| SC-DEC-008 | Historical Grading | Approved version immutable |
| SC-DEC-009 | Historical Documents | Issued snapshot unchanged |
| SC-DEC-010 | Approval Model | Risk-based direct apply/review |
| SC-DEC-011 | Small School Workflow | Explicit permission-based single administrator |
| SC-DEC-012 | Event Management | After commit; duplicate/failure protection |

## Readiness and setup
Five conceptual levels, not new wizard/module: initial (profile/year/medium/locale), academic (class/subject/working days/holidays), routine (period/break/shift/teacher assignment), examination (grading/exam rules), document (templates/signature/seal). M12/M07 own classes/assignments. Block only operations that require missing configuration. No new KPI or output ID.
| Category | Configured condition |
|---|---|
| School Profile | Valid required identity/contact fields |
| Academic Year | One effective default active year |
| Academic Medium | At least one enabled and valid default |
| Weekly Working Days | Seven valid weekday states for applicable year |
| Holiday Calendar | Working day configuration exists; zero holidays valid |
| Period & Break | Valid period structure for applicable year/shift |
| Grading Scale | Approved version for required scope |
| Exam Defaults | Applicable defaults valid |
| Document Templates | Approved template for required type |
| Signature & Seal | Required authorized signatory/asset |
| Localization | Valid UI/document/date/time defaults |
Not Applicable for non-required settings, not incomplete. Review Required when applicable review/validation is necessary; missing dependency not treated as configured. Readiness demo percentages illustrative, not persistent metrics.

## Academic lifecycle and dependency protection
Draft → Active → Inactive/Non-default → Archived; unused draft may be archived with approval. Upcoming is date display label, not separate persisted status. At most one active; prior default withdrawn atomically, no automatic archive. Non-default year may continue authorized unfinished operations. Overlap warning/review. Year activation changes defaults for M03,M06,M10/11,M12,M14/15,M20,M27 but creates no enrollment/class/routine/exam/promotion. Exact non-default status mapping later. Medium disable fails closed if dependency cannot be verified; historical-only references remain. No last-medium disable.

## Calendar, period, grade and document details
- Calendar: D dates within scope, W weekly closures, H effective distinct holidays; total closure size(W union H), working size(D) minus closure, additional loss size(H minus W). Year boundary split; cancel excludes from effective calendar with history. List filters independent of totals. Published routine/exam conflicts flagged; old approved leave/exam records not rewritten. Public calendar obeys M01/M02 publication policy.
- Period: one optional intermediate break in Basic M04; count/duration/start required when configured. Same local day, end before midnight; break excluded from teaching. Only new draft/generation defaults; existing published routine not rewritten. Demo limits not policy; multiple breaks deferred to M14/M15 review.
- Grading: minimum inclusive, next higher exclusive, top includes 100. Sample 79.99 vs 80 illustrates boundary without rounding; actual raw percentage/rounding policy M20/M21. Grade-only GP/GPA NULL/N/A, not zero; maximum_gp NOT NULL gap unresolved. Approved versions immutable. School defaults not inferred from historic grading version; exam-specific approved rules take precedence; pin versions. Conflict detection for class assignment; exact scope/precedence later.
- Documents: M04 common branding/template/signatory; M16 printable ID card owns dimensions and student data; M18/M19 question paper owns content/format; M22 published result/marksheet; M23 candidate/admit card; M24 seat allocation; source modules own reports. Versioned reference/snapshot; no automatic retroactive changes. Reprint original artifact or snapshot; correction by source revision policy. No general document designer.
- Signatures: protected original files and authorized rendering only; verified staff/designation/validity/type; revocation blocks new issuance, not existing snapshots. Master authorized_signatures effective_from/effective_to exist but no separately approved input IDs; input/DB revision required if user entry needed. No added field in this checkpoint.

## Approval applicability
| Change | Direct apply | Review / approval |
|---|---|---|
| UI Language | Yes | No |
| Date & Time Format | Yes | No |
| Document Language | Yes | No |
| Official Phone / Email | Yes | Where applicable |
| School Name / EIIN / Board | No | Yes |
| School Logo Replacement | No | Yes |
| Academic Year Draft Creation | Draft save | Not effective |
| Academic Year Activation | No | Yes |
| Academic Year Archive | No | Yes |
| Medium Enable / Disable | No | Yes |
| Default Medium Change | Yes | If dependency exists |
| Initial Weekly Working Days | Yes | If published dependency exists |
| Holiday Add / Edit / Cancel | Conditional | If published conflict |
| Initial Period Configuration | Yes | If published dependency exists |
| Grading Scale Apply | No | Yes |
| Examination Defaults Change | No | Yes |
| Template Draft / Preview | Draft save | Not effective |
| New Default Template | No | Yes |
| Signature / Seal Authorization | No | Yes |
| Signature / Seal Replacement | No | Yes |
Conditional changes depend on actual verified impact; unavailable dependency cannot be assumed absent. Direct apply still validates, authorizes, confirms where applicable and records version/audit.
Single Administrator Mode: one authorized administrator may review/apply only with explicit M05 permissions and policy permitting self-approval. Independent reviewer required where institutional policy requires; no bypass of actual signature authorization or mandatory independent review. Multi-user mode uses separate approver/operator according to policy. Neither is a new package.

## Workflow state transitions
| Current | Action | Next |
|---|---|---|
| Draft | Submit for review | Pending Review |
| Draft | Authorized direct apply | Applied |
| Pending Review | Return with remarks | Returned |
| Returned | Revise | Draft |
| Pending Review | Approve | Approved |
| Approved | Apply | Applied |
| Applied | Create revision | New draft; prior version unchanged |
Approve & Apply may combine authorized steps; revalidate both. Approved but not applied is not effective. Failed apply leaves effective data unchanged; separately saved approval may remain Approved, retry requires revalidation. No partial commit. Restore by new revision, not history deletion. Exact status/storage mapping pending.

## Integration, audit and architecture
Events only after commit; rollback sends no effective-change event; consumer refresh failure retried/reconciled without reapplying source change. Scope cache/outputs, no copied masters, concurrent edit and duplicate guards. M05 final permission and independent approval codes; no implementation now. Backend apps/schools services own business rules/transactions; forms bind, validators check, permissions scope, selectors read, models constrain, tests verify; JS conditional preview only. Existing frontend/admin_dashboard and backend separation, logo and palette protected. Examples conceptual only, no runtime tests.

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-BT-001 | Incomplete profile | Affected feature limited, not whole system |
| SC-BT-002 | Draft profile | Effective unchanged |
| SC-BT-003 | Approved logo replacement | New outputs use new logo |
| SC-BT-004 | Historical reprint | Old logo snapshot |
| SC-BT-005 | Duplicate EIIN | Reject |
| SC-BT-006 | Second active year | Only one active in transaction |
| SC-BT-007 | Year overlap | Warning and review |
| SC-BT-008 | Year activate | No auto promotion |
| SC-BT-009 | Archive active year | Block |
| SC-BT-010 | Archive year with unfinished exam | Block per dependency |
| SC-BT-011 | Referenced year hard delete | Reject |
| SC-BT-012 | Disable last enabled medium | Block |
| SC-BT-013 | Disabled default medium | Reject |
| SC-BT-014 | Disable medium with active student | Block |
| SC-BT-015 | Historical-only medium reference | Authorized disable preserves history |
| SC-BT-016 | Medium change | UI language unchanged |
| SC-BT-017 | Holiday crosses year | Correct/split year records |
| SC-BT-018 | Overlapping holidays | Unique dates |
| SC-BT-019 | Holiday on weekly closure | No double count |
| SC-BT-020 | Cancel holiday | Excluded; history preserved |
| SC-BT-021 | Holiday conflicts published exam | Warning; exam unchanged |
| SC-BT-022 | No shift | Nullable context |
| SC-BT-023 | Period crosses midnight | Reject apply |
| SC-BT-024 | Disable break | Old values not effective |
| SC-BT-025 | Period change after publication | Old routine unchanged |
| SC-BT-026 | Duplicate grade threshold | Reject |
| SC-BT-027 | Missing 0% grade | Reject apply |
| SC-BT-028 | GP exceeds maximum | Reject |
| SC-BT-029 | Grade-only | GP/GPA N/A not false zero |
| SC-BT-030 | Apply new grading version | Old exam results unchanged |
| SC-BT-031 | Conflicting default grade assignment | Block |
| SC-BT-032 | Draft template default | Effective default unchanged |
| SC-BT-033 | New approved default template | One effective default |
| SC-BT-034 | Inactive signatory issuance | Block |
| SC-BT-035 | Public signature URL access | Deny |
| SC-BT-036 | Return without remarks | Reject |
| SC-BT-037 | Unauthorized self approval | Reject |
| SC-BT-038 | Concurrent edit | Conflict, no silent overwrite |
| SC-BT-039 | Duplicate apply/event | Effective once |
| SC-BT-040 | Transaction failure | Rollback, no effective event |
Cumulative test inventory 121 (12+20+25+24+40), not executed.

## Dependency findings
| ID | Finding | Resolution stage |
|---|---|---|
| SC-BF-001 | Academic year non-default status/archive protection | M04-08 |
| SC-BF-002 | Holiday cancellation storage | M04-08 |
| SC-BF-003 | Grade-only vs maximum_gp NOT NULL | M04-08, M21 |
| SC-BF-004 | School-level exam default storage | M04-08 |
| SC-BF-005 | Grading scope conflict, decimal precision, exam precedence | M04-08, M20/M21 |
| SC-BF-006 | Draft/pending/returned/approved storage | M04-08 |
| SC-BF-007 | Signatory validity/revocation/effective-date inputs | M04-08 and applicable input revision |
| SC-BF-008 | Direct apply, independent approval, event/audit contract | M04-07/08, M05 |
Prior SC-IF/OF findings retained; no new database tables/columns authorized. M04-07 proposal only, not approved.
