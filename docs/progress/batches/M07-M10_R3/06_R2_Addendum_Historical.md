**OWNER ACCEPTED — R3 requirements/design, 2026-12-10.** All 40 documents and B-01–B-16 accepted by explicit owner instruction. Remaining technical verification deferred to the designated implementation/verification stages. R3 controlling corrections and the accepted decision register supersede conflicting historical R1/R2 candidate wording. Institutional defaults and future policy gates explicitly left open remain open. This is not implementation acceptance or evidence of runtime tests. GitHub checkpoint is pending until the repository commit is successfully pushed and verified.

> Historical review evidence follows; candidate status statements refer to the pre-acceptance package.

# M07–M10 R2 — Final Review Addendum

Status: Proposed, owner acceptance pending; documentation only. Read together with R2, especially decision register B-01–B-16. The original R2 archive is unchanged. These clarifications take precedence for final owner review only; they do not amend accepted M01–M06 or authorize repository changes.

## Additional review evidence
- R1 and R2 ZIPs compared by module-relative file path and byte content: 40/40 corresponding step files changed; 443,530 → 977,897 bytes. R2 ZIP CRC integrity passed. All decision identifiers B-01 through B-16 present in the decision register.
- M06 final spec read at pinned commit `fbf884d5d14a4999e25255683519db03495a0a1b`, blob `b0c93854d6428255b139692318a9288073f8104a`. M06 specifies 110 business rules within 302 total rules, 88 inputs, 56 outputs, 18 integration contracts, 20 table designs, 32 constraints, 20 index candidates, 256 planned tests and 16 reconciliation entries. R2 comparisons must distinguish business rules from all rule categories.
- Prior R2 audit reports 32 structural checks passed. This additional review did not rerun all 32 checks, perform independent line-by-line semantic verification of all 40 files, or execute any of the 616 planned test scenarios. No repository writes, source code edits or migrations were performed.

## Clarifications for owner review

### C-01 — B-05 weekday convention
Finding: R2 uses the phrase `Weekday ISO Monday=0…Sunday=6`; ISO weekday numbering is Monday=1 through Sunday=7. Zero-based Monday=0 through Sunday=6 is a different convention.
Proposed resolution: Use the existing approved M04 calendar representation as authoritative. If zero-based storage is already approved, label it explicitly zero-based and convert ISO/UI/API inputs only at boundaries; if ISO representation is approved, retain 1–7. Never introduce a second persisted weekday convention or silently shift an existing calendar.
Affected documents: M07 input, business rules, database and integration; B-05 cross-module decision; M04/M14/M15 contracts. Acceptance cases: Monday and Sunday round-trip without shift; holidays and availability match the same institution-local date; invalid day rejected.
Gate: Verify M04 exact enumeration before final data dictionary/implementation; no calendar amendment implied.

### C-02 — B-11/B-16 transaction lock order
Finding: B-11 lists section, quota, application/hold locks while B-16 defines a global order beginning with the security guard and workflow/operation before identity and academic resources. The B-11 list must not be interpreted as a different acquisition sequence.
Proposed resolution: Treat B-16 as the controlling global order, subject to reconciliation with accepted M05/M06. Candidate admission order: security guard (when applicable) → canonical operation/application → student identity if needed → physical section(s) in deterministic ID order → session quota(s) in deterministic ID order → reservation/child rows → atomic writes and audit/outbox. For expiry/release jobs use the same shared-resource order; avoid acquiring an application after acquiring a section. Recheck eligibility, current revisions, hold expiry, capacity and quota after the locks; retries must be idempotent. If the accepted M06 canonical service defines a conflicting order, flag the conflict and reconcile through a separate amendment instead of overriding it.
Affected documents: M10 integration/database/business rules; B-11/B-16 cross-module register; M06/M11/M12 shared capacity contract. Acceptance cases: two applicants competing for one seat; expiry versus conversion; reversal versus new admission; retry after rollback; no overbooking or duplicate conversion. Exact SQL locking and deadlock tests remain implementation gates.

### C-03 — M06 quality parity and acceptance boundary
R2 is a requirements-design review candidate, not a demonstrated exact match to all M06 documentation dimensions. It still needs final reconciliation of per-page/output mappings, exact database column/constraint/index registers, formal action and event contracts, and concrete test fixtures where the R2 audit records gaps. Owner acceptance of proposed policies must not be represented as technical verification or implementation acceptance. All 16 B-decisions remain proposals until explicit batch acceptance; institution-specific defaults, NID applicability, retention, solver policies and other deferred items remain named gates. Do not infer a legal requirement, deployment choice, migration approval or permission registry approval from this batch.

## Gate summary
- Owner batch decision: pending.
- Documentation scope: M07–M10 only; preserve accepted M01–M06.
- Structural checks: archive and file comparison verified; prior audit results distinguished above.
- Runtime/independent semantic verification: not complete.
- Repository: no push, no source change. This addendum is a separate local review document, not a modification to the R2 archive.
