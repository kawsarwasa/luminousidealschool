# M11-05 — Output Specification | Online Admission

**Owner acceptance (2026-12-10):** M11–M13 R2 and all 19 decisions accepted explicitly. Remaining technical and institution-policy verification carries forward to STEP 00.06/00.07 and applicable implementation gates. All historical DRAFT/proposed/unaccepted wording below is preserved as review provenance and superseded solely as to owner acceptance, not unresolved technical details. Requirements only; no runtime verification or implementation.


**Source precedence and status:** R2 requirements/design DRAFT for owner Final Acceptance; Phase 00 / STEP 00.03. Master [SRS/DB/Roadmap](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_Management_Master_Plan.md), [Architecture](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/ARCHITECTURE_V1.0.md), [AI Master Prompt](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/master/School_AI_Master_Prompt.txt), [M06 final](https://github.com/kawsarwasa/luminousidealschool/blob/fbf884d5d14a4999e25255683519db03495a0a1b/docs/modules/M06_Student_Management/10_Final_Specification_V1.0.md) at verified base `fbf884d5d14a4999e25255683519db03495a0a1b`; owner-accepted M07–M10 R3 B-01–B-16 from verified GitHub checkpoint [0282cfdb395dfba26ead620bd5f94e8623add9a5](https://github.com/kawsarwasa/luminousidealschool/commit/0282cfdb395dfba26ead620bd5f94e8623add9a5). Latest approved decisions override older drafts only where explicitly approved. M11–M13 decisions below remain proposed. No implementation, migration, runtime tests or source modification. Original HTML/CSS/logo protected; no new modules/features beyond Master scope.

## Output register
| Output ID | Page | Output | Authoritative source | Calculation / fields | Authority | Format |
| --- | --- | --- | --- | --- | --- | --- |
| OA-OUT-001 | P01 | Published admission options | M10 sessions + M02 publication + M12 combinations | Only published, currently open, valid choices; no raw quotas or private IDs needed in public response | Public | HTML |
| OA-OUT-002 | P01 | Application instructions | M02 approved revision | School-specific approved text and checklist; empty unavailable not policy inference | Public | HTML |
| OA-OUT-003 | P02 | Application validation summary | Server validators | Field-specific safe errors; duplicate candidate existence never disclosed publicly | Applicant | HTML |
| OA-OUT-004 | P02 | Upload staging feedback | Shared media service | Accepted/rejected type and size; opaque handle, not private storage URL | Applicant session | HTML |
| OA-OUT-005 | P03 | Submission receipt | admission_applications | Reference, submitted_at, public receipt disclaimer; no admission confirmation | Applicant | Print |
| OA-OUT-006 | P03 | One-time tracking credential | Token issuance response | Raw secret displayed once only; separate from shareable receipt; no-store | Applicant only | HTML |
| OA-OUT-007 | P04 | Public tracking status | Canonical app status mapping | Submitted/review/needs correction/decision/admitted as approved; do not reveal internal reviewer/evidence | Verified applicant | HTML |
| OA-OUT-008 | P05 | Correction instructions and outcome | admission_reviews + revision | Public-safe allowed changes and accepted submission timestamp | Verified applicant | HTML |
| OA-OUT-009 | P06 | Online application queue | admission_applications | Distinct application, source ONLINE; date, class, status, current revision; role-limited identity | Office | Table |
| OA-OUT-010 | P06 | Verification profile | M10 shared review views | Document/duplicate review status and approved placement; no raw token | Authorized office | Detail |
| OA-OUT-011 | P06 | Selection preview/result | Shared staged import and decisions | Matched/invalid/stale rows, actual committed count; no fictitious lottery outcome | Authorized office | Table |
| OA-OUT-012 | P06 | Conversion outcome | admission_enrollments + M06/M05 | Actual committed link + separate provisioning status; no fabricated account success | Authorized office | Detail |
| OA-OUT-013 | P07 | Token metadata | admission_tracking_tokens | Issued/expiry/revoked status; masked reference; never hash/plaintext in admin lists | Authorized office | Table |
| OA-OUT-014 | P07 | Revocation/reissue outcome | Token service and audit | Revoked old credential; one-time replacement to verified intended recipient only | Authorized office/verified recipient | Detail |
| OA-OUT-015 | P08 | Status summary | admission_applications | COUNT DISTINCT app ID by current canonical status, ONLINE and same filters | Authorized office | Table |
| OA-OUT-016 | P08 | Admission conversion report | admission_enrollments + applications | COUNT DISTINCT unreversed canonical confirmations; separate selected vs confirmed | Authorized office | PDF/Excel |
| OA-OUT-017 | P08 | Application list report | Canonical shared dataset | Session/date/class/status/source; allowlisted identity columns only; correct scope | Authorized office | PDF/Excel |
| OA-OUT-018 | P08 | Capacity reference | M12/M06/M10 | Physical=max(0,C−O); reservation-aware=max(0,C−O−R); quota=max(0,S−A−Rs); effective=min(last two) | Authorized office | Table |

## Page output mapping
| Page | Outputs |
| --- | --- |
| OA-P01 | OA-OUT-001, OA-OUT-002 |
| OA-P02 | OA-OUT-003, OA-OUT-004 |
| OA-P03 | OA-OUT-005, OA-OUT-006 |
| OA-P04 | OA-OUT-007 |
| OA-P05 | OA-OUT-008 |
| OA-P06 | OA-OUT-009, OA-OUT-010, OA-OUT-011, OA-OUT-012 |
| OA-P07 | OA-OUT-013, OA-OUT-014 |
| OA-P08 | OA-OUT-015, OA-OUT-016, OA-OUT-017, OA-OUT-018 |

## Reports and exports
| Output | Source | Filters/fields/calculation | Permission | Format |
| --- | --- | --- | --- | --- |
| OA-OUT-005 | admission_applications | Reference, submitted_at, public receipt disclaimer; no admission confirmation | Applicant | Print |
| OA-OUT-016 | admission_enrollments + applications | COUNT DISTINCT unreversed canonical confirmations; separate selected vs confirmed | Authorized office | PDF/Excel |
| OA-OUT-017 | Canonical shared dataset | Session/date/class/status/source; allowlisted identity columns only; correct scope | Authorized office | PDF/Excel |

Reports use explicit effective date/year/version and authorized dataset; recheck scope on download, apply approved M04 branding, preserve issued snapshots where applicable. No result counts may be invented on unavailable source.

All applicable reads/writes use M05 current trusted school, actor, action, object and class/subject scope. No cross-school foreign references. Use server-side validation, no client-only authority, expected revision/fingerprint and guarded mutations. Recheck permission on apply/export/download. Authorized empty is not dependency unavailable. Stable pagination 25 (10/25/50), stable tie by ID, context filters retained; no hidden default changing history. Safe errors, no raw secrets or private URLs. Reuse M04 localization, school timezone and approved document version. Current original dashboard CSS, mobile drawer, component states and brand palette retained; do not infer requirements from mockup sample data. All rules/tests in this document are specifications, not runtime evidence.


## R2 projection/data classification
| Output class | Allowed | Explicitly excluded |
|---|---|---|
| Public landing | Published instruction, offered class and window | Candidate identity, unpublished policy, internal counts |
| Receipt | Application reference, submitted time, generic next action | Student ID before confirmation; token excluded from reprint/export |
| Verified status | Own safe state, permitted correction instruction | Other candidates, internal review evidence and duplicate-match details |
| Office reports | Canonical distinct application count/source, scoped fields | Raw token/hash, unauthorized sensitive attachments |
Report status filters use canonical M10 states and source ONLINE, not UI labels. Admission confirmed means unreversed conversion link. Do not count one application twice through document joins; unavailable canonical source is not 0.
