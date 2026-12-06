# Live suite 20261202

| Case | Fault | Expected | Said (confidence) | Detect s | Investigate s | Detected | Diagnosis | Fix | Pass |
|---|---|---|---|---|---|---|---|---|---|
| S1 | recommendation | recommendation | recommendation (high) | 96 | 84 | yes | yes | yes | PASS |
| S2 | cart | cart | cart (high) | 106 | 52 | yes | yes | yes | PASS |
| N1 | none | no alert | payment (low) | 159 | 61 | **no** | **no** | **no** | FAIL |
| S3 | product-catalog | product-catalog | product-catalog (high) | 49 | 50 | yes | yes | yes | PASS |
| S4 | payment | payment | payment (high) | 81 | 125 | yes | yes | yes | PASS |
| S5 | currency | currency | currency (high) | 80 | 47 | yes | yes | yes | PASS |
| N2 | none | no alert | - (-) | - | 0 | yes | yes | yes | PASS |

Passed 6 / 7.
Faults detected 5 / 5, median 81 s, max 106 s.
Correct service named 5 / 5; correct fix decision 5 / 5.
No-fault runs without a false alarm 1 / 2.

## Confidence vs correctness (faults that were investigated)

| Confidence | Runs | Correct service | Share correct |
|---|---|---|---|
| high | 5 | 5 | 100% |

Confident (high) and wrong: none.
