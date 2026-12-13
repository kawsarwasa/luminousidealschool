# STEP 00.07 — Master Permission Matrix and Acceptance Test Specification R1

Pinned verified accepted STEP 00.06 checkpoint `c8f4aab8a6a6019d068d77af034160c45adbb32f`. Owner authorized review, not yet final acceptance. 27 module source files match accepted source blob references. Original preflight manifest verified. Review candidate includes 746 function/capability references (709 original IDs, 7 grouped M01 and 30 reconstructed M03 documentary refs); 839 canonical action/access candidates, 733 grantable permission proposals, 34 restricted/public paths, 72 internal paths. M25/M26 delegate to canonical owner; no direct grants. 19 approval workflow mappings. No actual role or permission created.

Acceptance: 79 concrete synthetic cross-module/security/DB/UI fixtures, 1678 action allow/deny specifications, 1295 primary rule parameterized obligations, 868 secondary source occurrence trace obligations. Total 3920 planned records, not distinct executed tests. 117 structural assertions passed. Source rule semantics, exact compound action/MFA classification, M01/M03 original ID reconciliation, secondary prose trace and concrete boundary input vectors require further independent verification/implementation; do not claim complete executable test coverage. See gate register. No source code or migrations touched.

## Review order
1. `02_Master_Action_Registry.csv`, `03_Function_to_Action_Matrix.csv`, `04_Grantable_Permission_Registry.csv`, `05_Non_Grantable_Access_Paths.csv`.
2. `06_Dynamic_Role_and_Scope_Matrix.csv`, `07_Approval_Authority_Matrix.csv`, `11_Master_Authorization_and_Role_Policy.md`.
3. `08_Primary_Rule_to_Test_Matrix.csv`, `09_Secondary_Rule_and_Contract_Trace.csv`, `10_Acceptance_Test_Specification.csv`, `12_Acceptance_Strategy_and_Gates.md`.
4. `13_Validation_Report.json`, `14_Module_Summary.csv`, manifest.

Approval gate: explicit owner acceptance of logical permission proposals and fixture obligations, with carry-forward gates accepted. Documentation-only push after acceptance, STEP 00.07 closure then Phase 00 final acceptance. Separate Phase 01 coding authorization required. Do not push this draft or implement any code.

## Preserved source test register
`17_Original_Acceptance_Test_Source_Register.csv` contains 2090 source occurrences, 1984 module-qualified test IDs, including 1383 verbatim source rows and 707 remote ID/line pointers for M04–M06. Duplicate source mentions are not separate tests; original sources always control. 382 primary rule rows have explicit source-test references by exact ID. This is separate from the 3,920 planned records; overlapping source cases must not be added as unique coverage. Test families not captured by numbered rows and prose remain source requirements. `18_Original_Test_Source_Verification.csv` preserves exact source blob identities.
