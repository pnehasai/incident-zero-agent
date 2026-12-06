# Incident Response Report: SIM-memory-leak-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:07:17.036110+00:00`  
**Observation Window**: `2026-12-02T16:04:17.036110+00:00` to `2026-12-02T16:07:17.036110+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 1.7 s (its 30-min baseline 0.3 s); p95 latency of email is 1.4 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:07:21.554212+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:07:21.554236+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:07:29.917558+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:07:29.969886+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-9604a94a] |
| 2026-12-02T16:07:29.998479+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-09164137] |
| 2026-12-02T16:07:30.012293+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-5ee96530] |
| 2026-12-02T16:07:31.244904+00:00 | `INVESTIGATING` | Model requested 4 tool call(s):  |
| 2026-12-02T16:07:31.264786+00:00 | `INVESTIGATING` | search_traces({'service': 'email', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-09ccd5e1] |
| 2026-12-02T16:07:31.281662+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-adea5573] |
| 2026-12-02T16:07:31.293659+00:00 | `INVESTIGATING` | query_logs({'service': 'email', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-89106acb] |
| 2026-12-02T16:07:31.316104+00:00 | `INVESTIGATING` | query_logs({'service': 'checkout', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-c2f375d1] |
| 2026-12-02T16:07:35.254390+00:00 | `DIAGNOSED` | Diagnosis validated: email (confidence high) |
| 2026-12-02T16:07:35.255085+00:00 | `ACTION_PROPOSED` | Proposed restart_service on email: Restarting email will clear the memory leak and restore normal latency. (awaiting human approval; not executed) |
| 2026-12-02T16:07:35.255149+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 13.7s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-9604a94a` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["email: p95 up 45 -> 1400 ms", "checkout: p95 up 320 -> 1700 ms"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-overview-9604a94a.json`) |
| `ev-resource_overview-09164137` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | email: memory 93% of limit, up from 62% in the prior window (prior peak 66%), memory grew 25% over the window (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-resource_overview-09164137.json`) |
| `ev-log_overview-5ee96530` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:04:30' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:34:30' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-log_overview-5ee96530.json`) |
| `ev-search_traces-09ccd5e1` | `jaeger` | `email` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "email", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:04:31Z", "query.start_time_max": "2026-12-02T16:07:31Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "latency_origin_counts": {"email": 2}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> checkout": 5,... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-search_traces-09ccd5e1.json`) |
| `ev-search_traces-adea5573` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:04:31Z", "query.start_time_max": "2026-12-02T16:07:31Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> checkout": 5, "checkout -> payment": 3, "checkout ->... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-search_traces-adea5573.json`) |
| `ev-query_logs-89106acb` | `opensearch` | `email` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'email' and `@timestamp` >= '2026-12-02 16:04:31' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-query_logs-89106acb.json`) |
| `ev-query_logs-c2f375d1` | `opensearch` | `checkout` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'checkout' and `@timestamp` >= '2026-12-02 16:04:31' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r2\evidence\ev-query_logs-c2f375d1.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-9604a94a`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9604a94a`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9604a94a`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-09164137`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-09164137`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-09164137`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-09ccd5e1`: <http://localhost:8080/jaeger/ui/trace/2c50a570aa129be178369a7dafdc4f97>
- `ev-search_traces-09ccd5e1`: <http://localhost:8080/jaeger/ui/trace/ea992c1e9b7bec1bdcc262c96b3b63cd>
- `ev-search_traces-09ccd5e1`: <http://localhost:8080/jaeger/ui/trace/821ee0cb312d3313a93fa0be8b745b7e>
- `ev-search_traces-adea5573`: <http://localhost:8080/jaeger/ui/trace/23a55f57f3b680aa6d30058f2c92e18a>
- `ev-search_traces-adea5573`: <http://localhost:8080/jaeger/ui/trace/f40979ee525725eb1ad6c66094c0ec49>
- `ev-search_traces-adea5573`: <http://localhost:8080/jaeger/ui/trace/54cd0890c6ea99b75cfe0dbce1284b33>

## 4. Diagnosis
- **Suspected Component**: `email`
- **Suspected Root Cause**: email container memory reached 93% of limit (+25% growth over the window) and p95 latency increased from 45 ms to 1400 ms due to memory pressure, causing upstream checkout latency to rise to 1700 ms.
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact code or allocation pattern causing the memory leak in email cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-9604a94a`, `ev-resource_overview-09164137`, `ev-search_traces-09ccd5e1`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - p95 latency up to 1700 ms due to slow calls to email
- **Next Step**: Monitor email container memory and latency after restart.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `email`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: Restarting email will clear the memory leak and restore normal latency. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
- **Expected Effect**: The container restarts and resumes reporting; faults caused by a crashed, stopped or hung process clear.
- **Verification Plan**: Compare the service's error rate, p95 latency, CPU/memory and restarts with the pre-incident baseline for 3-5 min after the restart; if they do not return to baseline, escalate.
- **Supporting Evidence**: None
- **Rollback**: none documented | Action API: -

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.