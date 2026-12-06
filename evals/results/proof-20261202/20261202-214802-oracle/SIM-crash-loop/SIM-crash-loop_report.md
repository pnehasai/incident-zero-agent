# Incident Response Report: SIM-crash-loop

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:04.454821+00:00`  
**Observation Window**: `2026-12-02T16:15:04.454821+00:00` to `2026-12-02T16:18:04.454821+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of frontend is 6.0% (its 30-min baseline 0.4%); p95 latency of frontend is 1.3 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 5.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 1.4 s (its 30-min baseline 0.2 s); error rate of recommendation is 30.0% (its 30-min baseline 0.0%); p95 latency of recommendation is 1.6 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:04.458858+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:04.458874+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:04.468944+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:04.542473+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-49c543f9] |
| 2026-12-02T16:18:04.580620+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-7685dd0c] |
| 2026-12-02T16:18:04.605530+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-9ce701e3] |
| 2026-12-02T16:18:04.638682+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:04.666641+00:00 | `INVESTIGATING` | search_traces({'service': 'recommendation', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-e5b90426] |
| 2026-12-02T16:18:04.747685+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-2b1d349a] |
| 2026-12-02T16:18:04.757542+00:00 | `INVESTIGATING` | query_logs({'service': 'recommendation', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-1558e71b] |
| 2026-12-02T16:18:04.826307+00:00 | `INVESTIGATING` | service_health({'service': 'recommendation', 'window_minutes': 3}) -> ok [ev-service_health-6abc45a0] |
| 2026-12-02T16:18:04.848563+00:00 | `DIAGNOSED` | Diagnosis validated: recommendation (confidence high) |
| 2026-12-02T16:18:04.849395+00:00 | `ACTION_PROPOSED` | Proposed restart_service on recommendation: process-level fault: resources: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit; memory 88% of limit, up from 50% in the prio (awaiting human approval; not executed) |
| 2026-12-02T16:18:04.849452+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-49c543f9` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["recommendation: error_rate up 0.000 -> 0.300; p95 up 25 -> 1600 ms; traffic down 1.50 -> 0.60 req/s", "frontend: error_rate ... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-overview-49c543f9.json`) |
| `ev-resource_overview-7685dd0c` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | recommendation: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit, memory 88% of limit, up f... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-resource_overview-7685dd0c.json`) |
| `ev-log_overview-9ce701e3` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:04' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:04' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "failed to get recommendations: rpc error: code = Unavailable", "count_now": 12, "co... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-log_overview-9ce701e3.json`) |
| `ev-search_traces-e5b90426` | `jaeger` | `recommendation` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:04Z", "query.start_time_max": "2026-12-02T16:18:04Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "recommendation", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:04Z", "query.start_time_max": "2026-12-02T16:18:04Z"}` | {"traces_scanned": 6, "error_origin_counts": {}, "latency_origin_counts": {"recommendation (unexplained)": 3}, "edges": {"frontend-proxy -> frontend": 6, "fr... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-search_traces-e5b90426.json`) |
| `ev-search_traces-2b1d349a` | `jaeger` | `frontend` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:04Z", "query.start_time_max": "2026-12-02T16:18:04Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:04Z", "query.start_time_max": "2026-12-02T16:18:04Z"}` | calls_with_no_response_from: {"recommendation": 5} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-search_traces-2b1d349a.json`) |
| `ev-query_logs-1558e71b` | `opensearch` | `recommendation` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'recommendation' and `@timestamp` >= '2026-12-02 16:15:04' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-query_logs-1558e71b.json`) |
| `ev-service_health-6abc45a0` | `derived` | `recommendation` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.3, "p95_latency_ms": 1600.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-crash-loop\evidence\ev-service_health-6abc45a0.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-49c543f9`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-49c543f9`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-49c543f9`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-7685dd0c`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-7685dd0c`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-7685dd0c`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-e5b90426`: <http://localhost:8080/jaeger/ui/trace/a652abc3ea182f843a866b0dd2422bfe>
- `ev-search_traces-e5b90426`: <http://localhost:8080/jaeger/ui/trace/f14f34d48cce9f3f1d91893269321b43>
- `ev-search_traces-e5b90426`: <http://localhost:8080/jaeger/ui/trace/5edf716c4eef827b12a7f70448c293c9>
- `ev-search_traces-2b1d349a`: <http://localhost:8080/jaeger/ui/trace/2139eea57c76255351f8e23f91bb7c80>
- `ev-search_traces-2b1d349a`: <http://localhost:8080/jaeger/ui/trace/feb616d475f9bb3a3856aacf586bc9a0>
- `ev-search_traces-2b1d349a`: <http://localhost:8080/jaeger/ui/trace/44df41c1cbfcbe435f157b01ddf5026d>

## 4. Diagnosis
- **Suspected Component**: `recommendation`
- **Suspected Root Cause**: resources: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit; memory 88% of limit, up from 50% in the prio; failing spans originate here in 5 trace(s) (searched from frontend); 5 call(s) to it got no response (searched from frontend)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-49c543f9`, `ev-resource_overview-7685dd0c`, `ev-search_traces-2b1d349a`, `ev-search_traces-e5b90426`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect recommendation

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `recommendation`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: process-level fault: resources: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit; memory 88% of limit, up from 50% in the prio | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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