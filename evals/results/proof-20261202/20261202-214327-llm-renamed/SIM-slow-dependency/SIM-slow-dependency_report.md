# Incident Response Report: SIM-slow-dependency

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:15:56.417990+00:00`  
**Observation Window**: `2026-12-02T16:12:56.417990+00:00` to `2026-12-02T16:15:56.417990+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of svc-ad is 4.5 s (its 30-min baseline 0.3 s); p95 latency of svc-ah is 1.8 s (its 30-min baseline 0.1 s); error rate of svc-ai is 3.0% (its 30-min baseline 0.4%); p95 latency of svc-ai is 2.5 s (its 30-min baseline 0.2 s); p95 latency of svc-au is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:16:00.600679+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:16:00.600693+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:16:12.799301+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:16:12.842838+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-64329619] |
| 2026-12-02T16:16:12.867210+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-e34339e8] |
| 2026-12-02T16:16:12.877652+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-f5677a16] |
| 2026-12-02T16:16:14.493885+00:00 | `INVESTIGATING` | Model requested 4 tool call(s):  |
| 2026-12-02T16:16:14.539875+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ai', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-a6bde834] |
| 2026-12-02T16:16:14.589155+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ah', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-7df811e9] |
| 2026-12-02T16:16:14.638053+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-3c9f47f7] |
| 2026-12-02T16:16:14.674616+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-au', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-9b3a4c85] |
| 2026-12-02T16:16:16.220212+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:16:16.229671+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-au', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-37fa6a10] |
| 2026-12-02T16:16:17.680371+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:16:17.885790+00:00 | `INVESTIGATING` | service_health({'service': 'svc-au', 'window_minutes': 5}) -> ok [ev-service_health-95d9891a] |
| 2026-12-02T16:16:20.304070+00:00 | `DIAGNOSED` | Diagnosis validated: svc-au (confidence high) |
| 2026-12-02T16:16:20.304172+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 9 tool calls, 19.7s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-64329619` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ai: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "svc-au: p95 up 30 -> 4200 ms", "svc-ad: p95 up 320 -> 4500 ms... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-overview-64329619.json`) |
| `ev-resource_overview-e34339e8` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-resource_overview-e34339e8.json`) |
| `ev-log_overview-f5677a16` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:13:12' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:43:12' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-al", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m": 54, "f... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-log_overview-f5677a16.json`) |
| `ev-search_traces-a6bde834` | `jaeger` | `svc-ai` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ai", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ai", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z"}` | error_origin_counts: {"svc-ai": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-search_traces-a6bde834.json`) |
| `ev-search_traces-7df811e9` | `jaeger` | `svc-ah` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z"}` | error_origin_counts: {"svc-ai": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-search_traces-7df811e9.json`) |
| `ev-search_traces-3c9f47f7` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z"}` | error_origin_counts: {"svc-ai": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-search_traces-3c9f47f7.json`) |
| `ev-search_traces-9b3a4c85` | `jaeger` | `svc-au` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-au", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-au", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:14Z", "query.start_time_max": "2026-12-02T16:16:14Z"}` | error_origin_counts: {"svc-ai": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-search_traces-9b3a4c85.json`) |
| `ev-query_logs-37fa6a10` | `opensearch` | `svc-au` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-au' and `@timestamp` >= '2026-12-02 16:11:16' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-query_logs-37fa6a10.json`) |
| `ev-service_health-95d9891a` | `derived` | `svc-au` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.0, "p95_latency_ms": 4200.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-slow-dependency\evidence\ev-service_health-95d9891a.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-64329619`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-64329619`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-64329619`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-e34339e8`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-e34339e8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-e34339e8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-a6bde834`: <http://localhost:8080/jaeger/ui/trace/5761eb3eb3d306703cbf01f7c89f9678>
- `ev-search_traces-a6bde834`: <http://localhost:8080/jaeger/ui/trace/ac25dddb7eb7eb35f0634c4448c2e78b>
- `ev-search_traces-a6bde834`: <http://localhost:8080/jaeger/ui/trace/ef8bf1b9159bf7fadea06206d45a1a44>
- `ev-search_traces-7df811e9`: <http://localhost:8080/jaeger/ui/trace/5761eb3eb3d306703cbf01f7c89f9678>
- `ev-search_traces-7df811e9`: <http://localhost:8080/jaeger/ui/trace/ac25dddb7eb7eb35f0634c4448c2e78b>
- `ev-search_traces-7df811e9`: <http://localhost:8080/jaeger/ui/trace/ef8bf1b9159bf7fadea06206d45a1a44>
- `ev-search_traces-3c9f47f7`: <http://localhost:8080/jaeger/ui/trace/5761eb3eb3d306703cbf01f7c89f9678>
- `ev-search_traces-3c9f47f7`: <http://localhost:8080/jaeger/ui/trace/ac25dddb7eb7eb35f0634c4448c2e78b>
- `ev-search_traces-3c9f47f7`: <http://localhost:8080/jaeger/ui/trace/ef8bf1b9159bf7fadea06206d45a1a44>
- `ev-search_traces-9b3a4c85`: <http://localhost:8080/jaeger/ui/trace/5761eb3eb3d306703cbf01f7c89f9678>
- `ev-search_traces-9b3a4c85`: <http://localhost:8080/jaeger/ui/trace/ac25dddb7eb7eb35f0634c4448c2e78b>
- `ev-search_traces-9b3a4c85`: <http://localhost:8080/jaeger/ui/trace/ef8bf1b9159bf7fadea06206d45a1a44>

## 4. Diagnosis
- **Suspected Component**: `svc-au`
- **Suspected Root Cause**: p95 latency of svc-au jumped from 30ms to 4200ms (shipping.Handle), causing upstream deadline exceeded errors and increased p95 latency in svc-ai, svc-ad, and svc-ah.
- **Confidence**: `high`
- **Uncertainty / Notes**: Telemetry cannot determine why svc-au internal execution became slow.
- **Supporting Evidence**: `ev-overview-64329619`, `ev-search_traces-a6bde834`, `ev-service_health-95d9891a`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: svc-al - log 'request to agent failed: connection refused' ongoing for 33+ min
- **Next Step**: Check svc-au internal processing and downstream dependencies or database performance.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.