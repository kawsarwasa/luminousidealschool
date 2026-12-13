> **Owner acceptance (2026-12-13): R2 accepted for requirements/design, including the 18 decision IDs.** Historical draft labels below are superseded by the [acceptance record](../../progress/batches/M20-M27_R2/ACCEPTANCE.md). Technical verification remains pending; no runtime/physical design validation is implied.

# M26-04 — Teacher Portal: Input Specification

**Status:** R2 FINAL REVIEW DRAFT — STEP 00.05; owner acceptance pending. Requirements/design only; no source change, migration or runtime test. Exact physical design and independent semantic verification remain open.

Server derives school and actor from M05 session; default deny, action/object scope, recheck on submit/download. Context filters cannot widen grants. All mutations use canonical owner service, expected revision and operation key; transactions, audit and outbox only with committed change. Never claim successful mutation before commit. Original dashboard CSS/logo, responsive breakpoints and navigation retained. No excluded feature.

R required; C conditional on selected action; O optional; A auto/read-only; combinations such as A/C require owner validation. UUID values are references, not free text. No defaults assumed except Master explicit defaults. Page-level candidate function mapping is deliberately broader than final per-control applicability.

| ID | Page | Field | Type | Applicability | Source/storage | Validation | Page function candidates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TEP-IN-001 | TEP-P-01 | username | text | R | M05 authentication service | active authorized staff | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 |
| TEP-IN-002 | TEP-P-01 | password | secret | R | M05 authentication service | transient never log | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 |
| TEP-IN-003 | TEP-P-01 | year | UUID FK | O | M07 teacher assignment query | scope by effective assignment | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 |
| TEP-IN-004 | TEP-P-01 | Context filters: own staff identity / authorized year | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | TEP-F-001, TEP-F-002, TEP-F-003, TEP-F-004 |
| TEP-IN-005 | TEP-P-02 | date | date | O | M14 routine service | own effective schedule | TEP-F-005, TEP-F-006, TEP-F-007 |
| TEP-IN-006 | TEP-P-02 | class/subject | FK context | O | M07 assignments (read) | only granted scope | TEP-F-005, TEP-F-006, TEP-F-007 |
| TEP-IN-007 | TEP-P-02 | Context filters: year / date / assigned class/subject | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | TEP-F-005, TEP-F-006, TEP-F-007 |
| TEP-IN-008 | TEP-P-03 | class/subject | FK context | R | M07 assignment + M12 | effective scope | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-009 | TEP-P-03 | question inputs | owner form | C | M17 input spec (reuse all IDs) | same validation/permission, no local bank | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-010 | TEP-P-03 | paper inputs | owner form | C | M18 input spec | exact M20 context, action-specific access | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-011 | TEP-P-03 | generation inputs | owner form | C | M19 input spec | approved bank only; no AI | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-012 | TEP-P-03 | paper reference | UUID FK | C | M18 paper service | authorized artifact type | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-013 | TEP-P-03 | Context filters: year / assigned class / subject / exam / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | TEP-F-008, TEP-F-009, TEP-F-010, TEP-F-011, TEP-F-012 |
| TEP-IN-014 | TEP-P-04 | exam/subject | FK context | R | M20 scope | assigned teacher and exact exam subject | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-IN-015 | TEP-P-04 | marks inputs | owner form | C | M20 EX/MK fields | reuse validation; no duplicated writes | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-IN-016 | TEP-P-04 | duty date | date | O | M20 exam_duties query | own duties | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-IN-017 | TEP-P-04 | result batch | UUID FK | O | M21 scoped published read | authorized class/subject | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-IN-018 | TEP-P-04 | Context filters: year / exam / class / subject / duty date | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | TEP-F-013, TEP-F-014, TEP-F-015, TEP-F-016 |
| TEP-IN-019 | TEP-P-05 | leave type/dates/reason | owner form | C | M09 leave service | use approved balance and policy | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |
| TEP-IN-020 | TEP-P-05 | current/new/confirm password | secret fields | C | M05 service | reauthentication and policy | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |
| TEP-IN-021 | TEP-P-05 | language | enum | O | M05 user_preferences | enabled values | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |
| TEP-IN-022 | TEP-P-05 | logout | command | C | M05 session service | revoke per policy | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |
| TEP-IN-023 | TEP-P-05 | Context filters: own identity / leave year / status | scoped selectors | O | request only | dependent options resolved from server; reset incompatible filters; no unbounded query | TEP-F-017, TEP-F-018, TEP-F-019, TEP-F-020, TEP-F-021 |

## Dialog placement
| Dialog | Page | Function | Purpose | Candidate controls | Behavior |
| --- | --- | --- | --- | --- | --- |
| TEP-DLG-001 | TEP-P-03 | TEP-F-008 | Author question | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-002 | TEP-P-03 | TEP-F-010 | Build authorized paper | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-003 | TEP-P-03 | TEP-F-011 | Generate approved-bank paper proposal | TEP-IN-008, TEP-IN-009, TEP-IN-010, TEP-IN-011, TEP-IN-012, TEP-IN-013 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-004 | TEP-P-04 | TEP-F-014 | Enter permitted marks | TEP-IN-014, TEP-IN-015, TEP-IN-016, TEP-IN-017, TEP-IN-018 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-005 | TEP-P-05 | TEP-F-018 | Request leave | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |
| TEP-DLG-006 | TEP-P-05 | TEP-F-020 | Change password or language | TEP-IN-019, TEP-IN-020, TEP-IN-021, TEP-IN-022, TEP-IN-023 | Confirm exact selected source and expected revision; reason when required; cancel no mutation; show validation and receipt |

## R2 action-specific refinement — proposed

Existing R1 page candidates remain historical; this matrix narrows them by action. Selected record identity, school, actor, grant, applicable source revision and operation key are server context, not new user-entered fields. Auto/C fields are resolved or validated by owner; selection does not imply authorization. Exact physical request field names and permission IDs are not asserted approved. Controls may be inherited from a prior wizard step; issue/approval actions bind the prior validated selection fingerprint.

| Function | Page | Action | Input/control IDs | Server-derived IDs | Action output ID | Output / receipt | Existing output group | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TEP-F-001 | TEP-P-01 | login | TEP-IN-001, TEP-IN-002 | — | TEP-AO-001 | M05 session with active staff and grant scope | TEP-OUT-001 | M05 auth / M07 staff identity |
| TEP-F-002 | TEP-P-01 | read_profile | TEP-IN-003, TEP-IN-004 | — | TEP-AO-002 | Own allowed staff profile | TEP-OUT-001 | M07 teacher profile |
| TEP-F-003 | TEP-P-01 | read_assignments | TEP-IN-003, TEP-IN-004 | — | TEP-AO-003 | Effective assigned class-subject pairs | TEP-OUT-001 | M07 assignment |
| TEP-F-004 | TEP-P-01 | read_students | TEP-IN-003, TEP-IN-004 | — | TEP-AO-004 | Minimal student roster in exact grant scope | TEP-OUT-001 | M06 scoped student list / M07 grant |
| TEP-F-005 | TEP-P-02 | read_routine | TEP-IN-005, TEP-IN-006, TEP-IN-007 | — | TEP-AO-005 | Own published routine and exceptions | TEP-OUT-002 | M14 routine |
| TEP-F-006 | TEP-P-02 | read_workload | TEP-IN-005, TEP-IN-006, TEP-IN-007 | — | TEP-AO-006 | Own workload by effective date | TEP-OUT-002 | M07/M14 workload |
| TEP-F-007 | TEP-P-02 | read_notices | TEP-IN-005, TEP-IN-007 | — | TEP-AO-007 | Relevant published notices | TEP-OUT-002 | M02 notices |
| TEP-F-008 | TEP-P-03 | create_question | TEP-IN-008, TEP-IN-009 | — | TEP-AO-008 | M17 question draft and validation receipt | TEP-OUT-003 | M17 question authoring |
| TEP-F-009 | TEP-P-03 | read_review | TEP-IN-008, TEP-IN-013 | — | TEP-AO-009 | Own question revision and review status | TEP-OUT-003 | M17 review status |
| TEP-F-010 | TEP-P-03 | build_paper | TEP-IN-008, TEP-IN-010 | — | TEP-AO-010 | M18 authorized paper draft receipt | TEP-OUT-003 | M18 paper builder |
| TEP-F-011 | TEP-P-03 | generate_paper | TEP-IN-008, TEP-IN-011 | — | TEP-AO-011 | M19 generation job/proposal status | TEP-OUT-003 | M19 generator |
| TEP-F-012 | TEP-P-03 | read_paper | TEP-IN-008, TEP-IN-012 | — | TEP-AO-012 | Authorized paper projection; key excluded unless separately granted | TEP-OUT-003 | M18 artifact service |
| TEP-F-013 | TEP-P-04 | read_duty | TEP-IN-014, TEP-IN-016, TEP-IN-018 | — | TEP-AO-013 | Own exam duty list | TEP-OUT-004 | M20 exam duties |
| TEP-F-014 | TEP-P-04 | enter_marks | TEP-IN-014, TEP-IN-015 | — | TEP-AO-014 | M20 marks command receipt or scoped validation errors | TEP-OUT-004 | M20 marks |
| TEP-F-015 | TEP-P-04 | read_marks | TEP-IN-014, TEP-IN-018 | — | TEP-AO-015 | Assigned subject marks completion projection | TEP-OUT-004 | M20 marks progress |
| TEP-F-016 | TEP-P-04 | read_results | TEP-IN-014, TEP-IN-017, TEP-IN-018 | — | TEP-AO-016 | Permitted published/authorized result projection | TEP-OUT-004 | M21 scoped results |
| TEP-F-017 | TEP-P-05 | read_leave | TEP-IN-023 | — | TEP-AO-017 | Own leave balance with approved policy period | TEP-OUT-005 | M09 leave balance |
| TEP-F-018 | TEP-P-05 | request_leave | TEP-IN-019 | — | TEP-AO-018 | M09 leave request and actual status | TEP-OUT-005 | M09 leave request |
| TEP-F-019 | TEP-P-05 | read_leave_status | TEP-IN-023 | — | TEP-AO-019 | Own leave history and decision status | TEP-OUT-005 | M09 leave status |
| TEP-F-020 | TEP-P-05 | change_preferences | TEP-IN-020, TEP-IN-021 | — | TEP-AO-020 | M05 independent password/language outcomes | TEP-OUT-005 | M05 password/preferences |
| TEP-F-021 | TEP-P-05 | logout | TEP-IN-022 | — | TEP-AO-021 | M05 session revoked | TEP-OUT-005 | M05 session |
