# Incident Response Report: SIM-slow-dependency-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:11:12.700997+00:00`  
**Observation Window**: `2026-12-02T16:08:12.700997+00:00` to `2026-12-02T16:11:12.700997+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 4.5 s (its 30-min baseline 0.3 s); p95 latency of frontend is 1.8 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 3.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 2.5 s (its 30-min baseline 0.2 s); p95 latency of shipping is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:11:16.898439+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:11:16.898459+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:11:29.392430+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:11:29.448860+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-6056fad0] |
| 2026-12-02T16:11:29.476498+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-fdfb0013] |
| 2026-12-02T16:11:29.488230+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-975a6515] |
| 2026-12-02T16:11:35.983526+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:11:36.031673+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-af55c8b7] |
| 2026-12-02T16:11:36.044713+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': False, 'limit': 5}) -> ok [ev-search_traces-a749bc45] |
| 2026-12-02T16:11:36.102731+00:00 | `INVESTIGATING` | service_health({'service': 'shipping', 'window_minutes': 3}) -> ok [ev-service_health-25bc56a7] |
| 2026-12-02T16:11:37.513337+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:11:37.524973+00:00 | `INVESTIGATING` | query_logs({'service': 'shipping', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 5}) -> empty [ev-query_logs-f6cc3c40] |
| 2026-12-02T16:11:37.557158+00:00 | `INVESTIGATING` | query_metrics({'service': 'shipping', 'metric': 'error_rate', 'window_minutes': 3}) -> ok [ev-query_metrics-779d42f0] |
| 2026-12-02T16:11:39.562537+00:00 | `DIAGNOSED` | Diagnosis validated: shipping (confidence high) |
| 2026-12-02T16:11:39.562620+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 8 tool calls, 22.7s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-6056fad0` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["frontend-proxy: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "shipping: p95 up 30 -> 4200 ms", "checkout: p95 up 32... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-overview-6056fad0.json`) |
| `ev-resource_overview-fdfb0013` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-resource_overview-fdfb0013.json`) |
| `ev-log_overview-975a6515` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:08:29' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:38:29' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-log_overview-975a6515.json`) |
| `ev-search_traces-af55c8b7` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:08:35Z", "query.start_time_max": "2026-12-02T16:11:35Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:08:35Z", "query.start_time_max": "2026-12-02T16:11:35Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-search_traces-af55c8b7.json`) |
| `ev-search_traces-a749bc45` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 5, "query.start_time_min": "2026-12-02T16:08:36Z", "query.start_time_max": "2026-12-02T16:11:36Z"}` | {"traces_scanned": 5, "error_origin_counts": {}, "edges": {"frontend-proxy -> frontend": 5, "frontend -> product-catalog": 3, "frontend -> cart": 2}, "patter... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-search_traces-a749bc45.json`) |
| `ev-service_health-25bc56a7` | `derived` | `shipping` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.0, "p95_latency_ms": 4200.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-service_health-25bc56a7.json`) |
| `ev-query_logs-f6cc3c40` | `opensearch` | `shipping` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'shipping' and `@timestamp` >= '2026-12-02 16:08:37' and `severity.number` >= 13 \| sort - `@timestamp` \| head 10 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-query_logs-f6cc3c40.json`) |
| `ev-query_metrics-779d42f0` | `prometheus` | `shipping` | `ok` | `query_metrics: (sum(rate(traces_span_metrics_calls_total{service_name="shipping",status_code="STATUS_CODE_ERROR"}[3m])) or vector(0)) / sum(rate(traces_span_metrics_calls_total{service_name="shipping"}[3m]))` | value: 0.0 (`evals\results\proof-20261202\20261202-212159-llm\SIM-slow-dependency-r3\evidence\ev-query_metrics-779d42f0.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-6056fad0`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-6056fad0`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-6056fad0`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-fdfb0013`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-fdfb0013`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-fdfb0013`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-af55c8b7`: <http://localhost:8080/jaeger/ui/trace/ebfdfc878e26db750847dbf805fe0388>
- `ev-search_traces-af55c8b7`: <http://localhost:8080/jaeger/ui/trace/a03c89bf9ade8f35a6c095a0cf22d9bf>
- `ev-search_traces-af55c8b7`: <http://localhost:8080/jaeger/ui/trace/82e6c51524105b8c1c752b9a23915b6b>
- `ev-search_traces-a749bc45`: <http://localhost:8080/jaeger/ui/trace/dcb98b7921113a3b8121877cc9e1b906>
- `ev-search_traces-a749bc45`: <http://localhost:8080/jaeger/ui/trace/48e4733d3c5c4f5fbfbd936a98b12de8>
- `ev-search_traces-a749bc45`: <http://localhost:8080/jaeger/ui/trace/c1144b88c2d30bd133459e800b9c848d>
- `ev-query_metrics-779d42f0`: <http://localhost:9090/query?g0.expr=%28sum%28rate%28traces_span_metrics_calls_total%7Bservice_name%3D%22shipping%22%2Cstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+vector%280%29%29+%2F+sum%28rate%28traces_span_metrics_calls_total%7Bservice_name%3D%22shipping%22%7D%5B3m%5D%29%29&g0.tab=table>

## 4. Diagnosis
- **Suspected Component**: `shipping`
- **Suspected Root Cause**: p95 latency of shipping increased from 30 ms to 4200 ms, causing upstream timeouts (504 deadline exceeded) in frontend-proxy and high latency across checkout and frontend.
- **Confidence**: `high`
- **Uncertainty / Notes**: Why shipping.Handle requests are taking over 4 seconds (internal processing delay or slow outgoing call).
- **Supporting Evidence**: `ev-overview-6056fad0`, `ev-search_traces-af55c8b7`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - p95 latency increased to 4500 ms due to calling shipping, also active: frontend - p95 latency increased to 1800 ms due to downstream slowness
- **Next Step**: Inspect the shipping service codebase or dependencies to find why shipping.Handle requests take over 4 seconds

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.