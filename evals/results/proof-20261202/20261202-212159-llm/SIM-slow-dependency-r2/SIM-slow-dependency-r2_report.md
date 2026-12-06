# Incident Response Report: SIM-slow-dependency-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:05:36.610428+00:00`  
**Observation Window**: `2026-12-02T16:02:36.610428+00:00` to `2026-12-02T16:05:36.610428+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 4.5 s (its 30-min baseline 0.3 s); p95 latency of frontend is 1.8 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 3.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 2.5 s (its 30-min baseline 0.2 s); p95 latency of shipping is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:05:40.818722+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:05:40.818745+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:05:44.285554+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:05:44.330498+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-8ce43eb2] |
| 2026-12-02T16:05:44.356215+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-bd5d3ca7] |
| 2026-12-02T16:05:44.365889+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-12fc684b] |
| 2026-12-02T16:06:10.184924+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:06:10.252354+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-6dbff0b1] |
| 2026-12-02T16:06:10.267319+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-b7e67126] |
| 2026-12-02T16:06:18.344390+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:06:18.377292+00:00 | `INVESTIGATING` | search_traces({'service': 'shipping', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-d4fb441d] |
| 2026-12-02T16:06:18.385674+00:00 | `INVESTIGATING` | query_logs({'service': 'shipping', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-325cd40e] |
| 2026-12-02T16:06:21.084012+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:06:21.130186+00:00 | `INVESTIGATING` | service_health({'service': 'shipping', 'window_minutes': 3}) -> ok [ev-service_health-8eda1e44] |
| 2026-12-02T16:06:25.815645+00:00 | `DIAGNOSED` | Diagnosis validated: shipping (confidence high) |
| 2026-12-02T16:06:25.815731+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 8 tool calls, 45.0s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-8ce43eb2` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["frontend-proxy: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "shipping: p95 up 30 -> 4200 ms", "checkout: p95 up 32... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-overview-8ce43eb2.json`) |
| `ev-resource_overview-bd5d3ca7` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-resource_overview-bd5d3ca7.json`) |
| `ev-log_overview-12fc684b` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:02:44' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:32:44' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-log_overview-12fc684b.json`) |
| `ev-search_traces-6dbff0b1` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:03:10Z", "query.start_time_max": "2026-12-02T16:06:10Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:03:10Z", "query.start_time_max": "2026-12-02T16:06:10Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-6dbff0b1.json`) |
| `ev-search_traces-b7e67126` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:03:10Z", "query.start_time_max": "2026-12-02T16:06:10Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> product-catalog": 3, "frontend -> cart": 2}, "patter... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-b7e67126.json`) |
| `ev-search_traces-d4fb441d` | `jaeger` | `shipping` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:03:18Z", "query.start_time_max": "2026-12-02T16:06:18Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:03:18Z", "query.start_time_max": "2026-12-02T16:06:18Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-d4fb441d.json`) |
| `ev-query_logs-325cd40e` | `opensearch` | `shipping` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'shipping' and `@timestamp` >= '2026-12-02 16:03:18' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-query_logs-325cd40e.json`) |
| `ev-service_health-8eda1e44` | `derived` | `shipping` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.0, "p95_latency_ms": 4200.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r2\evidence\ev-service_health-8eda1e44.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-8ce43eb2`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-8ce43eb2`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-8ce43eb2`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-bd5d3ca7`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-bd5d3ca7`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-bd5d3ca7`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-6dbff0b1`: <http://localhost:8080/jaeger/ui/trace/f05f9b471f35d37e888ba507c6ae6a19>
- `ev-search_traces-6dbff0b1`: <http://localhost:8080/jaeger/ui/trace/527d4de496a7747e5fb06849704457ee>
- `ev-search_traces-6dbff0b1`: <http://localhost:8080/jaeger/ui/trace/c7bd4d1585573b2e37a8bd066fe4e094>
- `ev-search_traces-b7e67126`: <http://localhost:8080/jaeger/ui/trace/0e9b1c712012c11c154180656b5f49e2>
- `ev-search_traces-b7e67126`: <http://localhost:8080/jaeger/ui/trace/1289d1065565a4f79b46fc571d387149>
- `ev-search_traces-b7e67126`: <http://localhost:8080/jaeger/ui/trace/874ba08ba17f8236e75ace0ee77e0e4a>
- `ev-search_traces-d4fb441d`: <http://localhost:8080/jaeger/ui/trace/f05f9b471f35d37e888ba507c6ae6a19>
- `ev-search_traces-d4fb441d`: <http://localhost:8080/jaeger/ui/trace/527d4de496a7747e5fb06849704457ee>
- `ev-search_traces-d4fb441d`: <http://localhost:8080/jaeger/ui/trace/c7bd4d1585573b2e37a8bd066fe4e094>

## 4. Diagnosis
- **Suspected Component**: `shipping`
- **Suspected Root Cause**: p95 latency of shipping increased significantly from 30 ms to 4200 ms, causing downstream timeouts (HTTP 504 deadline exceeded) in frontend-proxy and high latency in checkout and frontend.
- **Confidence**: `high`
- **Uncertainty / Notes**: The telemetry cannot tell why shipping internal processing time increased.
- **Supporting Evidence**: `ev-overview-8ce43eb2`, `ev-search_traces-6dbff0b1`, `ev-search_traces-d4fb441d`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - p95 latency increased from 320 ms to 4500 ms, also active: frontend - p95 latency increased from 130 ms to 1800 ms, also active: frontend-proxy - error rate increased to 3% and p95 latency to 2500 ms due to upstream timeouts
- **Next Step**: Inspect shipping service implementation or downstream calls to determine why shipping.Handle duration increased to over 4 seconds.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.