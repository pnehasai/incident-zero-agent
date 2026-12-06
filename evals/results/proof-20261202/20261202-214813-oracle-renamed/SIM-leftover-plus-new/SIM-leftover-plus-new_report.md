# Incident Response Report: SIM-leftover-plus-new

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:16.860694+00:00`  
**Observation Window**: `2026-12-02T16:15:16.860694+00:00` to `2026-12-02T16:18:16.860694+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ad is 30.0% (its 30-min baseline 0.0%); error rate of svc-ah is 2.5% (its 30-min baseline 0.4%); error rate of svc-ao is 30.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:16.865350+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:16.865372+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:16.877292+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:16.926483+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-fd6ea6aa] |
| 2026-12-02T16:18:16.951389+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-dfba53d0] |
| 2026-12-02T16:18:16.964426+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-301c22a7] |
| 2026-12-02T16:18:16.978282+00:00 | `INVESTIGATING` | Model requested 5 tool call(s): oracle policy |
| 2026-12-02T16:18:17.024259+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ao', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-28ec6194] |
| 2026-12-02T16:18:17.090585+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ah', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-a4ca4483] |
| 2026-12-02T16:18:17.133918+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-166e5ff4] |
| 2026-12-02T16:18:17.141989+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ao', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-0f4d5787] |
| 2026-12-02T16:18:17.199385+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ao', 'window_minutes': 3}) -> ok [ev-service_health-d05b00a3] |
| 2026-12-02T16:18:17.220997+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ao (confidence high) |
| 2026-12-02T16:18:17.221088+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 8 tool calls, 0.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-fd6ea6aa` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ad: error_rate up 0.000 -> 0.300", "svc-ao: error_rate up 0.000 -> 0.300", "svc-ah: error_rate up 0.004 -> 0.025"] (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-overview-fd6ea6aa.json`) |
| `ev-resource_overview-dfba53d0` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-resource_overview-dfba53d0.json`) |
| `ev-log_overview-301c22a7` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:16' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:16' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ao", "severity": "ERROR", "message": "svc-ao request failed. Invalid token.", "count_now": 14, "count_last_33m": 84, "first... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-log_overview-301c22a7.json`) |
| `ev-search_traces-28ec6194` | `jaeger` | `svc-ao` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z"}` | error_origin_counts: {"svc-ao": 6} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-search_traces-28ec6194.json`) |
| `ev-search_traces-a4ca4483` | `jaeger` | `svc-ah` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z"}` | error_origin_counts: {"svc-ao": 6, "svc-ac": 2} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-search_traces-a4ca4483.json`) |
| `ev-search_traces-166e5ff4` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z"}` | error_origin_counts: {"svc-ao": 6, "svc-ac": 2} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-search_traces-166e5ff4.json`) |
| `ev-query_logs-0f4d5787` | `opensearch` | `svc-ao` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ao' and `@timestamp` >= '2026-12-02 16:15:17' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | svc-ao request failed. Invalid token. (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-query_logs-0f4d5787.json`) |
| `ev-service_health-d05b00a3` | `derived` | `svc-ao` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.3, "p95_latency_ms": 22.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_tot... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-leftover-plus-new\evidence\ev-service_health-d05b00a3.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-fd6ea6aa`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-fd6ea6aa`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-fd6ea6aa`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-dfba53d0`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-dfba53d0`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-dfba53d0`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-28ec6194`: <http://localhost:8080/jaeger/ui/trace/ca011bf4cb01c36bf02e324f0ac0b586>
- `ev-search_traces-28ec6194`: <http://localhost:8080/jaeger/ui/trace/76080cee74894c517731f7b888eb6c8a>
- `ev-search_traces-28ec6194`: <http://localhost:8080/jaeger/ui/trace/c01cacc239dc6067ea68f74e4b3eb529>
- `ev-search_traces-a4ca4483`: <http://localhost:8080/jaeger/ui/trace/2275ca32534251911960a19f34033df6>
- `ev-search_traces-a4ca4483`: <http://localhost:8080/jaeger/ui/trace/ca011bf4cb01c36bf02e324f0ac0b586>
- `ev-search_traces-a4ca4483`: <http://localhost:8080/jaeger/ui/trace/9766dff872da96cd86be2b2b2b2ccdc3>
- `ev-search_traces-166e5ff4`: <http://localhost:8080/jaeger/ui/trace/2275ca32534251911960a19f34033df6>
- `ev-search_traces-166e5ff4`: <http://localhost:8080/jaeger/ui/trace/ca011bf4cb01c36bf02e324f0ac0b586>
- `ev-search_traces-166e5ff4`: <http://localhost:8080/jaeger/ui/trace/9766dff872da96cd86be2b2b2b2ccdc3>

## 4. Diagnosis
- **Suspected Component**: `svc-ao`
- **Suspected Root Cause**: failing spans originate here in 6 trace(s) (searched from svc-ao); failing spans originate here in 6 trace(s) (searched from svc-ah); failing spans originate here in 6 trace(s) (searched from svc-ad)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-log_overview-301c22a7`, `ev-overview-fd6ea6aa`, `ev-query_logs-0f4d5787`, `ev-search_traces-166e5ff4`, `ev-search_traces-28ec6194`, `ev-search_traces-a4ca4483`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect svc-ao

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.