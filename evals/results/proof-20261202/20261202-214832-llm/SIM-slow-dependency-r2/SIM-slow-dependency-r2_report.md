# Incident Response Report: SIM-slow-dependency-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:19:08.294886+00:00`  
**Observation Window**: `2026-12-02T16:16:08.294886+00:00` to `2026-12-02T16:19:08.294886+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 4.5 s (its 30-min baseline 0.3 s); p95 latency of frontend is 1.8 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 3.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 2.5 s (its 30-min baseline 0.2 s); p95 latency of shipping is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:19:12.658630+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:19:12.658665+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:19:20.443020+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:19:20.478673+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-3809b88d] |
| 2026-12-02T16:19:20.499726+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-31321176] |
| 2026-12-02T16:19:20.509745+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-4734b13e] |
| 2026-12-02T16:19:21.657301+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:19:21.709618+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-ef3d3c9b] |
| 2026-12-02T16:19:21.757643+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-d2cca82f] |
| 2026-12-02T16:19:21.803782+00:00 | `INVESTIGATING` | search_traces({'service': 'shipping', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-6a634099] |
| 2026-12-02T16:19:22.625424+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:19:22.632570+00:00 | `INVESTIGATING` | query_logs({'service': 'shipping', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-5e761769] |
| 2026-12-02T16:19:24.898115+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:19:24.955074+00:00 | `INVESTIGATING` | service_health({'service': 'shipping', 'window_minutes': 3}) -> ok [ev-service_health-44208314] |
| 2026-12-02T16:19:27.993148+00:00 | `DIAGNOSED` | Diagnosis validated: shipping (confidence high) |
| 2026-12-02T16:19:27.993257+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 8 tool calls, 15.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-3809b88d` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["frontend-proxy: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "shipping: p95 up 30 -> 4200 ms", "checkout: p95 up 32... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-overview-3809b88d.json`) |
| `ev-resource_overview-31321176` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-resource_overview-31321176.json`) |
| `ev-log_overview-4734b13e` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:16:20' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:46:20' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-log_overview-4734b13e.json`) |
| `ev-search_traces-ef3d3c9b` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-ef3d3c9b.json`) |
| `ev-search_traces-d2cca82f` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-d2cca82f.json`) |
| `ev-search_traces-6a634099` | `jaeger` | `shipping` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:21Z", "query.start_time_max": "2026-12-02T16:19:21Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-search_traces-6a634099.json`) |
| `ev-query_logs-5e761769` | `opensearch` | `shipping` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'shipping' and `@timestamp` >= '2026-12-02 16:16:22' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-query_logs-5e761769.json`) |
| `ev-service_health-44208314` | `derived` | `shipping` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.0, "p95_latency_ms": 4200.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r2\evidence\ev-service_health-44208314.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-3809b88d`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3809b88d`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3809b88d`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-31321176`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-31321176`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-31321176`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-ef3d3c9b`: <http://localhost:8080/jaeger/ui/trace/00094dfbdc8cf12993a54feac97d51ad>
- `ev-search_traces-ef3d3c9b`: <http://localhost:8080/jaeger/ui/trace/3c0554acf656b7a487a13d347e3db89b>
- `ev-search_traces-ef3d3c9b`: <http://localhost:8080/jaeger/ui/trace/f9bd76cf5ca142f305448a491b54d4df>
- `ev-search_traces-d2cca82f`: <http://localhost:8080/jaeger/ui/trace/00094dfbdc8cf12993a54feac97d51ad>
- `ev-search_traces-d2cca82f`: <http://localhost:8080/jaeger/ui/trace/3c0554acf656b7a487a13d347e3db89b>
- `ev-search_traces-d2cca82f`: <http://localhost:8080/jaeger/ui/trace/f9bd76cf5ca142f305448a491b54d4df>
- `ev-search_traces-6a634099`: <http://localhost:8080/jaeger/ui/trace/00094dfbdc8cf12993a54feac97d51ad>
- `ev-search_traces-6a634099`: <http://localhost:8080/jaeger/ui/trace/3c0554acf656b7a487a13d347e3db89b>
- `ev-search_traces-6a634099`: <http://localhost:8080/jaeger/ui/trace/f9bd76cf5ca142f305448a491b54d4df>

## 4. Diagnosis
- **Suspected Component**: `shipping`
- **Suspected Root Cause**: p95 latency of shipping increased from 30 ms to 4200 ms (shipping.Handle), causing downstream requests from checkout and frontend-proxy to time out with 504 errors.
- **Confidence**: `high`
- **Uncertainty / Notes**: Telemetry cannot tell the exact internal code path or external dependency causing shipping operations to take over 4 seconds.
- **Supporting Evidence**: `ev-overview-3809b88d`, `ev-search_traces-6a634099`, `ev-service_health-44208314`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: checkout - p95 latency up to 4500 ms due to calling slow shipping, frontend - p95 latency up to 1800 ms due to downstream slowness, frontend-proxy - error rate up to 3.0% and p95 up to 2500 ms due to upstream timeouts
- **Next Step**: Inspect shipping code and downstream dependencies for slow execution or locking issues.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.