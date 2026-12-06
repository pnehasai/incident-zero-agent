# Incident Response Report: SIM-payment-unreachable-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:05:11.398331+00:00`  
**Observation Window**: `2026-12-02T16:02:11.398331+00:00` to `2026-12-02T16:05:11.398331+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 50.0% (its 30-min baseline 0.0%); p95 latency of checkout is 2.1 s (its 30-min baseline 0.3 s); error rate of frontend is 3.0% (its 30-min baseline 0.4%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:05:15.073877+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:05:15.073898+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:05:23.551651+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:05:23.607416+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-fe8ca15c] |
| 2026-12-02T16:05:23.638653+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-0940291d] |
| 2026-12-02T16:05:23.666560+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-4e90dd7f] |
| 2026-12-02T16:05:28.752975+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:05:28.797361+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-5ddd4d8a] |
| 2026-12-02T16:05:28.815312+00:00 | `INVESTIGATING` | search_traces({'service': 'payment', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> empty [ev-search_traces-134dfcfb] |
| 2026-12-02T16:05:30.747499+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:05:30.800664+00:00 | `INVESTIGATING` | service_health({'service': 'payment', 'window_minutes': 3}) -> ok [ev-service_health-20e90c0c] |
| 2026-12-02T16:05:30.808764+00:00 | `INVESTIGATING` | query_logs({'service': 'payment', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-5fef63d4] |
| 2026-12-02T16:05:32.852799+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:05:32.877365+00:00 | `INVESTIGATING` | query_metrics({'service': 'payment', 'metric': 'container_uptime', 'window_minutes': 3}) -> ok [ev-query_metrics-f5750da2] |
| 2026-12-02T16:05:32.887188+00:00 | `INVESTIGATING` | query_metrics({'service': 'payment', 'metric': 'container_last_seen_age_s', 'window_minutes': 3}) -> ok [ev-query_metrics-89551839] |
| 2026-12-02T16:05:36.473204+00:00 | `DIAGNOSED` | Diagnosis validated: payment (confidence high) |
| 2026-12-02T16:05:36.474233+00:00 | `ACTION_PROPOSED` | Proposed restart_service on payment: Restart payment service to restore its container availability and resolve connection lookup failures. (awaiting human approval; not executed) |
| 2026-12-02T16:05:36.474301+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 9 tool calls, 21.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-fe8ca15c` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.500; p95 up 320 -> 2100 ms", "frontend: error_rate up 0.004 -> 0.030", "payment: no traff... (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-overview-fe8ca15c.json`) |
| `ev-resource_overview-0940291d` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-resource_overview-0940291d.json`) |
| `ev-log_overview-4e90dd7f` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:02:23' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:32:23' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "checkout", "severity": "ERROR", "message": "failed to charge card: could not charge the card: rpc error: code = Unavailable", "... (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-log_overview-4e90dd7f.json`) |
| `ev-search_traces-5ddd4d8a` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:02:28Z", "query.start_time_max": "2026-12-02T16:05:28Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:02:28Z", "query.start_time_max": "2026-12-02T16:05:28Z"}` | calls_with_no_response_from: {"payment": 8} (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-search_traces-5ddd4d8a.json`) |
| `ev-search_traces-134dfcfb` | `jaeger` | `payment` | `empty` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:02:28Z", "query.start_time_max": "2026-12-02T16:05:28Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:02:28Z", "query.start_time_max": "2026-12-02T16:05:28Z"}` | {"traces_scanned": 3, "edges": {"frontend-proxy -> frontend": 3, "frontend -> checkout": 3, "checkout -> payment": 3}} (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-search_traces-134dfcfb.json`) |
| `ev-service_health-20e90c0c` | `derived` | `payment` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": "empty", "error_rate": "empty", "p95_latency_ms": "empty", "container_cpu": 6.0, "container_memory": [{"__name__": "container_memor... (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-service_health-20e90c0c.json`) |
| `ev-query_logs-5fef63d4` | `opensearch` | `payment` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'payment' and `@timestamp` >= '2026-12-02 16:02:30' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-query_logs-5fef63d4.json`) |
| `ev-query_metrics-f5750da2` | `prometheus` | `payment` | `ok` | `query_metrics: {__name__=~"container_uptime.*",container_name="payment"}` | value: 3600.0 (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-query_metrics-f5750da2.json`) |
| `ev-query_metrics-89551839` | `prometheus` | `payment` | `ok` | `query_metrics: time() - max_over_time(timestamp({__name__=~"container_uptime.*",container_name="payment"})[60m:10s])` | value: 5.0 (`evals\results\proof-20261202\20261202-212159-llm\SIM-payment-unreachable-r2\evidence\ev-query_metrics-89551839.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-fe8ca15c`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-fe8ca15c`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-fe8ca15c`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-0940291d`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-0940291d`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-0940291d`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-5ddd4d8a`: <http://localhost:8080/jaeger/ui/trace/9690dfcaabd7849f0453675054b17aeb>
- `ev-search_traces-5ddd4d8a`: <http://localhost:8080/jaeger/ui/trace/e73899874d501e8ecd4c784e54d39daf>
- `ev-search_traces-5ddd4d8a`: <http://localhost:8080/jaeger/ui/trace/e2b5913d85b451de56c157642314be01>
- `ev-search_traces-134dfcfb`: <http://localhost:8080/jaeger/ui/search?service=payment>
- `ev-query_metrics-f5750da2`: <http://localhost:9090/query?g0.expr=%7B__name__%3D~%22container_uptime.%2A%22%2Ccontainer_name%3D%22payment%22%7D&g0.tab=table>
- `ev-query_metrics-89551839`: <http://localhost:9090/query?g0.expr=time%28%29+-+max_over_time%28timestamp%28%7B__name__%3D~%22container_uptime.%2A%22%2Ccontainer_name%3D%22payment%22%7D%29%5B60m%3A10s%5D%29&g0.tab=table>

## 4. Diagnosis
- **Suspected Component**: `payment`
- **Suspected Root Cause**: Payment service is unreachable with DNS lookup failure ('dial tcp: lookup payment: no such host'), causing checkout error rate to rise to 50.0%, p95 latency to 2.1 s, and frontend error rate to 3.0%.
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact cause of the DNS lookup failure (network partition or container registration issue) cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-fe8ca15c`, `ev-search_traces-5ddd4d8a`, `ev-log_overview-4e90dd7f`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: load-generator - background request to agent failed (ongoing)
- **Next Step**: Check payment service deployment, container status, and DNS/network configuration.

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `payment`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: Restart payment service to restore its container availability and resolve connection lookup failures. | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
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