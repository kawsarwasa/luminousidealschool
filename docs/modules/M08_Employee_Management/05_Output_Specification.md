# M08-05 — Output Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Output register
| ID | Output | Pages | Authoritative source | Projection / calculation |
| --- | --- | --- | --- | --- |
| EM-OUT-001 | Employee list | P01 | staff,employees,M09 | Distinct ID/name/department/designation/effective status |
| EM-OUT-002 | Editor outcome | P02 | staff,employees | Actual committed or safe validation result |
| EM-OUT-003 | Employee profile | P03 | staff,employees,M09,M05 | Authorized personal/employment/duty summary/account link |
| EM-OUT-004 | Qualification/experience list | P04 | staff_qualifications,staff_experiences | Authorized rows and metadata |
| EM-OUT-005 | Duty list | P05 | employee_duties | Title, date interval, as-of state, authorized description |
| EM-OUT-006 | Documents | P06 | staff_documents,media_files | Safe metadata and authorized actions |
| EM-OUT-007 | Service history | P07 | staff_appointments,staff_service_events | Effective designation/employment timeline |
| EM-OUT-008 | Report preview | P08 | Applicable dataset,M04 | Bound filters/version and authorization |
| EM-OUT-009 | Total employees | P01 | employees,staff | Distinct eligible employee IDs |
| EM-OUT-010 | Active employees | P01 | staff,M09 | Effective active subset |
| EM-OUT-011 | Non-active employees | P01 | staff,M09 | Effective non-active subset |
| EM-OUT-012 | Employees on leave | P01 | M09 approved leave | Distinct approved leave; overlaps active as applicable |
| EM-OUT-013 | Service duration | P03,P07 | M09 | Reference-date duration, breaks policy pending |
| EM-OUT-014 | Account result | P03 | M05 | Actual link and eligibility; not blanket disabled |
| EM-OUT-015 | Current duty count | P03,P05 | employee_duties | Distinct effective duty records, not time attendance |

## Report register
| ID | Report | Pages | Columns / purpose | A4 PDF layout candidate |
| --- | --- | --- | --- | --- |
| EM-RPT-001 | Employee Directory | P08 | Employee code/name/designation/department/status | Landscape |
| EM-RPT-002 | Department/Designation List | P08 | Distinct scoped employee rows by selected department/designation | Landscape |
| EM-RPT-003 | Duty List | P05,P08 | Employee code, duty title, effective dates, authorized description | Landscape |
| EM-RPT-004 | Individual Employee Profile | P03,P08 | Authorized profile, qualification/experience/duties | Portrait |
| EM-RPT-005 | Employment History | P07,P08 | Employee, effective appointment/service events | Landscape |

Report preview, PDF/XLSX/print are separate actions under UP-INT-011; use M04 branding, selected filters and safe dataset. XLSX text fields remain text; no formula injection, raw private media URLs or credentials. Temporary artifact 24h proposed by reuse of M06 convention. Filename safe, no sensitive identifier by default.

## Output acceptance tests
| Test ID | Output | Expected |
| --- | --- | --- |
| EM-OT-001 | EM-OUT-001 | Distinct ID/name/department/designation/effective status; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-002 | EM-OUT-002 | Actual committed or safe validation result; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-003 | EM-OUT-003 | Authorized personal/employment/duty summary/account link; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-004 | EM-OUT-004 | Authorized rows and metadata; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-005 | EM-OUT-005 | Title, date interval, as-of state, authorized description; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-006 | EM-OUT-006 | Safe metadata and authorized actions; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-007 | EM-OUT-007 | Effective designation/employment timeline; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-008 | EM-OUT-008 | Bound filters/version and authorization; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-009 | EM-OUT-009 | Distinct eligible employee IDs; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-010 | EM-OUT-010 | Effective active subset; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-011 | EM-OUT-011 | Effective non-active subset; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-012 | EM-OUT-012 | Distinct approved leave; overlaps active as applicable; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-013 | EM-OUT-013 | Reference-date duration, breaks policy pending; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-014 | EM-OUT-014 | Actual link and eligibility; not blanket disabled; unauthorized fields omitted, unavailable distinct from zero |
| EM-OT-015 | EM-OUT-015 | Distinct effective duty records, not time attendance; unauthorized fields omitted, unavailable distinct from zero |


### Registration and duty
1. Resolve compatible department/designation/type from M09, authorized school/actor, identity and expected revision. Reuse same shared sequence and identity review as M07.
2. Commit staff, employee extension, applicable initial appointment, repeating rows, private file references, audit/outbox together; failed appointment rolls back new staff.
3. Duty: verify target employee, authorized operation and start/end; lock target and current duty revision; record effective change, preserve history, commit audit/outbox. HR screen calls this same duty service.
4. Account provisioning and eligibility handled by M05; M09 effective employment state, not duty presence, drives employment eligibility.

### Calculation examples
A duty from 10 Jan to 10 Jan is valid under master end>=start. A duty with no end is open; historical view on an earlier date must not use a later duty as current. A list joined to three qualifications and two duties still has one distinct employee, not six. Approved leave is an overlapping subset of active employment, not an additional exclusive employee status.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 output projection and delivery register
| Output/report ID | Name | Page | Source | Exact projection / column intent | Delivery/context |
| --- | --- | --- | --- | --- | --- |
| EM-OUT-001 | Employee list | P01 | staff,employees,M09 | Distinct ID/name/department/designation/effective status | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-002 | Editor outcome | P02 | staff,employees | Actual committed or safe validation result | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-003 | Employee profile | P03 | staff,employees,M09,M05 | Authorized personal/employment/duty summary/account link | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-004 | Qualification/experience list | P04 | staff_qualifications,staff_experiences | Authorized rows and metadata | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-005 | Duty list | P05 | employee_duties | Title, date interval, as-of state, authorized description | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-006 | Documents | P06 | staff_documents,media_files | Safe metadata and authorized actions | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-007 | Service history | P07 | staff_appointments,staff_service_events | Effective designation/employment timeline | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-008 | Report preview | P08 | Applicable dataset,M04 | Bound filters/version and authorization | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-009 | Total employees | P01 | employees,staff | Distinct eligible employee IDs | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-010 | Active employees | P01 | staff,M09 | Effective active subset | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-011 | Non-active employees | P01 | staff,M09 | Effective non-active subset | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-012 | Employees on leave | P01 | M09 approved leave | Distinct approved leave; overlaps active as applicable | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-013 | Service duration | P03,P07 | M09 | Reference-date duration, breaks policy pending | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-014 | Account result | P03 | M05 | Actual link and eligibility; not blanket disabled | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-OUT-015 | Current duty count | P03,P05 | employee_duties | Distinct effective duty records, not time attendance | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| EM-RPT-001 | Employee Directory | P08 | Applicable source and M04/M05 | Employee code/name/designation/department/status | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| EM-RPT-002 | Department/Designation List | P08 | Applicable source and M04/M05 | Distinct scoped employee rows by selected department/designation | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| EM-RPT-003 | Duty List | P05,P08 | Applicable source and M04/M05 | Employee code, duty title, effective dates, authorized description | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| EM-RPT-004 | Individual Employee Profile | P03,P08 | Applicable source and M04/M05 | Authorized profile, qualification/experience/duties | A4 Portrait; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| EM-RPT-005 | Employment History | P07,P08 | Applicable source and M04/M05 | Employee, effective appointment/service events | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |

## R2 calculation and historical semantics
| Output/metric | Definition |
| --- | --- |
| Employee metrics | distinct employee UUID; active by HR as-of; non-active distinct; approved leave separate subset; no default NID/phone |
| Duty/history | effective inclusive duty date [start,end], separate ended/voided history; no attendance measure |
| Service duration | elapsed calendar duration labelled, not credited days |
| Department report | explicit unassigned department distinct from unavailable; current appointment department as-of |

Report preview bound to filter/actor/authority/data version and approved M04 branding. Export/print current authorization rechecked. No raw private URL, NID, salary or leave reason unless purpose-specific authorized. Preview is not a committed operation.


## R3 controlling semantic clarification — B-01/B-02/B-03/B-06

One M09-owned staff identity and effective appointment; same-type reviewed reuse only. An employee designation with department fixes the department; if none is attached, choose an enabled compatible department or explicitly NULL. Department change goes through HR; old appointment remains. Duty start/end are inclusive; duplicate active duty blocked, different overlapping duties allowed. No salary payment or payroll.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
