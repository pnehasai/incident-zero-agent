# Incident Response Report: SIM-cpu-hog-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:03:15.970246+00:00`  
**Observation Window**: `2026-12-02T16:00:15.970246+00:00` to `2026-12-02T16:03:15.970246+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: CPU of ad is 390% of a core (its 30-min average 6%); p95 latency of ad is 1.5 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:03:20.007597+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:03:20.007617+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:03:26.997777+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:03:27.053261+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-52b7e42a] |
| 2026-12-02T16:03:27.083566+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-ef89b0f8] |
| 2026-12-02T16:03:27.093297+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-13357290] |
| 2026-12-02T16:03:29.327524+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:03:29.338812+00:00 | `INVESTIGATING` | search_traces({'service': 'ad', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-2f8ff0fd] |
| 2026-12-02T16:03:29.362745+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> empty [ev-search_traces-e8f8c71f] |
| 2026-12-02T16:03:29.368882+00:00 | `INVESTIGATING` | query_logs({'service': 'ad', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-850428b9] |
| 2026-12-02T16:03:58.652871+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:03:58.723398+00:00 | `INVESTIGATING` | service_health({'service': 'ad', 'window_minutes': 3}) -> ok [ev-service_health-5e31bb91] |
| 2026-12-02T16:04:30.778937+00:00 | `DIAGNOSED` | Diagnosis validated: ad (confidence high) |
| 2026-12-02T16:04:30.779905+00:00 | `ACTION_PROPOSED` | Proposed restart_service on ad: The ad container is experiencing high CPU usage (390%) and slow response times, indicating a hung or CPU-starved process. (awaiting human approval; not executed) |
| 2026-12-02T16:04:30.779976+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 7 tool calls, 70.8s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-52b7e42a` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["ad: p95 up 7 -> 1500 ms", "frontend: p95 up 130 -> 420 ms"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-overview-52b7e42a.json`) |
| `ev-resource_overview-ef89b0f8` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | ad: cpu 390% is 65.0x its prior-window average (6.0%), cpu 390% is 65.0x the fleet median (6.0%) (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-resource_overview-ef89b0f8.json`) |
| `ev-log_overview-13357290` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:00:27' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:30:27' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-log_overview-13357290.json`) |
| `ev-search_traces-2f8ff0fd` | `jaeger` | `ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:00:29Z", "query.start_time_max": "2026-12-02T16:03:29Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:00:29Z", "query.start_time_max": "2026-12-02T16:03:29Z"}` | {"traces_scanned": 9, "error_origin_counts": {}, "latency_origin_counts": {"ad": 6}, "edges": {"frontend-proxy -> frontend": 9, "frontend -> ad": 9}, "patter... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-search_traces-2f8ff0fd.json`) |
| `ev-search_traces-e8f8c71f` | `jaeger` | `frontend` | `empty` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:00:29Z", "query.start_time_max": "2026-12-02T16:03:29Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:00:29Z", "query.start_time_max": "2026-12-02T16:03:29Z"}` | {"traces_scanned": 20, "edges": {"frontend-proxy -> frontend": 20, "frontend -> product-catalog": 3, "frontend -> cart": 3, "frontend -> checkout": 9, "check... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-search_traces-e8f8c71f.json`) |
| `ev-query_logs-850428b9` | `opensearch` | `ad` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'ad' and `@timestamp` >= '2026-12-02 16:00:29' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-query_logs-850428b9.json`) |
| `ev-service_health-5e31bb91` | `derived` | `ad` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 1.5, "error_rate": 0.0, "p95_latency_ms": 1500.0, "container_cpu": 390.0, "container_memory": [{"__name__": "container_memory_usage... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r2\evidence\ev-service_health-5e31bb91.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-52b7e42a`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-52b7e42a`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-52b7e42a`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-ef89b0f8`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-ef89b0f8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-ef89b0f8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-2f8ff0fd`: <http://localhost:8080/jaeger/ui/trace/5996142c56f65805bce230189d1e0e6f>
- `ev-search_traces-2f8ff0fd`: <http://localhost:8080/jaeger/ui/trace/f5e14ab18910dd8eb884776e1acd2f6e>
- `ev-search_traces-2f8ff0fd`: <http://localhost:8080/jaeger/ui/trace/52d9594f77446a482b8ef2cc2184e35b>
- `ev-search_traces-e8f8c71f`: <http://localhost:8080/jaeger/ui/search?service=frontend>

## 4. Diagnosis
- **Suspected Component**: `ad`
- **Suspected Root Cause**: CPU usage spiked to 390% of a core (65.0x baseline) and p95 latency increased from 7 ms to 1500 ms, causing downstream slowness in frontend calls.
- **Confidence**: `high`
- **Uncertainty / Notes**: The exact code path or query causing the CPU spike inside ad cannot be determined from metrics and traces alone.
- **Supporting Evidence**: `ev-overview-52b7e42a`, `ev-resource_overview-ef89b0f8`, `ev-search_traces-2f8ff0fd`, `ev-service_health-5e31bb91`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: load-generator - request to agent failed: connection refused (long-running baseline log)
- **Next Step**: Check application logs or profiling for ad service to understand the cause of the CPU spike.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `ad`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: The ad container is experiencing high CPU usage (390%) and slow response times, indicating a hung or CPU-starved process. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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