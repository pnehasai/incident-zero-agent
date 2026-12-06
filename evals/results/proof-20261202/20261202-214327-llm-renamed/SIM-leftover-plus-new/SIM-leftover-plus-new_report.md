# Incident Response Report: SIM-leftover-plus-new

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:16:20.604950+00:00`  
**Observation Window**: `2026-12-02T16:13:20.604950+00:00` to `2026-12-02T16:16:20.604950+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ad is 30.0% (its 30-min baseline 0.0%); error rate of svc-ah is 2.5% (its 30-min baseline 0.4%); error rate of svc-ao is 30.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:16:27.154470+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:16:27.154500+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:16:34.260570+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:16:34.320432+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-ba613eb3] |
| 2026-12-02T16:16:34.354297+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-ed41aa92] |
| 2026-12-02T16:16:34.390840+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-4b546cf0] |
| 2026-12-02T16:16:35.965379+00:00 | `INVESTIGATING` | Model requested 4 tool call(s):  |
| 2026-12-02T16:16:36.006808+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-578bc20f] |
| 2026-12-02T16:16:36.029689+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ao', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-81f77f14] |
| 2026-12-02T16:16:36.037998+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ad', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-b43ad146] |
| 2026-12-02T16:16:36.045478+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ao', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 10}) -> ok [ev-query_logs-1b499750] |
| 2026-12-02T16:16:38.167680+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:16:38.235192+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ao', 'window_minutes': 5}) -> ok [ev-service_health-4f9b622b] |
| 2026-12-02T16:16:41.602664+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ao (confidence high) |
| 2026-12-02T16:16:41.602749+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 8 tool calls, 14.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-ba613eb3` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ad: error_rate up 0.000 -> 0.300", "svc-ao: error_rate up 0.000 -> 0.300", "svc-ah: error_rate up 0.004 -> 0.025"] (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-overview-ba613eb3.json`) |
| `ev-resource_overview-ed41aa92` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-resource_overview-ed41aa92.json`) |
| `ev-log_overview-4b546cf0` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:13:34' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:43:34' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ao", "severity": "ERROR", "message": "svc-ao request failed. Invalid token.", "count_now": 14, "count_last_33m": 84, "first... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-log_overview-4b546cf0.json`) |
| `ev-search_traces-578bc20f` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:35Z", "query.start_time_max": "2026-12-02T16:16:35Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:35Z", "query.start_time_max": "2026-12-02T16:16:35Z"}` | error_origin_counts: {"svc-ao": 6, "svc-ac": 2} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-search_traces-578bc20f.json`) |
| `ev-search_traces-81f77f14` | `jaeger` | `svc-ao` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:36Z", "query.start_time_max": "2026-12-02T16:16:36Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:36Z", "query.start_time_max": "2026-12-02T16:16:36Z"}` | error_origin_counts: {"svc-ao": 6} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-search_traces-81f77f14.json`) |
| `ev-query_logs-b43ad146` | `opensearch` | `svc-ad` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ad' and `@timestamp` >= '2026-12-02 16:11:36' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-query_logs-b43ad146.json`) |
| `ev-query_logs-1b499750` | `opensearch` | `svc-ao` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ao' and `@timestamp` >= '2026-12-02 16:11:36' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | svc-ao request failed. Invalid token. (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-query_logs-1b499750.json`) |
| `ev-service_health-4f9b622b` | `derived` | `svc-ao` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.3, "p95_latency_ms": 22.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_tot... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-leftover-plus-new\evidence\ev-service_health-4f9b622b.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-ba613eb3`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-ba613eb3`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-ba613eb3`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-ed41aa92`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-ed41aa92`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-ed41aa92`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-578bc20f`: <http://localhost:8080/jaeger/ui/trace/34de1e5c571a786d8e6abab5a9326c1b>
- `ev-search_traces-578bc20f`: <http://localhost:8080/jaeger/ui/trace/d523b014bbea16ad0b8f1752c50d1956>
- `ev-search_traces-578bc20f`: <http://localhost:8080/jaeger/ui/trace/f05a4a7490b54f75ed3521fcdec814d9>
- `ev-search_traces-81f77f14`: <http://localhost:8080/jaeger/ui/trace/d523b014bbea16ad0b8f1752c50d1956>
- `ev-search_traces-81f77f14`: <http://localhost:8080/jaeger/ui/trace/74ab48433e81686b4e5480b7053e02f4>
- `ev-search_traces-81f77f14`: <http://localhost:8080/jaeger/ui/trace/a940319538e9f441fde4886ccfc4dfbb>

## 4. Diagnosis
- **Suspected Component**: `svc-ao`
- **Suspected Root Cause**: svc-ao request failed with 'Invalid token.' error causing payment failures and propagating errors to checkout (svc-ad) and downstream callers (error rate 30.0%).
- **Confidence**: `high`
- **Uncertainty / Notes**: Why valid tokens became invalid or why requests are sending invalid tokens cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-ba613eb3`, `ev-query_logs-1b499750`, `ev-search_traces-81f77f14`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: svc-ac - Can't access svc-ac storage (ongoing baseline error)
- **Next Step**: Investigate why svc-ao is receiving invalid tokens (authentication / token configuration or client request issue).

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.