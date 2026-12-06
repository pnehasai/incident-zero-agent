# Incident Response Report: SIM-memory-leak

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:07.274900+00:00`  
**Observation Window**: `2026-12-02T16:15:07.274900+00:00` to `2026-12-02T16:18:07.274900+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 1.7 s (its 30-min baseline 0.3 s); p95 latency of email is 1.4 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:07.278341+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:07.278356+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:07.286263+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:07.370750+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-8482029b] |
| 2026-12-02T16:18:07.410625+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-5c3789f4] |
| 2026-12-02T16:18:07.448432+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-17d60cfb] |
| 2026-12-02T16:18:07.473390+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:07.516253+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-63e9ccd6] |
| 2026-12-02T16:18:07.539498+00:00 | `INVESTIGATING` | search_traces({'service': 'email', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-d6e75123] |
| 2026-12-02T16:18:07.547053+00:00 | `INVESTIGATING` | query_logs({'service': 'email', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-779a4438] |
| 2026-12-02T16:18:07.602552+00:00 | `INVESTIGATING` | service_health({'service': 'email', 'window_minutes': 3}) -> ok [ev-service_health-79092052] |
| 2026-12-02T16:18:07.618094+00:00 | `DIAGNOSED` | Diagnosis validated: email (confidence high) |
| 2026-12-02T16:18:07.619075+00:00 | `ACTION_PROPOSED` | Proposed restart_service on email: process-level fault: resources: memory 93% of limit, up from 62% in the prior window (prior peak 66%); memory grew 25% over the window (awaiting human approval; not executed) |
| 2026-12-02T16:18:07.619150+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-8482029b` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["email: p95 up 45 -> 1400 ms", "checkout: p95 up 320 -> 1700 ms"] (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-overview-8482029b.json`) |
| `ev-resource_overview-5c3789f4` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | email: memory 93% of limit, up from 62% in the prior window (prior peak 66%), memory grew 25% over the window (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-resource_overview-5c3789f4.json`) |
| `ev-log_overview-17d60cfb` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:07' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:07' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-log_overview-17d60cfb.json`) |
| `ev-search_traces-63e9ccd6` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:07Z", "query.start_time_max": "2026-12-02T16:18:07Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:07Z", "query.start_time_max": "2026-12-02T16:18:07Z"}` | {"traces_scanned": 14, "error_origin_counts": {}, "latency_origin_counts": {"email": 5}, "edges": {"frontend-proxy -> frontend": 14, "frontend -> checkout": ... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-search_traces-63e9ccd6.json`) |
| `ev-search_traces-d6e75123` | `jaeger` | `email` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "email", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:07Z", "query.start_time_max": "2026-12-02T16:18:07Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "email", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:07Z", "query.start_time_max": "2026-12-02T16:18:07Z"}` | {"traces_scanned": 8, "error_origin_counts": {}, "latency_origin_counts": {"email": 5}, "edges": {"frontend-proxy -> frontend": 8, "frontend -> checkout": 8,... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-search_traces-d6e75123.json`) |
| `ev-query_logs-779a4438` | `opensearch` | `email` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'email' and `@timestamp` >= '2026-12-02 16:15:07' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-query_logs-779a4438.json`) |
| `ev-service_health-79092052` | `derived` | `email` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.0, "p95_latency_ms": 1400.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-memory-leak\evidence\ev-service_health-79092052.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-8482029b`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-8482029b`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-8482029b`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-5c3789f4`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-5c3789f4`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-5c3789f4`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-63e9ccd6`: <http://localhost:8080/jaeger/ui/trace/8b0833626ae79126417c580875312a7d>
- `ev-search_traces-63e9ccd6`: <http://localhost:8080/jaeger/ui/trace/48b613420e46f5afe2d82b9ddf3ad5e1>
- `ev-search_traces-63e9ccd6`: <http://localhost:8080/jaeger/ui/trace/b0bc299dc510c2dbc4553432271c3b14>
- `ev-search_traces-d6e75123`: <http://localhost:8080/jaeger/ui/trace/8b0833626ae79126417c580875312a7d>
- `ev-search_traces-d6e75123`: <http://localhost:8080/jaeger/ui/trace/48b613420e46f5afe2d82b9ddf3ad5e1>
- `ev-search_traces-d6e75123`: <http://localhost:8080/jaeger/ui/trace/b0bc299dc510c2dbc4553432271c3b14>

## 4. Diagnosis
- **Suspected Component**: `email`
- **Suspected Root Cause**: resources: memory 93% of limit, up from 62% in the prior window (prior peak 66%); memory grew 25% over the window; email: p95 up 45 -> 1400 ms; email "email.Handle": p95 up 45 -> 1400 ms (now 0.300 req/s, error_rate 0.000, p95 1400 ms)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-8482029b`, `ev-resource_overview-5c3789f4`, `ev-search_traces-63e9ccd6`, `ev-search_traces-d6e75123`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect email

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `email`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: process-level fault: resources: memory 93% of limit, up from 62% in the prior window (prior peak 66%); memory grew 25% over the window | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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