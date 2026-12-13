# R1 static validation and review

| Module | Check | Result |
| --- | --- | --- |
| M14 | 10 canonical files | PASS |
| M14 | function IDs match initial | PASS |
| M14 | page IDs match initial | PASS |
| M14 | unique field IDs | PASS |
| M14 | one output per function | PASS |
| M14 | all function pages exist | PASS |
| M14 | unique rules/tests | PASS |
| M14 | UI pages match count | PASS |
| M14 | action field map valid | PASS |
| M14 | no RFID table in M16 | PASS |
| M14 | all decisions present in Step06 & Step10 | PASS |
| M15 | 10 canonical files | PASS |
| M15 | function IDs match initial | PASS |
| M15 | page IDs match initial | PASS |
| M15 | unique field IDs | PASS |
| M15 | one output per function | PASS |
| M15 | all function pages exist | PASS |
| M15 | unique rules/tests | PASS |
| M15 | UI pages match count | PASS |
| M15 | action field map valid | PASS |
| M15 | no RFID table in M16 | PASS |
| M15 | all decisions present in Step06 & Step10 | PASS |
| M16 | 10 canonical files | PASS |
| M16 | function IDs match initial | PASS |
| M16 | page IDs match initial | PASS |
| M16 | unique field IDs | PASS |
| M16 | one output per function | PASS |
| M16 | all function pages exist | PASS |
| M16 | unique rules/tests | PASS |
| M16 | UI pages match count | PASS |
| M16 | action field map valid | PASS |
| M16 | no RFID table in M16 | PASS |
| M16 | all decisions present in Step06 & Step10 | PASS |
| M17 | 10 canonical files | PASS |
| M17 | function IDs match initial | PASS |
| M17 | page IDs match initial | PASS |
| M17 | unique field IDs | PASS |
| M17 | one output per function | PASS |
| M17 | all function pages exist | PASS |
| M17 | unique rules/tests | PASS |
| M17 | UI pages match count | PASS |
| M17 | action field map valid | PASS |
| M17 | no RFID table in M16 | PASS |
| M17 | all decisions present in Step06 & Step10 | PASS |
| M18 | 10 canonical files | PASS |
| M18 | function IDs match initial | PASS |
| M18 | page IDs match initial | PASS |
| M18 | unique field IDs | PASS |
| M18 | one output per function | PASS |
| M18 | all function pages exist | PASS |
| M18 | unique rules/tests | PASS |
| M18 | UI pages match count | PASS |
| M18 | action field map valid | PASS |
| M18 | no RFID table in M16 | PASS |
| M18 | all decisions present in Step06 & Step10 | PASS |
| M19 | 10 canonical files | PASS |
| M19 | function IDs match initial | PASS |
| M19 | page IDs match initial | PASS |
| M19 | unique field IDs | PASS |
| M19 | one output per function | PASS |
| M19 | all function pages exist | PASS |
| M19 | unique rules/tests | PASS |
| M19 | UI pages match count | PASS |
| M19 | action field map valid | PASS |
| M19 | no RFID table in M16 | PASS |
| M19 | all decisions present in Step06 & Step10 | PASS |


These are structural assertions actually executed during packaging; not semantic proof, runtime tests, independent review or full M06 quality parity.

## Semantic checks and residual gaps
| Concern | Review result | Residual |
| --- | --- | --- |
| M14/M15 ownership | M14 owns routine, M15 proposal only; R-01–04 specify overlap and locks | Exact physical scope and approval schema |
| M16 override | Only printable tables; no RFID or attendance | Print calibration and replacement lineage |
| M17 question lifecycle | Pin approved version and type-safe components; preserve QB-001–030 | Exact policy-version storage and renderer limits |
| M18/M19 ownership | M18 owns papers; M19 selects approved bank items only | M20 context unavailable; future contract required |
| Marks and sets | P-02/P-03/P-04 explicit Decimal/count/rounding and atomic import | Fixtures and implementation tests pending |
| M06 parity | Coverage of all ten documentation types and IDs; no claim of exact parity | Per-action field/dialog mapping, precise physical indexes, canonical event registry and independent semantic check need further depth |

