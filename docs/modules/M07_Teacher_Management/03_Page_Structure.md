# M07-03 — Page Structure & Filter Applicability

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Section register
| Section ID | Page | Section | Layout intent | Guard |
| --- | --- | --- | --- | --- |
| TC-P01-S01 | P01 | Header/actions | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P01-S02 | P01 | Summary metrics | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P01-S03 | P01 | Search/filters | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P01-S04 | P01 | Teacher table | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P01-S05 | P01 | Row actions | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P01-S06 | P01 | Pagination | Four distinct cards (total, active, non-active, approved leave subset); search then table; contextual assignments filter not expertise filter. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S01 | P02 | Identity header | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S02 | P02 | Personal data | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S03 | P02 | Employment and identifiers | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S04 | P02 | Initial qualifications/experience | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S05 | P02 | Expertise | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S06 | P02 | Document/photo references | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P02-S07 | P02 | Validation/actions | Shared staff create/edit card; 2–3 column personal fields; repeating qualifications/experience; conditional MPO/NTRCA; no direct HR bypass. | Current scope and valid context; exact placement in page traceability below |
| TC-P03-S01 | P03 | Identity header | Identity header, separate actual assignment/expertise chips, HR and M05 link state. | Current scope and valid context; exact placement in page traceability below |
| TC-P03-S02 | P03 | Profile navigation | Identity header, separate actual assignment/expertise chips, HR and M05 link state. | Current scope and valid context; exact placement in page traceability below |
| TC-P03-S03 | P03 | Personal overview | Identity header, separate actual assignment/expertise chips, HR and M05 link state. | Current scope and valid context; exact placement in page traceability below |
| TC-P03-S04 | P03 | Employment/academic summary | Identity header, separate actual assignment/expertise chips, HR and M05 link state. | Current scope and valid context; exact placement in page traceability below |
| TC-P03-S05 | P03 | Account and actions | Identity header, separate actual assignment/expertise chips, HR and M05 link state. | Current scope and valid context; exact placement in page traceability below |
| TC-P04-S01 | P04 | Teacher context | Teacher context; Qualification rows; Experience rows; Validation/actions | Current scope and valid context; exact placement in page traceability below |
| TC-P04-S02 | P04 | Qualification rows | Teacher context; Qualification rows; Experience rows; Validation/actions | Current scope and valid context; exact placement in page traceability below |
| TC-P04-S03 | P04 | Experience rows | Teacher context; Qualification rows; Experience rows; Validation/actions | Current scope and valid context; exact placement in page traceability below |
| TC-P04-S04 | P04 | Validation/actions | Teacher context; Qualification rows; Experience rows; Validation/actions | Current scope and valid context; exact placement in page traceability below |
| TC-P05-S01 | P05 | Teacher/year context | Teacher/year context; Expertise list; Assignment distinction; Actions | Current scope and valid context; exact placement in page traceability below |
| TC-P05-S02 | P05 | Expertise list | Teacher/year context; Expertise list; Assignment distinction; Actions | Current scope and valid context; exact placement in page traceability below |
| TC-P05-S03 | P05 | Assignment distinction | Teacher/year context; Expertise list; Assignment distinction; Actions | Current scope and valid context; exact placement in page traceability below |
| TC-P05-S04 | P05 | Actions | Teacher/year context; Expertise list; Assignment distinction; Actions | Current scope and valid context; exact placement in page traceability below |
| TC-P06-S01 | P06 | Teacher/year context | Two tables: subject assignments and class teacher; effective from/to; before/after impact. | Current scope and valid context; exact placement in page traceability below |
| TC-P06-S02 | P06 | Subject assignments | Two tables: subject assignments and class teacher; effective from/to; before/after impact. | Current scope and valid context; exact placement in page traceability below |
| TC-P06-S03 | P06 | Class teacher assignments | Two tables: subject assignments and class teacher; effective from/to; before/after impact. | Current scope and valid context; exact placement in page traceability below |
| TC-P06-S04 | P06 | Effective history | Two tables: subject assignments and class teacher; effective from/to; before/after impact. | Current scope and valid context; exact placement in page traceability below |
| TC-P06-S05 | P06 | Dependency review/actions | Two tables: subject assignments and class teacher; effective from/to; before/after impact. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S01 | P07 | Teacher/year context | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S02 | P07 | Weekly availability | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S03 | P07 | Daily/weekly limits | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S04 | P07 | Effective workload | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S05 | P07 | Substitute screening | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P07-S06 | P07 | Dependency/actions | Weekly availability grid, daily/weekly limits, actual scheduled counts, candidate panel with safe eligibility reasons. | Current scope and valid context; exact placement in page traceability below |
| TC-P08-S01 | P08 | Teacher/year context | Published routine table, exam duty table and M17 count; source unavailable independent. | Current scope and valid context; exact placement in page traceability below |
| TC-P08-S02 | P08 | Published personal routine | Published routine table, exam duty table and M17 count; source unavailable independent. | Current scope and valid context; exact placement in page traceability below |
| TC-P08-S03 | P08 | Examination duties | Published routine table, exam duty table and M17 count; source unavailable independent. | Current scope and valid context; exact placement in page traceability below |
| TC-P08-S04 | P08 | Question contribution | Published routine table, exam duty table and M17 count; source unavailable independent. | Current scope and valid context; exact placement in page traceability below |
| TC-P08-S05 | P08 | Substitute link and source state | Published routine table, exam duty table and M17 count; source unavailable independent. | Current scope and valid context; exact placement in page traceability below |
| TC-P09-S01 | P09 | Teacher context | Teacher context; Private document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| TC-P09-S02 | P09 | Private document list | Teacher context; Private document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| TC-P09-S03 | P09 | Selected metadata | Teacher context; Private document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| TC-P09-S04 | P09 | Authorized actions | Teacher context; Private document list; Selected metadata; Authorized actions | Current scope and valid context; exact placement in page traceability below |
| TC-P10-S01 | P10 | Teacher/as-of context | Separate HR timeline and academic history; no inline employment rewrite. | Current scope and valid context; exact placement in page traceability below |
| TC-P10-S02 | P10 | Effective HR information | Separate HR timeline and academic history; no inline employment rewrite. | Current scope and valid context; exact placement in page traceability below |
| TC-P10-S03 | P10 | Employment timeline | Separate HR timeline and academic history; no inline employment rewrite. | Current scope and valid context; exact placement in page traceability below |
| TC-P10-S04 | P10 | Academic history | Separate HR timeline and academic history; no inline employment rewrite. | Current scope and valid context; exact placement in page traceability below |
| TC-P10-S05 | P10 | HR workflow links/actions | Separate HR timeline and academic history; no inline employment rewrite. | Current scope and valid context; exact placement in page traceability below |
| TC-P11-S01 | P11 | Report type | Report type; Applicable filters; Authorized preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| TC-P11-S02 | P11 | Applicable filters | Report type; Applicable filters; Authorized preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| TC-P11-S03 | P11 | Authorized preview | Report type; Applicable filters; Authorized preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| TC-P11-S04 | P11 | Export/print | Report type; Applicable filters; Authorized preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |
| TC-P11-S05 | P11 | Feedback | Report type; Applicable filters; Authorized preview; Export/print; Feedback | Current scope and valid context; exact placement in page traceability below |

## Page traceability
| Page | Functions | Inputs | Filters | Automatic | Outputs | Reports | Dialogs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | TCF-001, TCF-018 | — | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-013 | TC-A-001, TC-A-009 | TC-OUT-001, TC-OUT-012, TC-OUT-013, TC-OUT-014, TC-OUT-015 | — | — |
| P02 | TCF-003, TCF-004, TCF-005, TCF-006, TCF-007, TCF-015 | TC-IN-001, TC-IN-002, TC-IN-003, TC-IN-004, TC-IN-005, TC-IN-006, TC-IN-007, TC-IN-008, TC-IN-009, TC-IN-010, TC-IN-011, TC-IN-012, TC-IN-013, TC-IN-014, TC-IN-015, TC-IN-016, TC-IN-024, TC-IN-035, TC-IN-036, TC-X-001, TC-X-002, TC-X-003, TC-X-013 | — | TC-A-001, TC-A-002, TC-A-008, TC-A-009 | TC-OUT-002 | — | TC-MD-001, TC-MD-002, TC-MD-003, TC-MD-004, TC-MD-011 |
| P03 | TCF-002, TCF-007, TCF-008, TCF-013, TCF-015, TCF-021, TCF-038, TCF-039, TCF-040 | TC-IN-005 | TC-FLT-010, TC-FLT-011 | TC-A-001, TC-A-002, TC-A-003, TC-A-005, TC-A-009 | TC-OUT-003, TC-OUT-016, TC-OUT-017, TC-OUT-021 | — | TC-MD-002, TC-MD-012 |
| P04 | TCF-009, TCF-010, TCF-011, TCF-012 | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-006, TC-X-007 | TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-004 | — | TC-MD-003, TC-MD-004 |
| P05 | TCF-016, TCF-017, TCF-018 | TC-IN-024 | TC-FLT-008, TC-FLT-011 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-005 | — | TC-MD-005 |
| P06 | TCF-019, TCF-020, TCF-021, TCF-022, TCF-023, TCF-024 | TC-IN-025, TC-IN-026, TC-IN-027, TC-IN-028, TC-X-003, TC-X-004, TC-X-005, TC-X-013 | TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-004, TC-A-008, TC-A-009 | TC-OUT-006, TC-OUT-016 | — | TC-MD-006, TC-MD-007 |
| P07 | TCF-025, TCF-026, TCF-027, TCF-028, TCF-029, TCF-030 | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-IN-033, TC-IN-034, TC-X-003, TC-X-008, TC-X-011, TC-X-013 | TC-FLT-005, TC-FLT-010, TC-FLT-011 | TC-A-001, TC-A-006, TC-A-007, TC-A-008, TC-A-009 | TC-OUT-007, TC-OUT-018, TC-OUT-019 | — | TC-MD-008, TC-MD-009, TC-MD-010 |
| P08 | TCF-029, TCF-030, TCF-031, TCF-032, TCF-033 | TC-X-011 | TC-FLT-005, TC-FLT-011 | TC-A-001, TC-A-004, TC-A-006, TC-A-007, TC-A-009 | TC-OUT-008, TC-OUT-018, TC-OUT-019, TC-OUT-020 | — | TC-MD-010 |
| P09 | TCF-034, TCF-035 | TC-IN-035, TC-X-003, TC-X-009, TC-X-010, TC-X-013 | TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-008, TC-A-009 | TC-OUT-009 | — | TC-MD-011 |
| P10 | TCF-008, TCF-013, TCF-014, TCF-036, TCF-037 | TC-IN-009, TC-IN-010, TC-IN-036, TC-X-003 | TC-FLT-010, TC-FLT-011, TC-FLT-013 | TC-A-001, TC-A-003, TC-A-008, TC-A-009 | TC-OUT-010, TC-OUT-017 | TC-RPT-003 | — |
| P11 | TCF-038 | TC-X-012, TC-X-013 | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-FLT-012, TC-FLT-013 | TC-A-001, TC-A-009 | TC-OUT-011 | TC-RPT-001, TC-RPT-002, TC-RPT-003, TC-RPT-004 | TC-MD-012 |

## Filter applicability
| ID | Control | Applicable page(s) | Source / behavior |
| --- | --- | --- | --- |
| TC-FLT-001 | Search | P01,P11 | Code/name authorized; max200 |
| TC-FLT-002 | Designation | P01,P11 | M09 designation |
| TC-FLT-003 | Employment type | P01,P11 | M09 type |
| TC-FLT-004 | Staff status | P01,P11 | Effective M09 state |
| TC-FLT-005 | Academic year | P01,P06,P07,P08,P11 | M04 explicit year, default active only if none |
| TC-FLT-006 | Medium | P01,P06,P11 | M04/M12 applicable context |
| TC-FLT-007 | Class-section | P01,P06,P11 | M12 year-specific |
| TC-FLT-008 | Expertise subject | P01,P05,P11 | M12 subjects, independent from actual assignment |
| TC-FLT-009 | Assigned subject | P01,P06,P11 | M12 class-subject, paired grant |
| TC-FLT-010 | Reference date | P03,P06,P07,P10,P11 | Institution-local date, explicit historical date |
| TC-FLT-011 | Teacher reference | P03,P04,P05,P06,P07,P08,P09,P10,P11 | Authorized teacher ID |
| TC-FLT-012 | Report type | P11 | Approved report registry |
| TC-FLT-013 | Pagination/sort | P01,P04,P06,P09,P10,P11 | Default25; allowlisted sort plus stable ID |

## Context rules
Parent change resets invalid child, not unrelated data. Historical explicit year/as-of remains selected; default active year only when absent. Optional section/shift/group only if configured. Effective status labels separate; no hidden unauthorized count. List counts and pagination use same authorized filters. Search/sort allowlisted. Common states:
- Loading / duplicate submission blocked
- Authorized empty
- No search match
- Validation error with field text
- Restricted without existence disclosure
- Required source unavailable
- Invalid or expired context
- Stale revision conflict
- Unsaved change warning
- Actual committed success
- Processing error / safe retry

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 exact section placement register
| Section ID | Title | Specific content / action | Input/control IDs |
| --- | --- | --- | --- |
| TC-P01-S01 | Header/actions | Breadcrumb/title and authorized Add/Reports | — (display/actions only) |
| TC-P01-S02 | Summary metrics | Total/active/non-active/on approved leave distinct metrics | — (display/actions only) |
| TC-P01-S03 | Search/filters | Code/name + designation/type/status, year/medium/class-section and distinct expertise/assigned subject | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009 |
| TC-P01-S04 | Teacher table | Code/name/designation/employment/effective status, permitted expertise summary; no NID | — (display/actions only) |
| TC-P01-S05 | Row actions | View/edit/HR link only if current authority | — (display/actions only) |
| TC-P01-S06 | Pagination | Filtered total, stable sort, page size 10/25/50 | TC-FLT-013 |
| TC-P02-S01 | Identity header | Create/edit mode, code assigned after commit; duplicate review | TC-X-001, TC-A-002, TC-A-008 |
| TC-P02-S02 | Personal data | BN/EN names, DOB/gender, phone/email/address | TC-IN-001, TC-IN-002, TC-IN-003, TC-IN-004, TC-IN-006, TC-IN-007, TC-IN-008 |
| TC-P02-S03 | Employment and identifiers | Designation/type/joining/NID/MPO/NTRCA/status; HR context read-only edit mode | TC-IN-009, TC-IN-010, TC-IN-011, TC-IN-012, TC-IN-013, TC-IN-014, TC-IN-036 |
| TC-P02-S04 | Initial qualifications/experience | Repeating degree/institution/subject/year/result and previous employer/designation/dates | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023 |
| TC-P02-S05 | Expertise | Required configured expertise subjects; distinct from assignments | TC-IN-024 |
| TC-P02-S06 | Document/photo references | Private photo/document type/upload and staged metadata | TC-IN-005, TC-IN-035, TC-NX-004 |
| TC-P02-S07 | Validation/actions | Validate, error summary, cancel, save; registration+appointment atomic | TC-X-002, TC-X-003, TC-X-013, TC-NX-003 |
| TC-P03-S01 | Identity header | Teacher code, photo, name and effective status | TC-IN-005, TC-FLT-010, TC-FLT-011, TC-A-002 |
| TC-P03-S02 | Profile navigation | Overview/qualification/expertise/assignment/availability/activity/documents/history/account | — (display/actions only) |
| TC-P03-S03 | Personal overview | Authorized identity fields; restricted NID/contact separately | — (display/actions only) |
| TC-P03-S04 | Employment/academic summary | Effective appointment, service duration, actual classes/subjects, expertise | TC-A-003 |
| TC-P03-S05 | Account and actions | M05 actual account link and authorized edit/report/HR actions | TC-A-005 |
| TC-P04-S01 | Teacher context | Teacher code and selected staff reference | TC-FLT-011, TC-A-008 |
| TC-P04-S02 | Qualification rows | Degree, institution, subject, passing year, result, row actions | TC-IN-015, TC-IN-016, TC-IN-017, TC-IN-018, TC-IN-019, TC-X-006 |
| TC-P04-S03 | Experience rows | Employer, designation, start/end, row actions | TC-IN-020, TC-IN-021, TC-IN-022, TC-IN-023, TC-X-007 |
| TC-P04-S04 | Validation/actions | Inline row validation, add/edit/archive via scoped dialogs | TC-FLT-013 |
| TC-P05-S01 | Teacher/year context | Teacher code, selected academic context if relevant | TC-FLT-008, TC-FLT-011, TC-A-008 |
| TC-P05-S02 | Expertise list | Configured subject names/codes, current expertise | TC-IN-024 |
| TC-P05-S03 | Assignment distinction | Actual assignments separate list/read-only; no grant by expertise | — (display/actions only) |
| TC-P05-S04 | Actions | Add/remove expertise with dependency check | — (display/actions only) |
| TC-P06-S01 | Teacher/year context | Teacher code, year and valid reference date | TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-009, TC-FLT-010, TC-FLT-011, TC-A-004, TC-A-008 |
| TC-P06-S02 | Subject assignments | Class-section + class-subject + effective from/to + status | TC-IN-025, TC-IN-026, TC-IN-027, TC-X-004, TC-X-005 |
| TC-P06-S03 | Class teacher assignments | Class teacher section and effective interval, distinct from subject assignment | TC-IN-028 |
| TC-P06-S04 | Effective history | Ended and replaced assignment rows, historical scope | — (display/actions only) |
| TC-P06-S05 | Dependency review/actions | Validate M12 pair, impact on routine/authorization; confirm authorized change | TC-X-003, TC-X-013, TC-FLT-013 |
| TC-P07-S01 | Teacher/year context | Teacher/year and as-of context | TC-FLT-005, TC-FLT-010, TC-FLT-011, TC-A-008 |
| TC-P07-S02 | Weekly availability | Weekday, start/end, type, effective interval; unknown if missing | TC-IN-029, TC-IN-030, TC-IN-031, TC-IN-032, TC-X-008, TC-NX-001 |
| TC-P07-S03 | Daily/weekly limits | Daily/weekly positive limits or unknown; effective version | TC-IN-033, TC-IN-034, TC-NX-002 |
| TC-P07-S04 | Effective workload | Published distinct daily/weekly periods and remaining | TC-X-011, TC-A-006, TC-A-007 |
| TC-P07-S05 | Substitute screening | Target slot, subject, conflict/leave/workload criteria and candidate reasons | — (display/actions only) |
| TC-P07-S06 | Dependency/actions | Review future routine impact; M14 handoff only | TC-X-003, TC-X-013 |
| TC-P08-S01 | Teacher/year context | Teacher/year/version and reference date | TC-X-011, TC-FLT-005, TC-FLT-011, TC-A-004 |
| TC-P08-S02 | Published personal routine | Day/time/period/class-section/subject/room, published source | TC-A-006, TC-A-007 |
| TC-P08-S03 | Examination duties | Exam/duty/date/context from M20 | — (display/actions only) |
| TC-P08-S04 | Question contribution | Question count/status from M17; no question content by default | — (display/actions only) |
| TC-P08-S05 | Substitute link and source state | Candidate link, source status and safe retry | — (display/actions only) |
| TC-P09-S01 | Teacher context | Teacher code and authorized upload | TC-FLT-011, TC-A-008 |
| TC-P09-S02 | Private document list | Type/file name/version/upload date/current/archive | TC-IN-035, TC-X-009, TC-X-010 |
| TC-P09-S03 | Selected metadata | Selected metadata and protected source state | — (display/actions only) |
| TC-P09-S04 | Authorized actions | View/download/replace/archive and dependency feedback | TC-X-003, TC-X-013, TC-FLT-013 |
| TC-P10-S01 | Teacher/as-of context | Teacher code and as-of date | TC-FLT-010, TC-FLT-011, TC-A-008 |
| TC-P10-S02 | Effective HR information | Designation/type/joining/current status, elapsed service label | TC-IN-009, TC-IN-010, TC-IN-036 |
| TC-P10-S03 | Employment timeline | Appointments/events/effective dates | TC-A-003 |
| TC-P10-S04 | Academic history | Historical assignments separate | — (display/actions only) |
| TC-P10-S05 | HR workflow links/actions | Authorized M09 workflow handoff, report access | TC-X-003, TC-FLT-013 |
| TC-P11-S01 | Report type | Select directory/qualification/history/subject-wise report | TC-FLT-012 |
| TC-P11-S02 | Applicable filters | Applicable filters incl expertise vs assigned mode | TC-FLT-001, TC-FLT-002, TC-FLT-003, TC-FLT-004, TC-FLT-005, TC-FLT-006, TC-FLT-007, TC-FLT-008, TC-FLT-009, TC-FLT-010, TC-FLT-011 |
| TC-P11-S03 | Authorized preview | Authorized columns, filter snapshot, template version | TC-X-013 |
| TC-P11-S04 | Export/print | Separate PDF/XLSX/print permissions | TC-X-012 |
| TC-P11-S05 | Feedback | Processing/empty/conflict/unavailable/actual result | TC-FLT-013 |

## R2 context behavior
| ID | Control | Pages | Source/default | Server and UI behavior |
| --- | --- | --- | --- | --- |
| TC-FLT-001 | Search | P01,P11 | Code/name authorized; max200 | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-002 | Designation | P01,P11 | M09 designation | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-003 | Employment type | P01,P11 | M09 type | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-004 | Staff status | P01,P11 | Effective M09 state | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-005 | Academic year | P01,P06,P07,P08,P11 | M04 explicit year, default active only if none | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-006 | Medium | P01,P06,P11 | M04/M12 applicable context | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-007 | Class-section | P01,P06,P11 | M12 year-specific | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-008 | Expertise subject | P01,P05,P11 | M12 subjects, independent from actual assignment | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-009 | Assigned subject | P01,P06,P11 | M12 class-subject, paired grant | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-010 | Reference date | P03,P06,P07,P10,P11 | Institution-local date, explicit historical date | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-011 | Teacher reference | P03,P04,P05,P06,P07,P08,P09,P10,P11 | Authorized teacher ID | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-012 | Report type | P11 | Approved report registry | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
| TC-FLT-013 | Pagination/sort | P01,P04,P06,P09,P10,P11 | Default25; allowlisted sort plus stable ID | Reject forged context; reset invalid dependent child only; preserve valid explicit history; refetch authorized result; invalidate preview on material change |
