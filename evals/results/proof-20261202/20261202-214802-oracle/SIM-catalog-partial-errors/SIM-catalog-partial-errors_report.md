# Incident Response Report: SIM-catalog-partial-errors

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:03.485306+00:00`  
**Observation Window**: `2026-12-02T16:15:03.485306+00:00` to `2026-12-02T16:18:03.485306+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 20.0% (its 30-min baseline 0.0%); error rate of frontend is 5.0% (its 30-min baseline 0.4%); error rate of product-catalog is 4.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:03.497884+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:03.497906+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:03.525809+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:03.606943+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-9feba83b] |
| 2026-12-02T16:18:03.656176+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-b9caeb31] |
| 2026-12-02T16:18:03.673127+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-781a8459] |
| 2026-12-02T16:18:03.690515+00:00 | `INVESTIGATING` | Model requested 5 tool call(s): oracle policy |
| 2026-12-02T16:18:03.728210+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-58da7c23] |
| 2026-12-02T16:18:03.760926+00:00 | `INVESTIGATING` | search_traces({'service': 'product-catalog', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-52430df8] |
| 2026-12-02T16:18:03.804759+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-14bef5a4] |
| 2026-12-02T16:18:03.814075+00:00 | `INVESTIGATING` | query_logs({'service': 'frontend', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-edb9a859] |
| 2026-12-02T16:18:03.886353+00:00 | `INVESTIGATING` | service_health({'service': 'frontend', 'window_minutes': 3}) -> ok [ev-service_health-552baf51] |
| 2026-12-02T16:18:03.910101+00:00 | `DIAGNOSED` | Diagnosis validated: product-catalog (confidence high) |
| 2026-12-02T16:18:03.910205+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 8 tool calls, 0.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-9feba83b` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.200", "frontend: error_rate up 0.004 -> 0.050", "product-catalog: error_rate up 0.000 -> ... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-overview-9feba83b.json`) |
| `ev-resource_overview-b9caeb31` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-resource_overview-b9caeb31.json`) |
| `ev-log_overview-781a8459` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:03' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:03' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "[message text withheld by policy]", "count_now": 15, "count_last_33m": 90, "first_s... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-log_overview-781a8459.json`) |
| `ev-search_traces-58da7c23` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z"}` | error_origin_counts: {"product-catalog": 3} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-search_traces-58da7c23.json`) |
| `ev-search_traces-52430df8` | `jaeger` | `product-catalog` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-search_traces-52430df8.json`) |
| `ev-search_traces-14bef5a4` | `jaeger` | `frontend` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:03Z", "query.start_time_max": "2026-12-02T16:18:03Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-search_traces-14bef5a4.json`) |
| `ev-query_logs-edb9a859` | `opensearch` | `frontend` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'frontend' and `@timestamp` >= '2026-12-02 16:15:03' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | [message text withheld by policy] (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-query_logs-edb9a859.json`) |
| `ev-service_health-552baf51` | `derived` | `frontend` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 5.0, "error_rate": 0.05, "p95_latency_ms": 130.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-catalog-partial-errors\evidence\ev-service_health-552baf51.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-9feba83b`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9feba83b`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9feba83b`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-b9caeb31`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-b9caeb31`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-b9caeb31`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-58da7c23`: <http://localhost:8080/jaeger/ui/trace/7b52d2004a9bbb7da54e6c10341a76b1>
- `ev-search_traces-58da7c23`: <http://localhost:8080/jaeger/ui/trace/b0e2d7f9b65db496525311e91f7b26d6>
- `ev-search_traces-58da7c23`: <http://localhost:8080/jaeger/ui/trace/0651496b68e4d67f87a9ae7df2edd50d>
- `ev-search_traces-52430df8`: <http://localhost:8080/jaeger/ui/trace/7b52d2004a9bbb7da54e6c10341a76b1>
- `ev-search_traces-52430df8`: <http://localhost:8080/jaeger/ui/trace/3b260835838d6b97d807c886d0c78347>
- `ev-search_traces-52430df8`: <http://localhost:8080/jaeger/ui/trace/b0e2d7f9b65db496525311e91f7b26d6>
- `ev-search_traces-14bef5a4`: <http://localhost:8080/jaeger/ui/trace/7b52d2004a9bbb7da54e6c10341a76b1>
- `ev-search_traces-14bef5a4`: <http://localhost:8080/jaeger/ui/trace/3b260835838d6b97d807c886d0c78347>
- `ev-search_traces-14bef5a4`: <http://localhost:8080/jaeger/ui/trace/b0e2d7f9b65db496525311e91f7b26d6>

## 4. Diagnosis
- **Suspected Component**: `product-catalog`
- **Suspected Root Cause**: failing spans originate here in 3 trace(s) (searched from checkout); failing spans originate here in 9 trace(s) (searched from product-catalog); failing spans originate here in 9 trace(s) (searched from frontend)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-9feba83b`, `ev-search_traces-14bef5a4`, `ev-search_traces-52430df8`, `ev-search_traces-58da7c23`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect product-catalog

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.