# M04 — School Configuration: Output Specification
- Step M04-05 / Phase 00 — STEP 00.02; Revision 01
- APPROVED by owner 2026-12-09
- Approval: “M04-এর ১৫টি Page Output, ১২টি Summary Indicator, ১০টি Data Table, ৮টি Automatic Output, ৬টি Reportসহ মোট ৫১টি Output ID, ২৪টি Output Rules, ২৪টি Output Acceptance Test, ৮টি Output Dependency Findings এবং Report Design ও Filter Specification অনুমোদন করছি। নতুন GitHub Push Policy অনুযায়ী M04-05 Documentation Push করে যাচাই করো। এরপর M04-06 Business Rules-এর কাজ শুরু করো।”
- Sources: [M04-01](01_Function_List.md), [M04-02](02_Page_Inventory.md), [M04-03](03_Page_Structure.md), [M04-04](04_Input_Specification.md), [Master Plan](../../master/School_Management_Master_Plan.md), [Architecture](../../master/ARCHITECTURE_V1.0.md), [M03](../M03_Admin_Dashboard_Final_Specification_V1.0.md).
- 51 unique logical outputs = 15 page + 12 summary + 10 table + 8 automatic + 6 reports. No new page/module/M03 KPI. No runtime implementation or reports generated.

## Page outputs
| ID | Page | Output content | Scope and behavior |
|---|---|---|---|
| SC-OUT-001 | Configuration Overview | School identity/logo; active year; enabled medium count; weekly working days; effective version; readiness; last effective update; authorized navigation | No filter; effective only; no new M03 KPI |
| SC-OUT-002 | School Profile & Branding | Effective SC-001–009 profile; shared identity; unknown fields not fabricated | No filter; M02 editorial content separate |
| SC-OUT-003 | Academic Year Management | Active year summary; list; inclusive duration; lifecycle; authorized actions | Search/status; preserve archived years |
| SC-OUT-004 | Academic Medium Settings | Enabled/disabled list; enabled count; default medium; authorized actions | No filter; historical disabled reference preserved |
| SC-OUT-005 | Weekly Working Days | Seven weekday statuses; working and closed counts | Year context; missing configuration not seven closed days |
| SC-OUT-006 | Holidays & Academic Calendar | Calendar/list; date scope; unique holiday dates, weekly closure, total closure, working days and additional loss; holiday duration | Year/month calendar; list search/status/type/date filters only; same source |
| SC-OUT-007 | Period & Break Settings | Generated ordered periods and break; teaching time; break time; total duration; ending time | Year/optional shift context; no teacher, subject or room assignment |
| SC-OUT-008 | Grading Scale Management | Scale inventory; current version; class scope; status; version history; actions | Search/status/class; immutable used versions |
| SC-OUT-009 | Grading Scale Editor | Grade rule rows; derived boundaries; sample grade and GP; validation status | No list filter; selected scale/version; no actual result/GPA |
| SC-OUT-010 | Default Examination Rules | Effective school default pass percentage, GPA precision and approved M20 profile | No filter; no inference from existing grading version; missing storage/source unresolved |
| SC-OUT-011 | Document Template Management | Template inventory/card; type, name, version, size, default and status; preview | Search/status/type/default; draft default proposal not effective |
| SC-OUT-012 | Document Template Editor | Sample preview using header/footer/logo, paper size, authorized signatory/position/seal references and default proposal | No list filter; sample/not issued; source owns special layout and content |
| SC-OUT-013 | Authorized Signatures & Seal | Staff reference, designation, signature configured indicator, authorization status, seal status; restricted preview | Search/designation/status; no raw asset in ordinary reports |
| SC-OUT-014 | Language & Regional Settings | UI language, document language, date/time display, Asia/Dhaka read-only; sample preview | No filter; academic medium independent; stored dates unchanged; Bangla numeral policy later |
| SC-OUT-015 | Configuration History & Approval | Draft/pending/history; previous/proposed diff; review decision/remarks; effective version; actor/time/status; authorized export | Category/status/date/actor/search; exact workflow states/storage pending |

## Summary indicators
| ID | Name | Pages | Source/calculation |
|---|---|---|---|
| SC-SUM-001 | Active Academic Year | P01,P03 | Effective active year |
| SC-SUM-002 | Enabled Medium Count | P01,P04 | Count enabled records |
| SC-SUM-003 | Weekly Working Days | P01,P05 | Working weekday count |
| SC-SUM-004 | Configuration Version | P01,P15 | Effective snapshot |
| SC-SUM-005 | Last Updated | P01,P15 | Latest successful apply |
| SC-SUM-006 | Default Academic Medium | P04 | Effective default reference |
| SC-SUM-007 | Weekly Closed Days | P05 | 7 minus configured working weekdays |
| SC-SUM-008 | Total Working Days | P06 | Effective calendar count within scope |
| SC-SUM-009 | Total Closed Days | P06 | Distinct closed dates within scope |
| SC-SUM-010 | Total Holiday Dates | P06 | Distinct effective holiday dates within scope |
| SC-SUM-011 | Total Teaching Time | P07 | Count times duration, excluding break |
| SC-SUM-012 | Schedule Ending Time | P07 | Start plus teaching and break time |
Reuse calculations across pages/reports; label scope. Missing weekly setup is unavailable/not configured, not zero.

## Data tables
| ID | Name | Page | Columns |
|---|---|---|---|
| SC-TBL-001 | Academic Year List | P03 | Year; Start Date; End Date; Status; Action |
| SC-TBL-002 | Academic Medium List | P04 | Medium Name; Enabled Status; Default Indicator; Action |
| SC-TBL-003 | Weekly Working Days | P05 | Weekday; Working Status |
| SC-TBL-004 | Holiday List | P06 | Holiday Name; Holiday Type; Start Date; End Date; Duration; Status; Action |
| SC-TBL-005 | Period Structure | P07 | Sequence; Period / Break; Start Time; End Time; Duration |
| SC-TBL-006 | Grading Scale Inventory | P08 | Scale Name; Current Version; Applicable Classes; Status; Action |
| SC-TBL-007 | Grade Rules | P09 | Grade Name; Minimum Percentage; Effective Range; Grade Point |
| SC-TBL-008 | Document Template List | P11 | Template Name; Document Type; Version; Paper Size; Default Indicator; Status; Action |
| SC-TBL-009 | Authorized Signatories | P13 | Staff Reference; Designation; Signature Status; Status; Action |
| SC-TBL-010 | Configuration History | P15 | Version / Reference; Configuration Category; Change Summary; Submitted / Changed By; Changed Date & Time; Status; Approved By; Applied At; Action |
Action column is UI only, never exported as buttons. Permission-scoped record actions.

## Automatic outputs
| ID | Name | Page | Input/source | Calculation |
|---|---|---|---|---|
| SC-AO-001 | Academic Year Duration | P03 | SC-011,012 | End minus start +1 calendar days |
| SC-AO-002 | Individual Holiday Duration | P06 | SC-017,018 | End minus start +1 calendar days |
| SC-AO-003 | Additional Working Day Loss | P06 | SC-015–019 | Unique effective holiday dates that would otherwise be working days |
| SC-AO-004 | Generated Period Structure | P07 | SC-021–025,SC-X-007 | Sequential periods plus one configured break if enabled |
| SC-AO-005 | Effective Grade Boundaries | P09 | SC-029 | Minimum inclusive to next higher threshold exclusive; top includes 100 |
| SC-AO-006 | Sample Grade & Grade Point | P09 | SC-028–030,SC-X-003,005 | Highest threshold <= sample percentage; no GP if not applicable |
| SC-AO-007 | Document Template Preview | P12 | Template and branding inputs | Synthetic content; SAMPLE / NOT ISSUED |
| SC-AO-008 | Configuration Change Comparison | P15 | Effective and proposed values | Authorized field-level differences |

### Calculation examples and conditions
All examples are fictional configuration, not actual institutional policy or official holiday lists.
- Academic year and holiday durations inclusive; leap year 2028 full year 366 days.
- D = distinct dates in selected scope, W = weekly closed dates, H = distinct effective holiday dates; closed = size(W union H); working = size(D) minus closed; additional working day loss = size(H minus W). Intersect W/H with D. Sample December 2026: 31 days, 8 weekly closures, 4 unique holiday dates (16,25,28,29), overlap 1 (25), closed 11, additional loss 3, working 20. Multiple holiday rows do not multiply date counts. List filters don't affect effective summary.
- Sample period defaults: 09:00 start, 7 x 45-minute periods, 30-minute break after third; P1 09:00–09:45, P2 09:45–10:30, P3 10:30–11:15, break 11:15–11:45, P4 11:45–12:30, P5 12:30–13:15, P6 13:15–14:00, P7 14:00–14:45. Teaching 315, break 30, total 345 minutes. No break counts as zero; invalid timing not effective. Not a routine.
- Sample grade min threshold/label/GP: 80 A+ 5;70 A 4;60 A- 3.5;50 B 3;40 C 2;33 D 1;0 F 0. Display ranges with two decimals are examples, not rounding policy. Actual comparison lower inclusive, upper exclusive except top includes 100. GP only applicable if GP scale; grade-only and precision decisions deferred. Invalid rules: duplicate threshold, missing 0 coverage, GP beyond max, missing applicable scope, unavailable source; distinguish validation error and unavailable.
- Draft preview not issued; sample placeholder signature/seal only. Actual issuance/layout owned by M16,M18/M19,M22–M24. Current logo is unchanged.

## Report specification
All six PDF and Excel, no separate report page. Report action in approved source page.
| ID | Title | Page | PDF orientation | Filters/context | Content |
|---|---|---|---|---|---|
| SC-RPT-001 | School Information Sheet | P02 | A4 portrait (proposed) | None | School logo, Bangla/English names, applicable EIIN, board, established year, address, phone, email, effective version/time |
| SC-RPT-002 | Academic Year Report | P03 | A4 portrait | Search, record status | SL; Academic Year; Start Date; End Date; Duration; Status. Active year summary |
| SC-RPT-003 | Academic Calendar & Holiday Report | P06 | A4 landscape (proposed) | Year required; full year or date range; type/status/search list only | Total days, weekly closed, unique holiday dates, overlap, additional working day loss, total closed, working days; Holiday Name; Type; Start; End; Duration; Days within Report Scope; Status |
| SC-RPT-004 | Period & Break Structure Report | P07 | A4 portrait | Year; applicable shift | Sequence; Period / Break; Start; End; Duration; teaching, break and total duration |
| SC-RPT-005 | Grading Scale Report | P08/P09 | A4 portrait | Selected scale/version; class/status/search apply to inventory | Scale Name; Version; Applicable Classes; Version Status; Maximum GP; applicable Pass Percentage; GPA Precision; Grade; Minimum %; Displayed Range; Grade Point. Draft permitted only with permission and DRAFT — NOT EFFECTIVE label |
| SC-RPT-006 | Configuration Summary & History Report | P01/P15 | A4 landscape (proposed) | Category/status/date/actor/search history section only | A: Category; Setting; Effective Value. B: Version/Reference; Category; Change Summary; Changed By; Changed Date & Time; Status; Approved By; Applied At; applicable Review Remarks. Redact sensitive data |
Report 003 date range affects full calculation scope; list type/status/search filters affect list only. Report 005 selected historical version must be used, not current rules; inventory filters apply to inventory, not grade rows. Report 006 history filters do not change effective summary. Export action permissions independently checked. No original signature/seal images/private URLs in normal configuration report. Historical issued snapshot not regenerated with current defaults.

### Shared report design
Reuse M03 report branding and layout: school name/logo as applicable, title, scope/filter summary, version, data-as-of, generation timestamp, authorized actor, page number for PDF and print layout, draft marker where applicable. PDF readable tables, repeated headers, proper Bangla font rendering and page breaks; Excel typed numeric/date cells and sortable/filterable data, metadata section, no action buttons; protect formula injection from user text. Exact printable layout/renderer tests later. Palette #103E80 #059669 #FFD21A #F5F7FB #FFFFFF #172B4D. No change to source files.

## Page-to-output traceability (prefixes SC-OUT/SUM/TBL/AO/RPT)
| Page | OUT | SUM | TBL | AO | RPT |
|---|---|---|---|---|---|
| SC-P01 | 001 | 001–005 | — | — | 006 |
| SC-P02 | 002 | — | — | — | 001 |
| SC-P03 | 003 | 001 | 001 | 001 | 002 |
| SC-P04 | 004 | 002,006 | 002 | — | — |
| SC-P05 | 005 | 003,007 | 003 | — | — |
| SC-P06 | 006 | 008–010 | 004 | 002,003 | 003 |
| SC-P07 | 007 | 011,012 | 005 | 004 | 004 |
| SC-P08 | 008 | — | 006 | — | 005 |
| SC-P09 | 009 | — | 007 | 005,006 | 005 |
| SC-P10 | 010 | — | — | — | — |
| SC-P11 | 011 | — | 008 | — | — |
| SC-P12 | 012 | — | — | 007 | — |
| SC-P13 | 013 | — | 009 | — | — |
| SC-P14 | 014 | — | — | — | — |
| SC-P15 | 015 | 004,005 | 010 | 008 | 006 |

## Consumer intent (detailed contracts M04-07)
- Identity/logo → M01/M02/M03 and authorized documents.
- Active year → M03,M06,M10–M12,M20,M25–M27 default context; medium → M01,M03,M06,M07,M10–M13 applicable options.
- Calendar → M01,M03,M09,M14/M15; period structure → M14/M15 new routine defaults.
- Grading → M20/M21/M22 specific version; exam defaults → M20/M21 new applicable exams.
- Common templates → M16,M18/M19,M22–M24 and reports; protected signature/seal references only authorized document services.
- Locale → applicable modules; history → permission-scoped M03/M05 activity/audit. No duplicate source data or new scope.

## Output rules
| ID | Rule |
|---|---|
| SC-OR-001 | Effective configuration is operational output source. |
| SC-OR-002 | Draft never displayed as effective. |
| SC-OR-003 | Verify institution scope for all outputs. |
| SC-OR-004 | Display correct default active year. |
| SC-OR-005 | Preserve archived year historical outputs. |
| SC-OR-006 | Only enabled mediums offered for new applicable work. |
| SC-OR-007 | Calculate working day counts automatically. |
| SC-OR-008 | Inclusive holiday duration. |
| SC-OR-009 | No double count overlapping holidays/weekly closures. |
| SC-OR-010 | Holiday list filters do not distort calendar totals. |
| SC-OR-011 | Break displayed in separate row. |
| SC-OR-012 | Break excluded from teaching time. |
| SC-OR-013 | Invalid periods not effective schedule. |
| SC-OR-014 | Grade boundaries derived from approved thresholds. |
| SC-OR-015 | Sample grade not final GPA/result. |
| SC-OR-016 | Preserve grading/document output versions. |
| SC-OR-017 | Preview not issued document. |
| SC-OR-018 | No exposure of original signature/seal files or private URLs. |
| SC-OR-019 | Separate previous and proposed values. |
| SC-OR-020 | Distinguish missing data, zero, not configured and error. |
| SC-OR-021 | Screen/report use same applicable filter/calculation service. |
| SC-OR-022 | Backend verifies report export permission. |
| SC-OR-023 | Reports include applicable version, filters and generation timestamp. |
| SC-OR-024 | New configuration does not automatically alter published results or issued snapshots. |

## States, design and ownership
Configured, Not Configured, Empty, Source Unavailable, Loading, Restricted, Error, Draft/Not Applied. Retain earlier form states including Unsaved Changes, Validation Error, Saved/Applied distinction. Unknown isn't zero. Category readiness conditions deferred.
Reuse approved frontend/admin_dashboard/pages/configuration/ 15 templates, components/configuration/{configuration_summary,template_preview,version_history}.html, configuration.css and configuration JS. Backend apps/schools selectors/services (profile, academic_year, calendar, period, grading, documents, configuration) and tests; reuse shared report/document services. Backend authoritative, JS preview only. No actual implementation or new files beyond approved documentation.

## Acceptance tests
| ID | Scenario | Expected |
|---|---|---|
| SC-OT-001 | Effective profile | Latest effective values |
| SC-OT-002 | Profile draft change | Effective profile unchanged |
| SC-OT-003 | No active year | N/A/not configured |
| SC-OT-004 | Archived year selection | Correct historical data |
| SC-OT-005 | Leap year duration | 2028 full year 366 days |
| SC-OT-006 | Enable medium | Correct enabled count |
| SC-OT-007 | Disabled historical medium | Old reference preserved |
| SC-OT-008 | Weekly working days | Correct configured count |
| SC-OT-009 | Missing weekly configuration | No false zero |
| SC-OT-010 | Single-day holiday | Duration 1 |
| SC-OT-011 | Overlapping holidays | Count unique dates once |
| SC-OT-012 | Holiday on weekly closure | Additional loss zero |
| SC-OT-013 | Holiday list type filter | Calendar totals unchanged |
| SC-OT-014 | Period without break | Correct end time |
| SC-OT-015 | Period with break | Break counted once |
| SC-OT-016 | Invalid period configuration | No effective structure |
| SC-OT-017 | Grade boundary | Correct grade |
| SC-OT-018 | Grade revision | Old version preserved |
| SC-OT-019 | Exam defaults unavailable | No fictitious default |
| SC-OT-020 | Draft template preview | Sample/draft indicator |
| SC-OT-021 | Unauthorized signature view | Access denied |
| SC-OT-022 | Change comparison | Distinct previous/proposed |
| SC-OT-023 | Report/screen same scope | Consistent calculations |
| SC-OT-024 | Unauthorized export | Reject |
These are planned tests, not executed.

## Dependency findings
| ID | Topic | Resolution required |
|---|---|---|
| SC-OF-001 | Configuration readiness status | Define configured/review-required per category |
| SC-OF-002 | Holiday cancellation | Schema/version strategy excludes canceled dates |
| SC-OF-003 | Calendar scope | Same calculation service year/month/date range |
| SC-OF-004 | Historical period configuration | Published routine snapshot unaffected by default changes |
| SC-OF-005 | Grading boundary precision | M20/M21 rounding and grade-only policy |
| SC-OF-006 | School-level exam defaults | Resolve SC-031/032 central storage |
| SC-OF-007 | Configuration approval history | Draft/pending/remarks/actor/applied persistence |
| SC-OF-008 | Document output requirements | M16,M18/M19,M22–M24 size/signatory/version contracts |
Carry forward M04-04 SC-IF findings; no duplicate tables for same gap. Exact workflow, source mappings, report layout and schema still pending. Next M04-06 proposal only.
