# Incident Response Report: SIM-catalog-partial-errors-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:08:57.980962+00:00`  
**Observation Window**: `2026-12-02T16:05:57.980962+00:00` to `2026-12-02T16:08:57.980962+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 20.0% (its 30-min baseline 0.0%); error rate of frontend is 5.0% (its 30-min baseline 0.4%); error rate of product-catalog is 4.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:09:02.447442+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:09:02.447460+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:09:11.506364+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:09:11.565438+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-919b7967] |
| 2026-12-02T16:09:11.596225+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-ee64c444] |
| 2026-12-02T16:09:11.604841+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-b9496afc] |
| 2026-12-02T16:09:13.528210+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:09:13.572727+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-153d373b] |
| 2026-12-02T16:09:13.619995+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-33040aaf] |
| 2026-12-02T16:09:13.673753+00:00 | `INVESTIGATING` | search_traces({'service': 'product-catalog', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-02218760] |
| 2026-12-02T16:09:17.405012+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:09:17.419003+00:00 | `INVESTIGATING` | query_logs({'service': 'product-catalog', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-63f3f2da] |
| 2026-12-02T16:09:22.021266+00:00 | `DIAGNOSED` | Diagnosis validated: product-catalog (confidence high) |
| 2026-12-02T16:09:22.021337+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 7 tool calls, 19.6s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-919b7967` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.200", "frontend: error_rate up 0.004 -> 0.050", "product-catalog: error_rate up 0.000 -> ... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-overview-919b7967.json`) |
| `ev-resource_overview-ee64c444` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-resource_overview-ee64c444.json`) |
| `ev-log_overview-b9496afc` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:06:11' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:36:11' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "frontend", "severity": "ERROR", "message": "[message text withheld by policy]", "count_now": 15, "count_last_33m": 90, "first_s... (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-log_overview-b9496afc.json`) |
| `ev-search_traces-153d373b` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z"}` | error_origin_counts: {"product-catalog": 3} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-search_traces-153d373b.json`) |
| `ev-search_traces-33040aaf` | `jaeger` | `frontend` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-search_traces-33040aaf.json`) |
| `ev-search_traces-02218760` | `jaeger` | `product-catalog` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "product-catalog", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:06:13Z", "query.start_time_max": "2026-12-02T16:09:13Z"}` | error_origin_counts: {"product-catalog": 9} (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-search_traces-02218760.json`) |
| `ev-query_logs-63f3f2da` | `opensearch` | `product-catalog` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'product-catalog' and `@timestamp` >= '2026-12-02 16:06:17' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-catalog-partial-errors-r3\evidence\ev-query_logs-63f3f2da.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-919b7967`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-919b7967`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-919b7967`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-ee64c444`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-ee64c444`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-ee64c444`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-153d373b`: <http://localhost:8080/jaeger/ui/trace/9f0a05c4b01b9c36190c3f5775378f1b>
- `ev-search_traces-153d373b`: <http://localhost:8080/jaeger/ui/trace/df0e5d5cb421b28239b78f456b835eea>
- `ev-search_traces-153d373b`: <http://localhost:8080/jaeger/ui/trace/98f62dab75244ed9bfb01b0033c0bcf8>
- `ev-search_traces-33040aaf`: <http://localhost:8080/jaeger/ui/trace/9f0a05c4b01b9c36190c3f5775378f1b>
- `ev-search_traces-33040aaf`: <http://localhost:8080/jaeger/ui/trace/6c097af759a396a317f01b20c4e52620>
- `ev-search_traces-33040aaf`: <http://localhost:8080/jaeger/ui/trace/df0e5d5cb421b28239b78f456b835eea>
- `ev-search_traces-02218760`: <http://localhost:8080/jaeger/ui/trace/9f0a05c4b01b9c36190c3f5775378f1b>
- `ev-search_traces-02218760`: <http://localhost:8080/jaeger/ui/trace/6c097af759a396a317f01b20c4e52620>
- `ev-search_traces-02218760`: <http://localhost:8080/jaeger/ui/trace/df0e5d5cb421b28239b78f456b835eea>

## 4. Diagnosis
- **Suspected Component**: `product-catalog`
- **Suspected Root Cause**: product-catalog error rate increased to 4.0% (GetProduct / product-catalog.Handle error rate up to 6.0%), causing dependent failures and elevated error rates in checkout (20.0%) and frontend (5.0%).
- **Confidence**: `high`
- **Uncertainty / Notes**: Telemetry cannot determine the exact internal error mechanism or code exception within product-catalog.
- **Supporting Evidence**: `ev-overview-919b7967`, `ev-search_traces-02218760`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - error rate rose to 20.0% due to upstream product-catalog failures, also active: frontend - error rate rose to 5.0% due to upstream product-catalog failures
- **Next Step**: Inspect product-catalog application logs and internal dependencies.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.