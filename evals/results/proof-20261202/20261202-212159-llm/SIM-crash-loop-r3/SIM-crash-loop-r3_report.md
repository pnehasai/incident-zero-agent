# Incident Response Report: SIM-crash-loop-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:09:44.327352+00:00`  
**Observation Window**: `2026-12-02T16:06:44.327352+00:00` to `2026-12-02T16:09:44.327352+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of frontend is 6.0% (its 30-min baseline 0.4%); p95 latency of frontend is 1.3 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 5.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 1.4 s (its 30-min baseline 0.2 s); error rate of recommendation is 30.0% (its 30-min baseline 0.0%); p95 latency of recommendation is 1.6 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:09:47.979097+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:09:47.979122+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:09:54.680838+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:09:54.726085+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-e2d8e0fd] |
| 2026-12-02T16:09:54.753880+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-59840ca9] |
| 2026-12-02T16:09:54.768237+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-c08dc91f] |
| 2026-12-02T16:09:57.963929+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:09:57.975062+00:00 | `INVESTIGATING` | query_logs({'service': 'recommendation', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-d877fa9f] |
| 2026-12-02T16:09:57.996145+00:00 | `INVESTIGATING` | search_traces({'service': 'recommendation', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-040e6716] |
| 2026-12-02T16:10:02.904223+00:00 | `DIAGNOSED` | Diagnosis validated: recommendation (confidence high) |
| 2026-12-02T16:10:02.905427+00:00 | `ACTION_PROPOSED` | Proposed restart_service on recommendation: Restarting the crash-looping recommendation service to temporarily recover while investigating memory usage. (awaiting human approval; not executed) |
| 2026-12-02T16:10:02.906151+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 5 tool calls, 14.9s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-e2d8e0fd` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["recommendation: error_rate up 0.000 -> 0.300; p95 up 25 -> 1600 ms; traffic down 1.50 -> 0.60 req/s", "frontend: error_rate ... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r3\evidence\ev-overview-e2d8e0fd.json`) |
| `ev-resource_overview-59840ca9` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | recommendation: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit, memory 88% of limit, up f... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r3\evidence\ev-resource_overview-59840ca9.json`) |
| `ev-log_overview-c08dc91f` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:06:54' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:36:54' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "failed to get recommendations: rpc error: code = Unavailable", "count_now": 12, "co... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r3\evidence\ev-log_overview-c08dc91f.json`) |
| `ev-query_logs-d877fa9f` | `opensearch` | `recommendation` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'recommendation' and `@timestamp` >= '2026-12-02 16:04:57' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r3\evidence\ev-query_logs-d877fa9f.json`) |
| `ev-search_traces-040e6716` | `jaeger` | `recommendation` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:04:57Z", "query.start_time_max": "2026-12-02T16:09:57Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:04:57Z", "query.start_time_max": "2026-12-02T16:09:57Z"}` | {"traces_scanned": 6, "error_origin_counts": {}, "latency_origin_counts": {"recommendation (unexplained)": 3}, "edges": {"frontend-proxy -> frontend": 6, "fr... (`evals\results\proof-20261202\20261202-212159-llm\SIM-crash-loop-r3\evidence\ev-search_traces-040e6716.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-e2d8e0fd`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-e2d8e0fd`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-e2d8e0fd`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-59840ca9`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-59840ca9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-59840ca9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-040e6716`: <http://localhost:8080/jaeger/ui/trace/126537693a77ef830c08259429af0299>
- `ev-search_traces-040e6716`: <http://localhost:8080/jaeger/ui/trace/d571451a646eb5ec2b25ed8e5b22b745>
- `ev-search_traces-040e6716`: <http://localhost:8080/jaeger/ui/trace/cd29866d6b6a92cc0df6bd6bf961dc4f>

## 4. Diagnosis
- **Suspected Component**: `recommendation`
- **Suspected Root Cause**: recommendation container is in a crash loop (4 restarts in the last 30 minutes, uptime 95s) with memory at 88% and rising by 20 MB/min, causing 30.0% error rate and 1600ms p95 latency, and triggering rpc errors upstream in frontend.
- **Confidence**: `high`
- **Uncertainty / Notes**: Telemetry cannot determine why recommendation memory grew rapidly leading to the crash loop.
- **Supporting Evidence**: `ev-overview-e2d8e0fd`, `ev-resource_overview-59840ca9`, `ev-search_traces-040e6716`, `ev-log_overview-c08dc91f`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: Check application memory leak or increase memory limit for the recommendation container.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `recommendation`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: Restarting the crash-looping recommendation service to temporarily recover while investigating memory usage. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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