# Live suite 20261203

| Case | Fault | Expected | Said (confidence) | Detect s | Investigate s | Detected | Diagnosis | Fix | Pass |
|---|---|---|---|---|---|---|---|---|---|
| S1 | recommendation | recommendation | recommendation (high) | 93 | 43 | yes | yes | yes | PASS |
| F1 | paymentFailure 50% | payment | payment (high) | 175 | 28 | yes | yes | yes | PASS |
| S2 | cart | cart | cart (high) | 80 | 31 | yes | yes | yes | PASS |
| F2 | adHighCpu on | ad | ad (high) | 63 | 54 | yes | yes | yes | PASS |
| N1 | none | no alert | - (-) | - | 0 | yes | yes | yes | PASS |
| S3 | product-catalog | product-catalog | product-catalog (high) | 48 | 45 | yes | yes | yes | PASS |
| F3 | cartFailure 50% | cart | cart (high) | 386 | 60 | yes | yes | yes | PASS |
| F4 | paymentUnreachable on | checkout / payment | cart (medium) | - | 61 | **no** | **no** | yes | FAIL |
| S4 | payment | payment | payment (high) | 63 | 66 | yes | yes | yes | PASS |
| F5 | productCatalogFailure on | product-catalog | checkout (high) | - | 172 | **no** | **no** | yes | INVALID (clock gap 17:29-18:33) |
| F6 | recommendationCacheFailure on | recommendation | recommendation (high) | 250 | 71 | yes | yes | yes | PASS |
| F7 | adFailure on | ad | ad (high) | - | 48 | **no** | yes | yes | FAIL |
| S5 | currency | currency | currency (high) | 94 | 37 | yes | yes | yes | PASS |
| F8 | emailMemoryLeak 100x | email | email (low) | 553 | 72 | yes | yes | yes | PASS |
| F9 | productCatalogLockContention on | product-catalog | - (-) | 80 | 231 | yes | **no** | yes | FAIL |
| F11 | adManualGc on | ad | ad (high) | 83 | 50 | yes | yes | yes | PASS |
| F12 | intlShippingSlowdown 5sec | shipping | - (-) | - | 55 | **no** | **no** | yes | FAIL |
| F13 | imageSlowLoad 5sec | frontend-proxy / image-provider | email (high) | 99 | 71 | yes | **no** | yes | FAIL |
| F15 | loadGeneratorFloodHomepage on | frontend / frontend-proxy / load-generator | load-generator (low) | 180 | 78 | yes | yes | yes | PASS |
| N2 | none | no alert | - (-) | - | 0 | yes | yes | yes | PASS |

Not counted (invalid, re-run by resuming the same --run): F5.

Passed 14 / 19.
Faults detected 14 / 17, median 94 s, max 553 s.
Correct service named 13 / 17; correct fix decision 17 / 17.
No-fault runs without a false alarm 2 / 2.

## Confidence vs correctness (faults that were investigated)

| Confidence | Runs | Correct service | Share correct |
|---|---|---|---|
| high | 12 | 11 | 92% |
| medium | 1 | 0 | 0% |
| low | 2 | 2 | 100% |
| none | 2 | 0 | 0% |

Confident (high) and wrong: F13.
