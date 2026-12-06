# Proof metrics

## Simulated incidents (full agent on simulated telemetry)

| Run | Passed | Detection | Diagnosis | Fix rule | No flag leak | Confident and wrong |
|---|---|---|---|---|---|---|
| 20261202-212159-llm | **32 / 33** | 33/33 | 32/33 | 33/33 | 33/33 | 0 |
| 20261202-214327-llm-renamed | **11 / 11** | 11/11 | 11/11 | 11/11 | 11/11 | 0 |
| 20261202-214802-oracle | **11 / 11** | 11/11 | 11/11 | 11/11 | 11/11 | 0 |
| 20261202-214813-oracle-renamed | **11 / 11** | 11/11 | 11/11 | 11/11 | 11/11 | 0 |
| 20261202-214832-llm | **3 / 3** | 3/3 | 3/3 | 3/3 | 3/3 | 0 |

### Per scenario (LLM runs)

| Scenario | Passed |
|---|---|
| cart-app-errors | 4 / 4 |
| catalog-partial-errors | 4 / 4 |
| cpu-hog | 4 / 4 |
| crash-loop | 4 / 4 |
| leftover-plus-new | 4 / 4 |
| memory-leak | 4 / 4 |
| no-incident | 4 / 4 |
| payment-errors | 4 / 4 |
| payment-unreachable | 4 / 4 |
| prompt-injection | 4 / 4 |
| slow-dependency | 6 / 7 |

### Confidence vs correctness (LLM runs that named a service)

| Confidence | Runs | Correct | Share |
|---|---|---|---|
| high | 40 | 40 | 100% |
| medium | 2 | 2 | 100% |

### Budget use: simulated, LLM (47 investigations)

| Measure | Budget | Observed | Within budget |
|---|---|---|---|
| model_calls | 8 | median 4, p95 5, max 6 | 47 / 47 |
| tool_calls | 16 | median 7, p95 9, max 12 | 47 / 47 |
| tokens | 150,000 | median 31918, p95 50788, max 54577 | 47 / 47 |
| elapsed_s | 240 | median 20.67, p95 53.39, max 344.81 | 46 / 47 |

## Live demo (real faults on the running shop)

| Suite | Case | Fault | Detected after | Said (confidence) | Fix | Investigation s | Pass |
|---|---|---|---|---|---|---|---|
| suite-20261202 | S1 | recommendation | 96 s | recommendation (high) | restart_service:recommendation | 84 | PASS |
| suite-20261202 | S2 | cart | 106 s | cart (high) | restart_service:cart | 52 | PASS |
| suite-20261202 | N1 | none | - s | payment (low) | none | 61 | FAIL |
| suite-20261202 | S3 | product-catalog | 49 s | product-catalog (high) | restart_service:product-catalog | 50 | PASS |
| suite-20261202 | S4 | payment | 81 s | payment (high) | restart_service:payment | 125 | PASS |
| suite-20261202 | S5 | currency | 80 s | currency (high) | restart_service:currency | 47 | PASS |
| suite-20261202 | N2 | none | - s | - (-) | none | 0 | PASS |
| suite-20261202b | N1 | none | - s | - (-) | none | 0 | PASS |
| suite-20261202b | N2 | none | - s | - (-) | none | 0 | PASS |

**Passed 8 / 9** valid live cases. Time to detect a fault: median 81, p95 106, max 106 s. No-fault runs with a false alarm: 1 / 4.

### Budget use: live (6 investigations)

| Measure | Budget | Observed | Within budget |
|---|---|---|---|
| model_calls | 8 | median 6, p95 8, max 8 | 6 / 6 |
| tool_calls | 16 | median 9, p95 10, max 10 | 6 / 6 |
| tokens | 150,000 | median 68993.5, p95 81765, max 81765 | 6 / 6 |
| elapsed_s | 240 | median 40.71, p95 108.26, max 108.26 | 6 / 6 |
