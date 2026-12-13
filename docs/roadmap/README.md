# Roadmap and document precedence

The original complete roadmap is Part III of [Master Project Specification](../master/School_Management_Master_Plan.md). Do not create a competing roadmap. The current step and accepted modules are recorded in [Development Progress](../progress/DEVELOPMENT_PROGRESS.md).

Read [Architecture V1.0](../master/ARCHITECTURE_V1.0.md), [AI Master Prompt](../master/School_AI_Master_Prompt.txt), and the latest accepted module specifications in ../modules/ before starting work. Approval gates apply to every step. Current milestone is documentation only; Phase 01 folder creation/refactoring and all implementation require subsequent explicit approval.


## M07–M13 batch exception

M07–M10 R3 and B-01–B-16 accepted. After verified checkpoint, M11–M13 requirements/design may proceed as one batch without interim approvals; no draft push before final acceptance. Original roadmap and all implementation approval gates unchanged. See ../master/BATCH_DOCUMENTATION_POLICY_M07-M13.md.


## STEP 00.04 — M14–M19 batch exception

M11–M13 R2 and all 19 decisions accepted. STEP 00.03 closed upon verified checkpoint. M14–M19 requirements/design may proceed as one batch without interim approvals; no draft push before final acceptance. M16 Printable ID Card Generator replaces RFID; original roadmap and all implementation approval gates unchanged. See ../master/BATCH_DOCUMENTATION_POLICY_M14-M19.md.


## STEP 00.05 — M20–M27 batch exception

M14–M19 R1 and all 13 decisions accepted; STEP 00.04 closes upon verified documentation checkpoint. M20–M27 requirements/design may proceed as one batch without interim approvals; no draft push before final acceptance. Master scope, M06 quality baseline, original roadmap and all implementation approval gates unchanged. No source or assets modification. See ../master/BATCH_DOCUMENTATION_POLICY_M20-M27.md.


## STEP 00.06 — Master database consolidation

M20–M27 R2 and all 18 decisions accepted; STEP 00.05 closes upon verified documentation checkpoint. STEP 00.06 database dictionary, ERD and business rule consolidation is authorized for review. Preserve approved decisions, record unresolved technical discrepancies, and obtain owner acceptance before pushing new STEP 00.06 specifications. No source, asset, migration, runtime, or deployment changes. Original roadmap and subsequent approval gates unchanged.


## STEP 00.07 — Permission matrix and acceptance fixtures

STEP 00.06 R4 owner-accepted, including 220 logical table proposals, 18 reconciliation decisions and R4 refinements. STEP 00.06 closes upon verified documentation checkpoint. STEP 00.07 permission registry, action/role/scope and approval authority matrix, acceptance fixture specifications and security/DB/UI criteria authorized for review. Preserve approved source scope and all deferred implementation gates. No STEP 00.07 draft push before owner acceptance; no source, asset, migration, runtime or deployment changes. Phase 00 final acceptance and separate Phase 01 authorization remain required. See ../master/database/STEP_00.06_R4/ACCEPTANCE.md.


## Phase 00 acceptance and continuing authorization


Owner's explicit 2026-12-13 authorization: “purata sesh koro, sudhu github permission jodi lage tobe ask korbe, na hole road map onujai sesh koro. complete project. all permitted.” This accepts STEP 00.07 R1 and P007-01–07, and the Phase 00 logical requirements baseline; it authorizes continued implementation in the original roadmap order without repeated per-step approval requests for approved scope. All security, migration, testing, data integrity, design protection, release and Git verification gates remain mandatory. No new modules, invented policy, unverified production readiness or secret material. Phase 01 authorized. See docs/master/PHASE_00_FINAL_ACCEPTANCE.md.


## 2026-12-13 — Owner-approved root layout amendment

Use docs/master/ARCHITECTURE_V1.1_ROOT_LAYOUT.md as the latest physical layout authority. Root-level Django apps, central templates/ and static/, no frontend/backend/apps wrapper. This supersedes ARCH-001 and old physical paths only. Retain approved module ownership, original design, exclusions and verification gates. Additive directory markers only; STEP 01.01 version verification and subsequent executable foundation remain pending.
