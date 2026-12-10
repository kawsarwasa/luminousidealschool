**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified.

> Historical review evidence follows; candidate status statements refer to the pre-acceptance package.

# R3 — Focused independent semantic review and acceptance fixtures

**Status: FINAL REVIEW CANDIDATE. Owner acceptance pending. Documentation only.**

## Review scope and sources
R2 archive and addendum used as baseline. M04 database specification at pinned commit `fbf884d5d14a4999e25255683519db03495a0a1b`, blob `b4d404da27976de1cd957a12d50e38656fbd8cad`, explicitly says weekday 0..6 (Mon=0). M04 final blob `d83edecad95a64c7c09e94052b72e8f556badbb7`; M05 final blob `b7675453c754ca3c456ad3fc96baf3b3b534208c`; M06 integration blob `0a23c868827812a390fe1a9c12218ee938278a3f`. M05 states coordinated lock order/deadlock/concurrency tests remain Phase 01/02. No exact contrary order established from retrieved approved references.

## Findings and disposition
| ID | Finding | R3 disposition |
|---|---|---|
| C01 | ISO mislabel | Corrected to approved M04 zero-based convention; no calendar migration. |
| C02 | Contradictory lock wording | Replaced B-11 in active decision copies with global B-16 order and expiry/reversal consistency. |
| C03 | Stale unresolved descriptions | Reconciled selected field validators, duplicate review, department, entitlement, session state, reservation and reversal references with B-decisions; genuine future decisions remain. |
| C04 | Misleading capacity label | Distinguish reservation-aware physical availability from approved M03 KPI018. |
| C05 | Quality parity | R2 structural and targeted semantic coverage strengthened; exact M06 parity not established. |

## Concrete planned decision acceptance fixtures (not executed against a system)
| Decision | Given / action | Expected |
|---|---|---|
| B-01 | Two concurrent new same-school staff registrations; then opposite-type reuse | Distinct STF codes; opposite type blocked; no duplicate staff. |
| B-02 | NID ১২৩ and 123 submitted for same school; blank NID | Digit variants collide; review required; blank NULL; no auto merge. |
| B-03 | Initial appointment write fails; future appointment starts Jan 1 | No partial staff; before Jan 1 old appointment; historical record retained. |
| B-04 | Teacher assigned VI-A maths and IX-B physics; request VI-A physics | Denied without actual pair and current grant; co-teacher different ID allowed. |
| B-05 | ISO 1 and 7; overlaps 09–11 and 10–12; missing limit | Stored 0 and 6; overlap blocked; unknown limit not automatically eligible. |
| B-06 | Designation department A; selected B; same-day duty | Mismatch rejected; start=end permitted; previous appointment preserved. |
| B-07 | Three calendar days, only one working day; later calendar edit | Working policy debits 1, calendar 3; original approved count remains frozen. |
| B-08 | Pre-start approved leave 3 days cancelled twice | First valid reversal restores 3; repeat restores 0; after start correction path only. |
| B-09 | Future separation effective Jan 1; stale token after local boundary | Eligible before effective date; affected grant denied after, even if event delayed. |
| B-10 | Closed session with approved outstanding app; finalize with live hold | New submissions denied; eligible conversion allowed; finalize blocked until resolved. |
| B-11 | One seat, two concurrent approved applicants; retry and expiry race | At most one conversion; no duplicate; expired hold has no entitlement. |
| B-12 | Replace verified document after review at revision 3 | Revision 4 invalidates affected review; stale conversion blocked. |
| B-13 | Confirmed enrollment with published result; retry reversal | Unsafe reversal denied; permitted reversal elsewhere retains link and roll; no reconvert. |
| B-14 | C50 O35 R8 S10 A4 R_s2 | Physical 15; reservation-aware 7; quota 4; effective 4. |
| B-15 | New teacher with photo and NID; publish only approved public derivative | Private until authorized publication; NID never in public response. |
| B-16 | Permission revoked before commit; retry same event after rollback | Unauthorized operation denied; rollback no event; committed retry idempotent. |

## Executed static/logic checks
These are local document checks and pure arithmetic examples, not runtime acceptance tests.
| Check | Result | Evidence |
|---|---|---|
| M07 ten steps | PASS | 10 |
| M07 prior IDs retained | PASS | — |
| M07 Section register | PASS | 56/56 |
| M07 R2 full field-to-section-to-storage register | PASS | 75/75 |
| M07 R2 output projection and delivery register | PASS | 25/25 |
| M07 input section references | PASS | — |
| M07 output IDs referenced in integration and DB | PASS | 25 |
| M07 no erroneous ISO weekday wording | PASS | — |
| M07 no conflicting B11 lock phrase | PASS | — |
| M08 ten steps | PASS | 10 |
| M08 prior IDs retained | PASS | — |
| M08 Section register | PASS | 38/38 |
| M08 R2 full field-to-section-to-storage register | PASS | 59/59 |
| M08 R2 output projection and delivery register | PASS | 20/20 |
| M08 input section references | PASS | — |
| M08 output IDs referenced in integration and DB | PASS | 20 |
| M08 no erroneous ISO weekday wording | PASS | — |
| M08 no conflicting B11 lock phrase | PASS | — |
| M09 ten steps | PASS | 10 |
| M09 prior IDs retained | PASS | — |
| M09 Section register | PASS | 63/63 |
| M09 R2 full field-to-section-to-storage register | PASS | 79/79 |
| M09 R2 output projection and delivery register | PASS | 27/27 |
| M09 input section references | PASS | — |
| M09 output IDs referenced in integration and DB | PASS | 27 |
| M09 no erroneous ISO weekday wording | PASS | — |
| M09 no conflicting B11 lock phrase | PASS | — |
| M10 ten steps | PASS | 10 |
| M10 prior IDs retained | PASS | — |
| M10 Section register | PASS | 54/54 |
| M10 R2 full field-to-section-to-storage register | PASS | 83/83 |
| M10 R2 output projection and delivery register | PASS | 24/24 |
| M10 input section references | PASS | — |
| M10 output IDs referenced in integration and DB | PASS | 24 |
| M10 no erroneous ISO weekday wording | PASS | — |
| M10 no conflicting B11 lock phrase | PASS | — |
| B-01 exists in decision register | PASS | — |
| B-02 exists in decision register | PASS | — |
| B-03 exists in decision register | PASS | — |
| B-04 exists in decision register | PASS | — |
| B-05 exists in decision register | PASS | — |
| B-06 exists in decision register | PASS | — |
| B-07 exists in decision register | PASS | — |
| B-08 exists in decision register | PASS | — |
| B-09 exists in decision register | PASS | — |
| B-10 exists in decision register | PASS | — |
| B-11 exists in decision register | PASS | — |
| B-12 exists in decision register | PASS | — |
| B-13 exists in decision register | PASS | — |
| B-14 exists in decision register | PASS | — |
| B-15 exists in decision register | PASS | — |
| B-16 exists in decision register | PASS | — |
| C01 Monday/Sunday conversion | PASS | — |
| C01 all weekdays round-trip | PASS | — |
| B14 metric fixture | PASS | — |
| B11 own-hold conversion arithmetic | PASS | — |
| B13 quota restoration arithmetic | PASS | — |

**57/57 checks passed.** Any REVIEW item is a gate, not a silently accepted result.

## Change log (direct text substitutions)
- `03_Cross_Module_Audit_and_Decisions.md`: Weekday ISO Monday=0…Sunday=6 candidate (1), Lock physical class_section + session quota + application/hold, same order acros (1)
- `M10_Manual_Admission/07_Module_Integration.md`: Lock physical class_section + session quota + application/hold, same order acros (1), Physical available = max(0,C−O−R_all) (1), (reversal policy pending) (1)
- `M10_Manual_Admission/05_Output_Specification.md`: Physical available = max(0,C−O−R_all) (1), (reversal policy pending) (1)
- `M10_Manual_Admission/02_Page_Inventory.md`: Quota, physical availability, reservation expiry/ownership policy pending (2)
- `M10_Manual_Admission/01_Function_List.md`: Lock physical class_section + session quota + application/hold, same order acros (1)
- `M10_Manual_Admission/06_Business_Rules.md`: Lock physical class_section + session quota + application/hold, same order acros (1), Physical available = max(0,C−O−R_all) (1), (reversal policy pending) (1)
- `M10_Manual_Admission/10_Final_Specification_V1.0_DRAFT.md`: Lock physical class_section + session quota + application/hold, same order acros (1), Physical available = max(0,C−O−R_all) (1), (reversal policy pending) (1)
- `M10_Manual_Admission/08_Database_Mapping.md`: Physical available = max(0,C−O−R_all) (1), (reversal policy pending) (1)
- `M10_Manual_Admission/04_Input_Specification.md`: exact reversal policy pending (2), Draft/open/closed proposal; transitions pending (3), Valid owned unconsumed unexpired reservation; exact policy pending (3), Quota, physical availability, reservation expiry/ownership policy pending (1)
- `M10_Manual_Admission/09_UI_UX_Wireframe.md`: Quota, physical availability, reservation expiry/ownership policy pending (2)
- `M07_Teacher_Management/07_Module_Integration.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M07_Teacher_Management/05_Output_Specification.md`: Provisional calendar elapsed; breaks unresolved (3)
- `M07_Teacher_Management/01_Function_List.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M07_Teacher_Management/06_Business_Rules.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M07_Teacher_Management/10_Final_Specification_V1.0_DRAFT.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M07_Teacher_Management/08_Database_Mapping.md`: Weekday 0..6; (2), Shared protected review/audit design pending (2)
- `M07_Teacher_Management/04_Input_Specification.md`: 0..6 mapping registry pending (3), exact normalization pending (3), Explicit allowed types pending (3), Positive SMALLINT; null policy pending (3), Shared protected review/audit design pending (2)
- `M08_Employee_Management/08_Database_Mapping.md`: Shared protected review record pending (2)
- `M08_Employee_Management/04_Input_Specification.md`: Protected text max32; normalization pending (3), Shared protected review record pending (2), designation consistency policy pending (3), Verified same-school identity; type transition unresolved (3)
- `M09_HR_Management/07_Module_Integration.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M09_HR_Management/02_Page_Inventory.md`: exact reversal policy pending (1)
- `M09_HR_Management/01_Function_List.md`: Weekday ISO Monday=0…Sunday=6 candidate (1), exact reversal policy pending (2)
- `M09_HR_Management/06_Business_Rules.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M09_HR_Management/10_Final_Specification_V1.0_DRAFT.md`: Weekday ISO Monday=0…Sunday=6 candidate (1)
- `M09_HR_Management/04_Input_Specification.md`: Same staff/year/type; missing unresolved (3)

## Remaining acceptance boundary
This is a focused semantic review, not a complete independent line-by-line review of every original rule or a proof of M06 parity. The existing 616 planned module scenarios and 48 cross-module scenarios remain unexecuted. The 16 decision fixtures above supplement and may overlap existing scenarios; do not count them as executed runtime tests. Exact integration request/response schemas, final permission registry, database migration/constraints/index DDL, query plans, actual concurrency, visual regression, institutional retention/defaults and M14/M15 solver decisions remain named gates. No GitHub write, source code change, migration or implementation. All 16 B-decisions are proposals pending explicit owner acceptance.
