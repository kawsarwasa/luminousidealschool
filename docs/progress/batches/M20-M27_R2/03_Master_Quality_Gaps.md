# Carry-forward technical and quality findings

| Gap | Finding | Roadmap target |
| --- | --- | --- |
| G01 | Exam schedule/eligibility lineage | Master exam_schedules lacks explicit revision/effective lineage and exam candidate eligibility decision history; propose version/lineage in 00.06, not silent columns. M20 current schedule and session contract must resolve before M23/M24 issue. | 00.06, Phase11 |
| G02 | Exam automatic scheduling | Master no dedicated exam solver job/room booking table. Need approved scheduling job, resource allocation authority and conflict/transaction design; no invented routine table reuse. | 00.06, Phase11 |
| G03 | Marks snapshots and approval lineage | Master hash exists but immutable snapshot payload and revision linkage, idempotency receipt, imports and correction authorization need physical design; hash alone cannot reconstruct approved marks. | 00.06/00.07, Phase11 |
| G04 | Result profile and batch revision | Confirm immutable rule JSON schema, exact rounding/weighted/optional policies, current published constraint and batch hash composition; actual school rules not verified. | 00.06/00.07, Phase12 |
| G05 | Issued documents | Confirm M04 document-number service, artifact retry receipt, issue supersession/revocation lineage, signed template and rendering metadata, actual Bengali print calibration. | 00.06/00.07, Phase11/12/16 |
| G06 | Seat plan resource/session | Define session identity, exact schedule revision mapping, competing room booking lock, layout size bounds, job snapshots and publication history; no unsupported physical columns. | 00.06/00.07, Phase11 |
| G07 | Promotion execution receipt | Resolve canonical enrollment lock order, batch fingerprint/idempotency, failure/reversal history and target year configuration with M06/M10/M12; no duplicate enrollment owner. | 00.06/00.07, Phase15 |
| G08 | Cross-module security and rendering | Exact accepted permission IDs, event names and envelopes, server endpoints, private files, session revocation, scoped imports, visual regression and performance need independent verification. No new permission role hardcoding. | 00.07, Phase01/02/16 |

## Review limitations
R1 has 80 draft documents. No full independent semantic review; per-control/dialog applicability, individual output/report IDs and exact canonical event/permission names require further expansion. No PostgreSQL, runtime, solver, PDF/visual, load or security tests executed. M06 quality parity is not proven. Original M25/M26 page-group owner labels have been reconciled in 01/07/10 and traceability. Page-level output projections and control candidates still require independent per-action review. School-specific grading/merit/eligibility rules not inferred. No Final Acceptance on behalf of owner.

## R2 disposition
R2 narrows action mappings and expands decision enforcement. G01–G08 remain open for exact physical schema, independent review and implementation validation. R1 page-level output groups remain stable; new per-action projections are proposed. Read 06_R2_Deep_Quality_Review.md.
