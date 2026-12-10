# M07-05 — Output Specification

**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified. 2026-12-10. Base commit `fbf884d5d14a4999e25255683519db03495a0a1b`. Phase 00 / STEP 00.03. No implementation, migration, deployment or runtime test.

## Output register
| ID | Output | Pages | Authoritative source | Projection / calculation |
| --- | --- | --- | --- | --- |
| TC-OUT-001 | Teacher list | P01 | staff,teachers, M09, M12 | Distinct teacher ID, code/name, designation, employment/status; no NID/contact default |
| TC-OUT-002 | Teacher editor outcome | P02 | staff,teachers,qualification/experience | Actual committed result or safe conflict |
| TC-OUT-003 | Teacher profile | P03 | staff,teachers,M09,M05 | Authorized personal/employment, expertise, assignment, account context |
| TC-OUT-004 | Qualifications/experience | P04 | staff_qualifications,staff_experiences | Repeating authorized rows and date/year validation |
| TC-OUT-005 | Expertise list | P05 | teacher_expertise,subjects | Distinct expertise subjects, not grant |
| TC-OUT-006 | Assignment roster | P06 | teacher_assignments,class_teacher_assignments,M12 | Teacher/class-section/class-subject/effective interval, separate class teacher rows |
| TC-OUT-007 | Availability/workload | P07 | teacher_availability,teachers,M14/M15,M09 | Intervals, limits, scheduled counts, warnings, candidate screening |
| TC-OUT-008 | Academic activity | P08 | M14/M15,M20,M17 | Published routine, exam duties, contribution counts; no unrelated private data |
| TC-OUT-009 | Document list | P09 | staff_documents,media_files | Private metadata, authorized actions only |
| TC-OUT-010 | Service history | P10 | M09 staff_appointments/staff_service_events; M07 assignments | Chronological effective history, separate employment and academic events |
| TC-OUT-011 | Report preview | P11 | Applicable dataset,M04 | Filter/version-bound authorized preview |
| TC-OUT-012 | Total teachers | P01 | teachers + staff | Distinct eligible teacher profiles; no duplicate join |
| TC-OUT-013 | Active teachers | P01 | staff + effective HR | Distinct effective active teachers |
| TC-OUT-014 | Non-active teachers | P01 | staff + effective HR | Distinct authorized non-active teacher set; do not conflate leave |
| TC-OUT-015 | Teachers on leave | P01 | M09 approved leave | Distinct approved effective leave subset, not extra mutually exclusive status |
| TC-OUT-016 | Assigned classes/subjects | P03,P06 | teacher_assignments | Distinct effective combination at context/date |
| TC-OUT-017 | Service duration | P03,P10 | staff.joining_date,M09 | B-03: calendar elapsed from joining date, not credited service; credited breaks deferred |
| TC-OUT-018 | Daily/weekly scheduled periods | P07,P08 | M14/M15 published version | Count distinct effective period slots, no attendance |
| TC-OUT-019 | Substitute candidates | P07,P08 | M07,M09,M14/M15,M12 | Potential eligibility and safe reasons; no schedule write |
| TC-OUT-020 | Question contribution count | P08 | M17 | Distinct authorized contribution records; exact status set deferred |
| TC-OUT-021 | Account status | P03 | M05 | Link and real provisioning state, not inferred from staff status |

## Report register
| ID | Report | Pages | Columns / purpose | A4 PDF layout candidate |
| --- | --- | --- | --- | --- |
| TC-RPT-001 | Teacher Directory | P11 | Teacher ID/name/designation/effective status; expertise if permitted | Landscape |
| TC-RPT-002 | Qualification Report | P11 | Teacher ID/name, degree/institution/subject/year/result; restricted | Landscape |
| TC-RPT-003 | Service History Report | P10,P11 | Teacher, effective date, appointment/designation/service event | Landscape |
| TC-RPT-004 | Subject-wise Teacher List | P11 | Explicit expertise versus actual assignment report mode; year/class/subject | Landscape |

Report preview, PDF/XLSX/print are separate actions under UP-INT-011; use M04 branding, selected filters and safe dataset. XLSX text fields remain text; no formula injection, raw private media URLs or credentials. Temporary artifact 24h proposed by reuse of M06 convention. Filename safe, no sensitive identifier by default.

## Output acceptance tests
| Test ID | Output | Expected |
| --- | --- | --- |
| TC-OT-001 | TC-OUT-001 | Distinct teacher ID, code/name, designation, employment/status; no NID/contact default; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-002 | TC-OUT-002 | Actual committed result or safe conflict; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-003 | TC-OUT-003 | Authorized personal/employment, expertise, assignment, account context; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-004 | TC-OUT-004 | Repeating authorized rows and date/year validation; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-005 | TC-OUT-005 | Distinct expertise subjects, not grant; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-006 | TC-OUT-006 | Teacher/class-section/class-subject/effective interval, separate class teacher rows; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-007 | TC-OUT-007 | Intervals, limits, scheduled counts, warnings, candidate screening; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-008 | TC-OUT-008 | Published routine, exam duties, contribution counts; no unrelated private data; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-009 | TC-OUT-009 | Private metadata, authorized actions only; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-010 | TC-OUT-010 | Chronological effective history, separate employment and academic events; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-011 | TC-OUT-011 | Filter/version-bound authorized preview; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-012 | TC-OUT-012 | Distinct eligible teacher profiles; no duplicate join; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-013 | TC-OUT-013 | Distinct effective active teachers; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-014 | TC-OUT-014 | Distinct authorized non-active teacher set; do not conflate leave; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-015 | TC-OUT-015 | Distinct approved effective leave subset, not extra mutually exclusive status; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-016 | TC-OUT-016 | Distinct effective combination at context/date; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-017 | TC-OUT-017 | B-03: calendar elapsed from joining date, not credited service; credited breaks deferred; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-018 | TC-OUT-018 | Count distinct effective period slots, no attendance; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-019 | TC-OUT-019 | Potential eligibility and safe reasons; no schedule write; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-020 | TC-OUT-020 | Distinct authorized contribution records; exact status set deferred; unauthorized fields omitted, unavailable distinct from zero |
| TC-OT-021 | TC-OUT-021 | Link and real provisioning state, not inferred from staff status; unauthorized fields omitted, unavailable distinct from zero |


### Registration and assignment
1. Validate trusted school/actor, M05 permission, compatible M09 designation and employment type, initial appointment authority, staff identity review and expected revision.
2. Acquire agreed shared staff identity/sequence lock and M05 guard in deterministic project-wide order. Create/reuse staff only if review permits; create teacher extension, initial HR appointment, qualifications/experience/expertise as applicable, validated file references. All required writes and audit/outbox atomic. Do not create user automatically.
3. For teaching assignment, lock affected teacher and academic context, re-read eligibility, year/class/medium/group/class-subject and existing intervals; apply only authorized effective change. Update applicable M05 authorization revision in same transaction. Dispatch canonical TeacherAssignmentChanged after commit.
4. M14/M15 consume fresh authorized constraint context and review affected future routine. Published historical routine/exam never automatically rewritten.

### Calculation examples
Five configured daily limits of 5, published slot counts 5+4+5+3+4=21, weekly limit 25 gives 4 remaining weekly; with 4 today, min(5−4,25−21)=1 additional slot within both numeric limits. This is not eligibility until availability, approved leave, actual assignment and collision checks pass. If a limit is missing, display unresolved policy rather than unlimited.
Subject expertise Mathematics + Physics does not confer VI-A Physics when actual assignments are VI-A Mathematics and IX-B Physics. Class teacher access is independently scoped.

## R2 review precedence
This is a proposed overlay on the retained first draft, not an accepted change. The R2 registers below and [batch decision register](../03_Cross_Module_Audit_and_Decisions.md) resolve the listed B-01–B-16 questions for owner review; older “pending”, “unresolved”, “candidate” alternatives, counts and generic placements in the retained R1 sections are superseded only where an explicit R2 replacement exists. Accepted M01–M06 specifications remain authoritative. No runtime behavior proven.

## R2 output projection and delivery register
| Output/report ID | Name | Page | Source | Exact projection / column intent | Delivery/context |
| --- | --- | --- | --- | --- | --- |
| TC-OUT-001 | Teacher list | P01 | staff,teachers, M09, M12 | Distinct teacher ID, code/name, designation, employment/status; no NID/contact default | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-002 | Teacher editor outcome | P02 | staff,teachers,qualification/experience | Actual committed result or safe conflict | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-003 | Teacher profile | P03 | staff,teachers,M09,M05 | Authorized personal/employment, expertise, assignment, account context | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-004 | Qualifications/experience | P04 | staff_qualifications,staff_experiences | Repeating authorized rows and date/year validation | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-005 | Expertise list | P05 | teacher_expertise,subjects | Distinct expertise subjects, not grant | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-006 | Assignment roster | P06 | teacher_assignments,class_teacher_assignments,M12 | Teacher/class-section/class-subject/effective interval, separate class teacher rows | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-007 | Availability/workload | P07 | teacher_availability,teachers,M14/M15,M09 | Intervals, limits, scheduled counts, warnings, candidate screening | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-008 | Academic activity | P08 | M14/M15,M20,M17 | Published routine, exam duties, contribution counts; no unrelated private data | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-009 | Document list | P09 | staff_documents,media_files | Private metadata, authorized actions only | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-010 | Service history | P10 | M09 staff_appointments/staff_service_events; M07 assignments | Chronological effective history, separate employment and academic events | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-011 | Report preview | P11 | Applicable dataset,M04 | Filter/version-bound authorized preview | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-012 | Total teachers | P01 | teachers + staff | Distinct eligible teacher profiles; no duplicate join | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-013 | Active teachers | P01 | staff + effective HR | Distinct effective active teachers | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-014 | Non-active teachers | P01 | staff + effective HR | Distinct authorized non-active teacher set; do not conflate leave | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-015 | Teachers on leave | P01 | M09 approved leave | Distinct approved effective leave subset, not extra mutually exclusive status | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-016 | Assigned classes/subjects | P03,P06 | teacher_assignments | Distinct effective combination at context/date | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-017 | Service duration | P03,P10 | staff.joining_date,M09 | B-03: calendar elapsed from joining date, not credited service; credited breaks deferred | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-018 | Daily/weekly scheduled periods | P07,P08 | M14/M15 published version | Count distinct effective period slots, no attendance | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-019 | Substitute candidates | P07,P08 | M07,M09,M14/M15,M12 | Potential eligibility and safe reasons; no schedule write | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-020 | Question contribution count | P08 | M17 | Distinct authorized contribution records; exact status set deferred | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-OUT-021 | Account status | P03 | M05 | Link and real provisioning state, not inferred from staff status | Filter and as-of bound; only authorized fields; distinguish unavailable/empty; counts distinct by stated grain |
| TC-RPT-001 | Teacher Directory | P11 | Applicable source and M04/M05 | Teacher ID/name/designation/effective status; expertise if permitted | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| TC-RPT-002 | Qualification Report | P11 | Applicable source and M04/M05 | Teacher ID/name, degree/institution/subject/year/result; restricted | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| TC-RPT-003 | Service History Report | P10,P11 | Applicable source and M04/M05 | Teacher, effective date, appointment/designation/service event | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |
| TC-RPT-004 | Subject-wise Teacher List | P11 | Applicable source and M04/M05 | Explicit expertise versus actual assignment report mode; year/class/subject | A4 Landscape; approved template/version; current export permission, XLSX text-safe, original snapshot if issued |

## R2 calculation and historical semantics
| Output/metric | Definition |
| --- | --- |
| TC-OUT-012/013/014 | teacher UUID distinct, authorized profile universe; active by effective HR state; non-active total−active only when complete and same scope |
| TC-OUT-015 | distinct eligible teachers with effective approved not reversed leave on selected date; subset, not add to total |
| TC-OUT-016 | distinct (class_section_id,class_subject_id) effective actual assignments; separate expertise |
| TC-OUT-017 | elapsed calendar duration from joining date to as-of, explicit label; credited service unknown |
| TC-OUT-018/019 | distinct published slots; remaining max(0,min(daily limit−day slots,weekly limit−week slots)); unknown if required policy missing; candidate excludes conflicts/leave |
| TC-OUT-020/021 | distinct M17 question IDs by disclosed status; M05 actual staff link/account state |

Report preview bound to filter/actor/authority/data version and approved M04 branding. Export/print current authorization rechecked. No raw private URL, NID, salary or leave reason unless purpose-specific authorized. Preview is not a committed operation.


## R3 controlling semantic clarification — B-04/B-05

M04 calendar stores 0..6, Monday=0, Sunday=6 (SC-DC-009/010). API ISO 1..7 → stored n−1, stored → ISO n+1; reject out-of-range and missing year. Availability is year-scoped; absent row or unapproved missing workload limit produces UNKNOWN and blocks automatic eligibility, not an implicit unlimited allowance. Actual assignment, not expertise, authorizes scope. Co-teaching may coexist for different teachers; duplicate overlapping same teacher/pair and overlapping class-teacher intervals are prohibited.

See [R3 review and acceptance fixtures](../05_R3_Semantic_Review.md). This is a proposed requirements design, not an accepted or implemented change.
