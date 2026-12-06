# Incident Response Report: SIM-crash-loop-r1

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T15:53:21.821745+00:00`  
**Observation Window**: `2026-12-02T15:50:21.821745+00:00` to `2026-12-02T15:53:21.821745+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of frontend is 6.0% (its 30-min baseline 0.4%); p95 latency of frontend is 1.3 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 5.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 1.4 s (its 30-min baseline 0.2 s); error rate of recommendation is 30.0% (its 30-min baseline 0.0%); p95 latency of recommendation is 1.6 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T15:53:25.034145+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T15:53:25.034167+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T15:53:32.755901+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T15:53:32.802646+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-58cc0513] |
| 2026-12-02T15:53:32.829288+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-eb4aaf7d] |
| 2026-12-02T15:53:32.915655+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-51ce03bb] |
| 2026-12-02T15:53:33.937708+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T15:53:33.967371+00:00 | `INVESTIGATING` | search_traces({'service': 'recommendation', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-2768ffe0] |
| 2026-12-02T15:53:36.220217+00:00 | `DIAGNOSED` | Diagnosis validated: recommendation (confidence high) |
| 2026-12-02T15:53:36.221084+00:00 | `ACTION_PROPOSED` | Proposed restart_service on recommendation: The recommendation service is in a crash loop with rapidly growing memory usage. (awaiting human approval; not executed) |
| 2026-12-02T15:53:36.221140+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 4 tool calls, 11.2s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-58cc0513` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["recommendation: error_rate up 0.000 -> 0.300; p95 up 25 -> 1600 ms; traffic down 1.50 -> 0.60 req/s", "frontend: error_rate ... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r1\evidence\ev-overview-58cc0513.json`) |
| `ev-resource_overview-eb4aaf7d` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | recommendation: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit, memory 88% of limit, up f... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r1\evidence\ev-resource_overview-eb4aaf7d.json`) |
| `ev-log_overview-51ce03bb` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:50:32' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:20:32' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "failed to get recommendations: rpc error: code = Unavailable", "count_now": 12, "co... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r1\evidence\ev-log_overview-51ce03bb.json`) |
| `ev-search_traces-2768ffe0` | `jaeger` | `recommendation` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 10, "query.start_time_min": "2026-12-02T15:48:33Z", "query.start_time_max": "2026-12-02T15:53:33Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 20, "query.start_time_min": "2026-12-02T15:48:33Z", "query.start_time_max": "2026-12-02T15:53:33Z"}` | {"traces_scanned": 6, "error_origin_counts": {}, "latency_origin_counts": {"recommendation (unexplained)": 3}, "edges": {"frontend-proxy -> frontend": 6, "fr... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r1\evidence\ev-search_traces-2768ffe0.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-58cc0513`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-58cc0513`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-58cc0513`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-eb4aaf7d`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-eb4aaf7d`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-eb4aaf7d`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-2768ffe0`: <http://localhost:8080/jaeger/ui/trace/84c4e298068cc1f7be92fbf522a4ae60>
- `ev-search_traces-2768ffe0`: <http://localhost:8080/jaeger/ui/trace/6d97186d2c0a9dd22a77194ef34dd0f0>
- `ev-search_traces-2768ffe0`: <http://localhost:8080/jaeger/ui/trace/24e641dbbc62e1f872f76f92406a368c>

## 4. Diagnosis
- **Suspected Component**: `recommendation`
- **Suspected Root Cause**: recommendation container is in a crash loop (4 restarts in the last 30 min, uptime 95s) with memory at 88% and rising rapidly (20 MB/min, 40% growth), causing a spike in error rate to 30.0% and p95 latency to 1600 ms, leading to upstream errors in frontend ('rpc error: code = Unavailable').
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact memory limit or internal code/data allocation causing the rapid memory growth and crash loop cannot be determined from telemetry.
- **Supporting Evidence**: `ev-overview-58cc0513`, `ev-resource_overview-eb4aaf7d`, `ev-search_traces-2768ffe0`, `ev-log_overview-51ce03bb`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: Inspect recommendation application logs, memory usage profile, and container resource limits.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `recommendation`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: The recommendation service is in a crash loop with rapidly growing memory usage. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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