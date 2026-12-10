# M11-02 — Page Inventory | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Page inventory and complete function/input/output mapping
| Page ID | Title | Proposed route | Actor | Purpose | Functions | Inputs | Outputs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OA-P01 | Admission landing | /admission/ | Public | Read approved public session and class choices only | OA-F-001, OA-F-002, OA-F-003 | OA-IN-001 | OA-OUT-001, OA-OUT-002 |
| OA-P02 | Online application | /admission/apply/ | Public | Submit a complete application snapshot to M10 | OA-F-004, OA-F-005, OA-F-006, OA-F-007, OA-F-008, OA-F-009, OA-F-010, OA-F-011 | OA-IN-001, OA-IN-002, OA-IN-003, OA-IN-004, OA-IN-005, OA-IN-006, OA-IN-007, OA-IN-008, OA-IN-009, OA-IN-010, OA-IN-011, OA-IN-012, OA-IN-013, OA-IN-014, OA-IN-015, OA-IN-016, OA-IN-017, OA-IN-018, OA-IN-019, OA-IN-020, OA-IN-021, OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-040 | OA-OUT-003, OA-OUT-004 |
| OA-P03 | Submission receipt | /admission/receipt/ | Applicant session | One-time receipt and tracking credential delivery | OA-F-012, OA-F-013 | OA-IN-025, OA-IN-026, OA-IN-040, OA-IN-041 | OA-OUT-005, OA-OUT-006 |
| OA-P04 | Secure tracking | /admission/track/ | Public / verified applicant | Authenticate with reference plus secret; display only own allowlisted status | OA-F-014, OA-F-015, OA-F-016 | OA-IN-025, OA-IN-026 | OA-OUT-007 |
| OA-P05 | Correction submission | /admission/correct/ | Verified applicant | Submit replacement data only when authorized for current revision | OA-F-017, OA-F-018, OA-F-019 | OA-IN-022, OA-IN-023, OA-IN-024, OA-IN-028, OA-IN-029 | OA-OUT-008 |
| OA-P06 | Online application queue | /admin/admission/applications/?source=ONLINE | M05 authorized office | Reuse M10 list, review and decision routes; no parallel workflow | OA-F-020, OA-F-021, OA-F-022, OA-F-023, OA-F-024 | OA-IN-028, OA-IN-030, OA-IN-031, OA-IN-032, OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-040, OA-IN-041 | OA-OUT-009, OA-OUT-010, OA-OUT-011, OA-OUT-012 |
| OA-P07 | Tracking administration | /admin/admission/tracking/ | M05 authorized office | Manage credential revocation/reissue after identity verification | OA-F-025, OA-F-026 | OA-IN-025, OA-IN-027, OA-IN-032 | OA-OUT-013, OA-OUT-014 |
| OA-P08 | Online admission reports | /admin/admission/reports/?source=ONLINE | Authorized reporting role | Reuse M10 reporting service with explicit online scope | OA-F-027, OA-F-028 | OA-IN-033, OA-IN-034, OA-IN-035, OA-IN-036, OA-IN-037, OA-IN-038, OA-IN-039 | OA-OUT-015, OA-OUT-016, OA-OUT-017, OA-OUT-018 |

Routes are candidate requirements, not existing implemented URLs. Query filter variants reuse existing service/routes where applicable. Menu access follows M05; public routes do not expose office actions.

## Dialog inventory
| Dialog ID | Page | Purpose | Guard and behavior |
| --- | --- | --- | --- |
| OA-DLG-01 | OA-P02 | Review submission | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-02 | OA-P02 | Upload failure | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-03 | OA-P03 | Confirm saved credential | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-04 | OA-P04 | End tracking session | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-05 | OA-P05 | Confirm correction | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-06 | OA-P06 | Selection import preview | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-07 | OA-P07 | Reissue | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-08 | OA-P07 | Revoke | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |
| OA-DLG-09 | OA-P08 | Export confirmation | Current applicable page context; recheck actor, expected revision, validated fields; safe cancel/no write; confirmation only for intended action. |

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.

## Controlling P05 correction field mapping
OA-P05 additionally reuses OA-IN-005–021 only where explicitly authorized by the exact current-revision correction request; all other existing values remain server-controlled. The section and dialog mappings in the following supplemental register control older page-only maps.


## R2 — Candidate action/permission matrix

Names below are logical action families, not approved M05 registry keys or new role grants. Each mutating action needs explicit M05 action-level permission and current scope; UI visibility is not authorization. Public or tracking-only contexts cannot inherit office authority.

| Function | Page | Action | Candidate family | Context | Owner | Guard |
| --- | --- | --- | --- | --- | --- | --- |
| OA-F-001 | OA-P01 | Read open public session | public.read | PUBLIC | M04 year, M10 session, M02 publication | Published projection only |
| OA-F-002 | OA-P01 | Resolve valid class choices | public.read | PUBLIC | M12 class/medium/shift and M10 quota | Published projection only |
| OA-F-003 | OA-P01 | Show approved application instructions | public.read | PUBLIC | M01/M02 publication | Published projection only |
| OA-F-004 | OA-P02 | Validate applicant identity | application.prepare | PUBLIC_SESSION | M06 validators | Scoped draft/staging; no committed application |
| OA-F-005 | OA-P02 | Validate guardian and address | application.prepare | PUBLIC_SESSION | M06/M10 | Scoped draft/staging; no committed application |
| OA-F-006 | OA-P02 | Stage photo privately | application.prepare | PUBLIC_SESSION | Shared private media | Scoped draft/staging; no committed application |
| OA-F-007 | OA-P02 | Stage supporting documents privately | application.prepare | PUBLIC_SESSION | Shared private media | Scoped draft/staging; no committed application |
| OA-F-008 | OA-P02 | Review application and declaration | application.prepare | PUBLIC_SESSION | M10 snapshot validators | Scoped draft/staging; no committed application |
| OA-F-009 | OA-P02 | Submit atomic online application | application.submit | PUBLIC_SESSION | M10 canonical create service | M10 operation; receipt only; credential once |
| OA-F-010 | OA-P02 | Prevent duplicate submission on retry | application.submit | PUBLIC_SESSION | M10 operation receipt | M10 operation; receipt only; credential once |
| OA-F-011 | OA-P02 | Flag potential duplicates for office | application.submit | PUBLIC_SESSION | M10 admission_reviews, M06 identity | M10 operation; receipt only; credential once |
| OA-F-012 | OA-P03 | Issue initial tracking credential | application.submit | PUBLIC_SESSION | OA token service | M10 operation; receipt only; credential once |
| OA-F-013 | OA-P03 | Generate public receipt | application.submit | PUBLIC_SESSION | M10 application source | M10 operation; receipt only; credential once |
| OA-F-014 | OA-P04 | Verify tracking credential | tracking.verify/read/end | TRACKING_SCOPE | OA token service | Reference/credential or valid session; own record only |
| OA-F-015 | OA-P04 | Render safe status | tracking.verify/read/end | TRACKING_SCOPE | M10 canonical lifecycle | Reference/credential or valid session; own record only |
| OA-F-016 | OA-P04 | End tracking session | tracking.verify/read/end | TRACKING_SCOPE | OA auth context | Reference/credential or valid session; own record only |
| OA-F-017 | OA-P05 | Display correction request | application.correct | TRACKING_SCOPE | M10 revision review | Current return request, revision and field mask |
| OA-F-018 | OA-P05 | Submit correction snapshot | application.correct | TRACKING_SCOPE | M10 edit service | Current return request, revision and field mask |
| OA-F-019 | OA-P05 | Resubmit for office review | application.correct | TRACKING_SCOPE | M10 shared transition | Current return request, revision and field mask |
| OA-F-020 | OA-P06 | Find online applications | office.read | M05 | M10 shared list | Authorized queue scope |
| OA-F-021 | OA-P06 | Review and verify application | office.verify | M05 | M10 canonical review | Current revision; exact evidence |
| OA-F-022 | OA-P06 | Record applicable selection result | office.decision | M05 | M10 decision workflow | Decision/import separate authority |
| OA-F-023 | OA-P06 | Manage waiting list and decisions | office.decision | M05 | M10 decision service | Decision/import separate authority |
| OA-F-024 | OA-P06 | Convert approved application | office.convert | M05 | M10/M06 shared conversion | M10/M06; approval and capacity recheck |
| OA-F-025 | OA-P07 | Revoke tracking credential | tracking.admin | M05 | OA token service | Revoke/reissue distinct privileged actions |
| OA-F-026 | OA-P07 | Reissue tracking credential | tracking.admin | M05 | OA token service | Revoke/reissue distinct privileged actions |
| OA-F-027 | OA-P08 | Generate online admission status report | report.read | M05 | M10 report service | Authorized scope |
| OA-F-028 | OA-P08 | Export authorized report | report.export | M05 | M04 branding, M05 permissions | Independent export permission |
