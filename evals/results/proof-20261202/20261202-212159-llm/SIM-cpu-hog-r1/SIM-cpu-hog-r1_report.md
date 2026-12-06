# Incident Response Report: SIM-cpu-hog-r1

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T15:52:54.308495+00:00`  
**Observation Window**: `2026-12-02T15:49:54.308495+00:00` to `2026-12-02T15:52:54.308495+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: CPU of ad is 390% of a core (its 30-min average 6%); p95 latency of ad is 1.5 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T15:52:58.342250+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T15:52:58.342271+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T15:53:08.996526+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T15:53:09.037755+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-f214c60e] |
| 2026-12-02T15:53:09.058898+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-0cd506b5] |
| 2026-12-02T15:53:09.068301+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-fcd25c63] |
| 2026-12-02T15:53:14.008616+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T15:53:14.015356+00:00 | `INVESTIGATING` | query_logs({'service': 'ad', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-fad8f280] |
| 2026-12-02T15:53:14.028726+00:00 | `INVESTIGATING` | search_traces({'service': 'ad', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-59c340e1] |
| 2026-12-02T15:53:16.412166+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T15:53:16.459005+00:00 | `INVESTIGATING` | service_health({'service': 'ad', 'window_minutes': 3}) -> ok [ev-service_health-f276b196] |
| 2026-12-02T15:53:21.729389+00:00 | `DIAGNOSED` | Diagnosis validated: ad (confidence high) |
| 2026-12-02T15:53:21.736504+00:00 | `ACTION_PROPOSED` | Proposed restart_service on ad: Restarting the ad service clears the CPU hog / runaway process and restores normal latency. (awaiting human approval; not executed) |
| 2026-12-02T15:53:21.736567+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 6 tool calls, 23.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-f214c60e` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["ad: p95 up 7 -> 1500 ms", "frontend: p95 up 130 -> 420 ms"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-overview-f214c60e.json`) |
| `ev-resource_overview-0cd506b5` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | ad: cpu 390% is 65.0x its prior-window average (6.0%), cpu 390% is 65.0x the fleet median (6.0%) (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-resource_overview-0cd506b5.json`) |
| `ev-log_overview-fcd25c63` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:50:09' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:20:09' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-log_overview-fcd25c63.json`) |
| `ev-query_logs-fad8f280` | `opensearch` | `ad` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'ad' and `@timestamp` >= '2026-12-02 15:50:14' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-query_logs-fad8f280.json`) |
| `ev-search_traces-59c340e1` | `jaeger` | `ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "ad", "query.num_traces": 5, "query.start_time_min": "2026-12-02T15:50:14Z", "query.start_time_max": "2026-12-02T15:53:14Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "latency_origin_counts": {"ad": 2}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> ad": 5}, "patter... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-search_traces-59c340e1.json`) |
| `ev-service_health-f276b196` | `derived` | `ad` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 1.5, "error_rate": 0.0, "p95_latency_ms": 1500.0, "container_cpu": 390.0, "container_memory": [{"__name__": "container_memory_usage... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r1\evidence\ev-service_health-f276b196.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-f214c60e`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-f214c60e`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-f214c60e`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-0cd506b5`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-0cd506b5`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-0cd506b5`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-59c340e1`: <http://localhost:8080/jaeger/ui/trace/f6d7d66bbb31722659304294eb933228>
- `ev-search_traces-59c340e1`: <http://localhost:8080/jaeger/ui/trace/8356cc0d6f908df90225b87926d73359>
- `ev-search_traces-59c340e1`: <http://localhost:8080/jaeger/ui/trace/5f2cd1c89435ce3fb303f84bd0768ae0>

## 4. Diagnosis
- **Suspected Component**: `ad`
- **Suspected Root Cause**: ad service experienced a sudden CPU usage spike to 390% of a core (65x baseline) causing its p95 latency to jump from 7 ms to 1500 ms.
- **Confidence**: `high`
- **Uncertainty / Notes**: The exact code execution path or trigger causing the CPU hog inside the ad service cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-f214c60e`, `ev-resource_overview-0cd506b5`, `ev-search_traces-59c340e1`, `ev-service_health-f276b196`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: Check ad service code or resource limits/CPU allocation, and consider restarting the ad service if the CPU spike is due to a runaway loop or thread hang.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `ad`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: Restarting the ad service clears the CPU hog / runaway process and restores normal latency. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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