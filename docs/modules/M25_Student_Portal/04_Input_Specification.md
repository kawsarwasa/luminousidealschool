> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M25-04 — Student Portal: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STP-IN-001 | STP-P-01 | username/student ID | text | R | M05 authentication service | no credential log or portal-specific user record | STP-F-001, STP-F-002, STP-F-003, STP-F-004 |
| STP-IN-002 | STP-P-01 | password | secret | R | M05 authentication service | transient only; policy and rate limit | STP-F-001, STP-F-002, STP-F-003, STP-F-004 |
| STP-IN-003 | STP-P-01 | academic year | UUID FK | O | M06 own enrollment query | own historical scope, server identity | STP-F-001, STP-F-002, STP-F-003, STP-F-004 |
| STP-IN-004 | STP-P-01 | Context filters: own identity / authorized academic year | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | STP-F-001, STP-F-002, STP-F-003, STP-F-004 |
| STP-IN-005 | STP-P-02 | own enrollment | UUID FK | A | M06 student_enrollments (read) | derive from identity; no arbitrary student selector | STP-F-005, STP-F-006, STP-F-007 |
| STP-IN-006 | STP-P-02 | date | date | O | M14 published routine read | within relevant year | STP-F-005, STP-F-006, STP-F-007 |
| STP-IN-007 | STP-P-02 | language | enum | O | M05 preference | enabled language | STP-F-005, STP-F-006, STP-F-007 |
| STP-IN-008 | STP-P-02 | Context filters: own enrollment / year / date | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | STP-F-005, STP-F-006, STP-F-007 |
| STP-IN-009 | STP-P-03 | exam | UUID FK | O | M20 candidate query | own candidate only | STP-F-008, STP-F-009, STP-F-010 |
| STP-IN-010 | STP-P-03 | admit reference | UUID FK | C | M23 private download | published schedule, valid own issue | STP-F-008, STP-F-009, STP-F-010 |
| STP-IN-011 | STP-P-03 | session | opaque reference | O | M24 published plan read | own seat only | STP-F-008, STP-F-009, STP-F-010 |
| STP-IN-012 | STP-P-03 | Context filters: own enrollment / exam | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | STP-F-008, STP-F-009, STP-F-010 |
| STP-IN-013 | STP-P-04 | exam | UUID FK | O | M21 published result query | own result only | STP-F-011, STP-F-012, STP-F-013 |
| STP-IN-014 | STP-P-04 | result revision | UUID FK | A/C | M21 results read | authorized published historical state | STP-F-011, STP-F-012, STP-F-013 |
| STP-IN-015 | STP-P-04 | marksheet | UUID FK | C | M22 private download | own eligible published result | STP-F-011, STP-F-012, STP-F-013 |
| STP-IN-016 | STP-P-04 | Context filters: own enrollment / exam / published version | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | STP-F-011, STP-F-012, STP-F-013 |
| STP-IN-017 | STP-P-05 | current password | secret | C | M05 password service | reauthenticate; never log | STP-F-014, STP-F-015, STP-F-016 |
| STP-IN-018 | STP-P-05 | new password | secret | C | M05 password service | approved policy | STP-F-014, STP-F-015, STP-F-016 |
| STP-IN-019 | STP-P-05 | confirm password | secret | C | transient | matches new password | STP-F-014, STP-F-015, STP-F-016 |
| STP-IN-020 | STP-P-05 | language | enum | O | M05 user_preferences | enabled values | STP-F-014, STP-F-015, STP-F-016 |
| STP-IN-021 | STP-P-05 | logout | command | C | M05 session service | revoke per approved policy | STP-F-014, STP-F-015, STP-F-016 |
| STP-IN-022 | STP-P-05 | Context filters: own account / language | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | STP-F-014, STP-F-015, STP-F-016 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| STP-DLG-001 | STP-P-03 | STP-F-009 | Download admit card | STP-IN-009, STP-IN-010, STP-IN-011, STP-IN-012 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-002 | STP-P-04 | STP-F-012 | Download marksheet | STP-IN-013, STP-IN-014, STP-IN-015, STP-IN-016 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-003 | STP-P-05 | STP-F-014 | Change password | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| STP-DLG-004 | STP-P-05 | STP-F-015 | Change language | STP-IN-017, STP-IN-018, STP-IN-019, STP-IN-020, STP-IN-021, STP-IN-022 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| STP-F-001 | STP-P-01 | login | STP-IN-001, STP-IN-002 | — | STP-AO-001 | M05 session with server-bound student identity | STP-OUT-001 | M05 auth / M06 identity |
| STP-F-002 | STP-P-01 | read_profile | STP-IN-003, STP-IN-004 | — | STP-AO-002 | Own allowed profile projection | STP-OUT-001 | M06 student profile |
| STP-F-003 | STP-P-01 | read_history | STP-IN-003, STP-IN-004 | — | STP-AO-003 | Own historical enrollments | STP-OUT-001 | M06 enrollment history |
| STP-F-004 | STP-P-01 | read_subjects | STP-IN-003, STP-IN-004 | — | STP-AO-004 | Own enrolled subject list | STP-OUT-001 | M06 student subjects |
| STP-F-005 | STP-P-02 | read_routine | STP-IN-006, STP-IN-008 | STP-IN-005 | STP-AO-005 | Published effective class routine | STP-OUT-002 | M14 published routine |
| STP-F-006 | STP-P-02 | read_syllabus | STP-IN-007, STP-IN-008 | STP-IN-005 | STP-AO-006 | Published applicable syllabus | STP-OUT-002 | M13 published syllabus |
| STP-F-007 | STP-P-02 | read_notices | STP-IN-008 | STP-IN-005 | STP-AO-007 | Relevant published notices | STP-OUT-002 | M02 notices |
| STP-F-008 | STP-P-03 | read_exam | STP-IN-009, STP-IN-012 | — | STP-AO-008 | Own published exam schedule and roll | STP-OUT-003 | M20 examination |
| STP-F-009 | STP-P-03 | download_admit | STP-IN-009, STP-IN-010 | — | STP-AO-009 | Own eligible authorized admit PDF or denial | STP-OUT-003 | M23 admit card |
| STP-F-010 | STP-P-03 | read_seat | STP-IN-009, STP-IN-011, STP-IN-012 | — | STP-AO-010 | Own published room/seat only | STP-OUT-003 | M24 seat plan |
| STP-F-011 | STP-P-04 | read_result | STP-IN-013, STP-IN-014, STP-IN-016 | — | STP-AO-011 | Own published result and version | STP-OUT-004 | M21 published result |
| STP-F-012 | STP-P-04 | download_marksheet | STP-IN-013, STP-IN-015 | — | STP-AO-012 | Own authorized current or explicitly allowed marksheet | STP-OUT-004 | M22 marksheet |
| STP-F-013 | STP-P-04 | read_history_result | STP-IN-013, STP-IN-014, STP-IN-016 | — | STP-AO-013 | Own permitted historical results | STP-OUT-004 | M21 historical result |
| STP-F-014 | STP-P-05 | change_password | STP-IN-017, STP-IN-018, STP-IN-019 | — | STP-AO-014 | M05 password-change outcome; no echo | STP-OUT-005 | M05 password |
| STP-F-015 | STP-P-05 | change_language | STP-IN-020 | — | STP-AO-015 | Saved language preference | STP-OUT-005 | M05 preferences |
| STP-F-016 | STP-P-05 | logout | STP-IN-021 | — | STP-AO-016 | Session termination outcome | STP-OUT-005 | M05 session |
