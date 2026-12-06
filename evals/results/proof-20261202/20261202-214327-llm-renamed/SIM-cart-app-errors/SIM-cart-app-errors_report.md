# Incident Response Report: SIM-cart-app-errors

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:15:07.160791+00:00`  
**Observation Window**: `2026-12-02T16:12:07.160791+00:00` to `2026-12-02T16:15:07.160791+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ac is 12.0% (its 30-min baseline 0.0%); error rate of svc-ad is 30.0% (its 30-min baseline 0.0%); error rate of svc-ah is 4.0% (its 30-min baseline 0.4%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:15:10.496903+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:15:10.496928+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:15:16.268985+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:15:16.310994+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-947122fd] |
| 2026-12-02T16:15:16.333343+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-92eea51e] |
| 2026-12-02T16:15:16.342635+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-d240955f] |
| 2026-12-02T16:15:17.581093+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:15:17.609431+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ac', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-5856b277] |
| 2026-12-02T16:15:17.646183+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-8eef0734] |
| 2026-12-02T16:15:17.655370+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ac', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> ok [ev-query_logs-f1e6097a] |
| 2026-12-02T16:15:20.008419+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:15:20.075884+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ac', 'window_minutes': 3}) -> ok [ev-service_health-55ee2360] |
| 2026-12-02T16:15:23.363732+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ac (confidence high) |
| 2026-12-02T16:15:23.363822+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 7 tool calls, 12.9s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-947122fd` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ad: error_rate up 0.000 -> 0.300", "svc-ac: error_rate up 0.000 -> 0.120", "svc-ah: error_rate up 0.004 -> 0.040"] (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-overview-947122fd.json`) |
| `ev-resource_overview-92eea51e` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-resource_overview-92eea51e.json`) |
| `ev-log_overview-d240955f` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:12:16' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:42:16' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ac", "severity": "ERROR", "message": "Can't access svc-ac storage", "count_now": 20, "count_last_33m": 120, "first_seen_min... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-log_overview-d240955f.json`) |
| `ev-search_traces-5856b277` | `jaeger` | `svc-ac` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ac", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:12:17Z", "query.start_time_max": "2026-12-02T16:15:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ac", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:12:17Z", "query.start_time_max": "2026-12-02T16:15:17Z"}` | error_origin_counts: {"svc-ac": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-search_traces-5856b277.json`) |
| `ev-search_traces-8eef0734` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:12:17Z", "query.start_time_max": "2026-12-02T16:15:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:12:17Z", "query.start_time_max": "2026-12-02T16:15:17Z"}` | error_origin_counts: {"svc-ac": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-search_traces-8eef0734.json`) |
| `ev-query_logs-f1e6097a` | `opensearch` | `svc-ac` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ac' and `@timestamp` >= '2026-12-02 16:12:17' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | Can't access svc-ac storage (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-query_logs-f1e6097a.json`) |
| `ev-service_health-55ee2360` | `derived` | `svc-ac` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 2.0, "error_rate": 0.12, "p95_latency_ms": 14.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_to... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cart-app-errors\evidence\ev-service_health-55ee2360.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-947122fd`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-947122fd`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-947122fd`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-92eea51e`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-92eea51e`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-92eea51e`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-5856b277`: <http://localhost:8080/jaeger/ui/trace/5c5ae108e29d95d6740bc0d7ab0bce19>
- `ev-search_traces-5856b277`: <http://localhost:8080/jaeger/ui/trace/88dab21c6e0649516a6756b691974efa>
- `ev-search_traces-5856b277`: <http://localhost:8080/jaeger/ui/trace/ac27d4cef93254a1af4ea1a2e1908e48>
- `ev-search_traces-8eef0734`: <http://localhost:8080/jaeger/ui/trace/5c5ae108e29d95d6740bc0d7ab0bce19>
- `ev-search_traces-8eef0734`: <http://localhost:8080/jaeger/ui/trace/88dab21c6e0649516a6756b691974efa>
- `ev-search_traces-8eef0734`: <http://localhost:8080/jaeger/ui/trace/ac27d4cef93254a1af4ea1a2e1908e48>

## 4. Diagnosis
- **Suspected Component**: `svc-ac`
- **Suspected Root Cause**: svc-ac error rate increased to 12.0% (and operation EmptyCart error rate to 100%) due to storage connectivity failures ('Can't access svc-ac storage. System.ApplicationException: Wasn't able to connect to redis'), causing dependent calls from svc-ad and svc-ah to fail.
- **Confidence**: `high`
- **Uncertainty / Notes**: Why svc-ac lost connection to its Redis storage backend (network partition, redis service outage, or configuration).
- **Supporting Evidence**: `ev-overview-947122fd`, `ev-log_overview-d240955f`, `ev-search_traces-5856b277`, `ev-query_logs-f1e6097a`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: svc-ad - error rate increased due to dependent cart failures, also active: svc-ah - error rate increased due to dependent cart/checkout failures
- **Next Step**: Check Redis storage service health and network connectivity for svc-ac.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.