# Live suite 20261204-fix

| Case | Fault | Expected | Said (confidence) | Detect s | Investigate s | Detected | Diagnosis | Fix | Pass |
|---|---|---|---|---|---|---|---|---|---|
| F5 | productCatalogFailure on | product-catalog | checkout (high) | - | 87 | **no** | **no** | yes | FAIL |
| F9 | productCatalogLockContention on | product-catalog | astronomy-db (low) | 67 | 64 | yes | **no** | yes | FAIL |
| F13 | imageSlowLoad 5sec | frontend-proxy / image-provider | frontend-proxy (low) | 99 | 58 | yes | yes | yes | PASS |

Passed 1 / 3.
Faults detected 2 / 3, median 99 s, max 99 s.
Correct service named 1 / 3; correct fix decision 3 / 3.
No-fault runs without a false alarm 0 / 0.

## Confidence vs correctness (faults that were investigated)

| Confidence | Runs | Correct service | Share correct |
|---|---|---|---|
| high | 1 | 0 | 0% |
| low | 2 | 1 | 50% |

Confident (high) and wrong: F5.
