# Incident Response Report: SIM-catalog-partial-errors-r1

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T15:52:28.513474+00:00`  
**Observation Window**: `2026-12-02T15:49:28.513474+00:00` to `2026-12-02T15:52:28.513474+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 20.0% (its 30-min baseline 0.0%); error rate of frontend is 5.0% (its 30-min baseline 0.4%); error rate of product-catalog is 4.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T15:52:32.253569+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T15:52:32.253600+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T15:52:39.535537+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T15:52:39.579291+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-b37ac291] |
| 2026-12-02T15:52:39.610452+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-64524fb9] |
| 2026-12-02T15:52:39.623747+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-1ad8ab68] |
| 2026-12-02T15:52:46.026942+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T15:52:46.052049+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-468eff34] |
| 2026-12-02T15:52:46.095303+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-eb96ef8e] |
| 2026-12-02T15:52:46.140004+00:00 | `INVESTIGATING` | search_traces({'service': 'product-catalog', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-eaa3b3db] |
| 2026-12-02T15:52:47.496166+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T15:52:47.519677+00:00 | `INVESTIGATING` | query_logs({'service': 'product-catalog', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-f44828a5] |
| 2026-12-02T15:52:50.475656+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T15:52:50.521268+00:00 | `INVESTIGATING` | service_health({'service': 'product-catalog', 'window_minutes': 3}) -> ok [ev-service_health-bca4ae38] |
| 2026-12-02T15:52:54.162713+00:00 | `DIAGNOSED` | Diagnosis validated: product-catalog (confidence high) |
| 2026-12-02T15:52:54.163554+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 8 tool calls, 21.9s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-b37ac291` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.200", "frontend: error_rate up 0.004 -> 0.050", "product-catalog: error_rate up 0.000 -> ... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-overview-b37ac291.json`) |
| `ev-resource_overview-64524fb9` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-resource_overview-64524fb9.json`) |
| `ev-log_overview-1ad8ab68` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:49:39' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:19:39' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "[message text withheld by policy]", "count_now": 15, "count_last_33m": 90, "first_s... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-log_overview-1ad8ab68.json`) |
| `ev-search_traces-468eff34` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z"}` | error_origin_counts: {"product-catalog": 3} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-search_traces-468eff34.json`) |
| `ev-search_traces-eb96ef8e` | `jaeger` | `frontend` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 10, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-search_traces-eb96ef8e.json`) |
| `ev-search_traces-eaa3b3db` | `jaeger` | `product-catalog` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 10, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 20, "query.start_time_min": "2026-12-02T15:49:46Z", "query.start_time_max": "2026-12-02T15:52:46Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-search_traces-eaa3b3db.json`) |
| `ev-query_logs-f44828a5` | `opensearch` | `product-catalog` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'product-catalog' and `@timestamp` >= '2026-12-02 15:49:47' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-query_logs-f44828a5.json`) |
| `ev-service_health-bca4ae38` | `derived` | `product-catalog` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 6.0, "error_rate": 0.04, "p95_latency_ms": 6.0, "container_cpu": 60.0, "container_memory": [{"__name__": "container_memory_usage_to... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r1\evidence\ev-service_health-bca4ae38.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-b37ac291`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-b37ac291`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-b37ac291`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-64524fb9`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-64524fb9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-64524fb9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-468eff34`: <http://localhost:8080/jaeger/ui/trace/25e09c3d3298d294a97b6ff92bf45842>
- `ev-search_traces-468eff34`: <http://localhost:8080/jaeger/ui/trace/4556c440ae5edfce64af5ac04ffbe14c>
- `ev-search_traces-468eff34`: <http://localhost:8080/jaeger/ui/trace/7cf1b93d77bf0914ac506c6b9b5ae4f0>
- `ev-search_traces-eb96ef8e`: <http://localhost:8080/jaeger/ui/trace/25e09c3d3298d294a97b6ff92bf45842>
- `ev-search_traces-eb96ef8e`: <http://localhost:8080/jaeger/ui/trace/724889f786a851b6fcc214ee1c0fd17f>
- `ev-search_traces-eb96ef8e`: <http://localhost:8080/jaeger/ui/trace/4556c440ae5edfce64af5ac04ffbe14c>
- `ev-search_traces-eaa3b3db`: <http://localhost:8080/jaeger/ui/trace/25e09c3d3298d294a97b6ff92bf45842>
- `ev-search_traces-eaa3b3db`: <http://localhost:8080/jaeger/ui/trace/724889f786a851b6fcc214ee1c0fd17f>
- `ev-search_traces-eaa3b3db`: <http://localhost:8080/jaeger/ui/trace/4556c440ae5edfce64af5ac04ffbe14c>

## 4. Diagnosis
- **Suspected Component**: `product-catalog`
- **Suspected Root Cause**: product-catalog error rate rose to 4.0% (and operation oteldemo.ProductCatalogService/GetProduct error rate rose to 6.0%), causing dependent calls from frontend and checkout to fail.
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact reason why GetProduct calls are returning errors in the product-catalog application code cannot be determined via telemetry alone.
- **Supporting Evidence**: `ev-overview-b37ac291`, `ev-search_traces-eaa3b3db`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - checkout error rate up 0.200, also active: frontend - frontend error rate up 0.050
- **Next Step**: Inspect product-catalog implementation/code for GetProduct failures causing upstream errors in frontend and checkout.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.