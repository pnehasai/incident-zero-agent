# Incident Response Report: SIM-memory-leak-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:12:15.077392+00:00`  
**Observation Window**: `2026-12-02T16:09:15.077392+00:00` to `2026-12-02T16:12:15.077392+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 1.7 s (its 30-min baseline 0.3 s); p95 latency of email is 1.4 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:12:19.124003+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:12:19.124041+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:12:41.087469+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:12:41.124643+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-0e316afa] |
| 2026-12-02T16:12:41.144879+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-0c29d5c7] |
| 2026-12-02T16:12:41.152437+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-18f8542f] |
| 2026-12-02T16:12:42.827173+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:12:42.850196+00:00 | `INVESTIGATING` | search_traces({'service': 'email', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-5f528286] |
| 2026-12-02T16:12:42.883098+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-53854724] |
| 2026-12-02T16:12:45.099648+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:12:45.107466+00:00 | `INVESTIGATING` | query_logs({'service': 'email', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-6a213505] |
| 2026-12-02T16:12:46.827762+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:12:46.882157+00:00 | `INVESTIGATING` | service_health({'service': 'email', 'window_minutes': 3}) -> ok [ev-service_health-237024c7] |
| 2026-12-02T16:12:52.800379+00:00 | `DIAGNOSED` | Diagnosis validated: email (confidence high) |
| 2026-12-02T16:12:52.801410+00:00 | `ACTION_PROPOSED` | Proposed restart_service on email: email container is experiencing rapid memory growth (93% of limit, up 25% over the window) causing high latency. (awaiting human approval; not executed) |
| 2026-12-02T16:12:52.801475+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 7 tool calls, 33.7s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-0e316afa` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["email: p95 up 45 -> 1400 ms", "checkout: p95 up 320 -> 1700 ms"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-overview-0e316afa.json`) |
| `ev-resource_overview-0c29d5c7` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | email: memory 93% of limit, up from 62% in the prior window (prior peak 66%), memory grew 25% over the window (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-resource_overview-0c29d5c7.json`) |
| `ev-log_overview-18f8542f` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:09:41' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:39:41' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-log_overview-18f8542f.json`) |
| `ev-search_traces-5f528286` | `jaeger` | `email` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "email", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:09:42Z", "query.start_time_max": "2026-12-02T16:12:42Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "latency_origin_counts": {"email": 2}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> checkout": 5,... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-search_traces-5f528286.json`) |
| `ev-search_traces-53854724` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:09:42Z", "query.start_time_max": "2026-12-02T16:12:42Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> checkout": 5, "checkout -> payment": 3, "checkout ->... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-search_traces-53854724.json`) |
| `ev-query_logs-6a213505` | `opensearch` | `email` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'email' and `@timestamp` >= '2026-12-02 16:09:45' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-query_logs-6a213505.json`) |
| `ev-service_health-237024c7` | `derived` | `email` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.0, "p95_latency_ms": 1400.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-212159-llm\SIM-memory-leak-r3\evidence\ev-service_health-237024c7.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-0e316afa`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-0e316afa`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-0e316afa`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-0c29d5c7`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-0c29d5c7`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-0c29d5c7`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-5f528286`: <http://localhost:8080/jaeger/ui/trace/229b726244807477fd311410711c8338>
- `ev-search_traces-5f528286`: <http://localhost:8080/jaeger/ui/trace/20d96584768c3cb2f4ee746730841584>
- `ev-search_traces-5f528286`: <http://localhost:8080/jaeger/ui/trace/022b1010d3b21ab121f925902d238ae2>
- `ev-search_traces-53854724`: <http://localhost:8080/jaeger/ui/trace/89229532283e169900685818c68b79cd>
- `ev-search_traces-53854724`: <http://localhost:8080/jaeger/ui/trace/6b37fe5cf86151800432fbc2bfaeb247>
- `ev-search_traces-53854724`: <http://localhost:8080/jaeger/ui/trace/fece1075decf61c06439976c187f5819>

## 4. Diagnosis
- **Suspected Component**: `email`
- **Suspected Root Cause**: email service memory usage increased rapidly to 93% of limit (growing 25% in the window), driving up p95 latency from 45 ms to 1400 ms and cascading slow response times to checkout.
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact root cause of the memory growth (e.g. payload size, heap accumulation) cannot be determined from metrics alone.
- **Supporting Evidence**: `ev-overview-0e316afa`, `ev-resource_overview-0c29d5c7`, `ev-search_traces-5f528286`, `ev-service_health-237024c7`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - p95 latency up 320 -> 1700 ms due to downstream calls to email
- **Next Step**: Check email service memory allocation, garbage collection, and potential memory leaks.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `email`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: email container is experiencing rapid memory growth (93% of limit, up 25% over the window) causing high latency. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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