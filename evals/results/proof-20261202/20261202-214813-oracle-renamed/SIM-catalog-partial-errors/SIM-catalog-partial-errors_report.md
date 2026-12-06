# Incident Response Report: SIM-catalog-partial-errors

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:14.576582+00:00`  
**Observation Window**: `2026-12-02T16:15:14.576582+00:00` to `2026-12-02T16:18:14.576582+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ad is 20.0% (its 30-min baseline 0.0%); error rate of svc-ah is 5.0% (its 30-min baseline 0.4%); error rate of svc-aq is 4.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:14.580097+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:14.580117+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:14.589620+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:14.669571+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-3d067145] |
| 2026-12-02T16:18:14.716319+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-82596b64] |
| 2026-12-02T16:18:14.729801+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-4d39cf70] |
| 2026-12-02T16:18:14.738401+00:00 | `INVESTIGATING` | Model requested 5 tool call(s): oracle policy |
| 2026-12-02T16:18:14.770151+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-aq', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-f6acbd6e] |
| 2026-12-02T16:18:14.811279+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ah', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-8536cedb] |
| 2026-12-02T16:18:14.832632+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-1aa899a1] |
| 2026-12-02T16:18:14.839882+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ah', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-54ad7a2f] |
| 2026-12-02T16:18:14.890019+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ah', 'window_minutes': 3}) -> ok [ev-service_health-14f69e7c] |
| 2026-12-02T16:18:14.904309+00:00 | `DIAGNOSED` | Diagnosis validated: svc-aq (confidence high) |
| 2026-12-02T16:18:14.904390+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 8 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-3d067145` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ad: error_rate up 0.000 -> 0.200", "svc-ah: error_rate up 0.004 -> 0.050", "svc-aq: error_rate up 0.000 -> 0.040"] (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-overview-3d067145.json`) |
| `ev-resource_overview-82596b64` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-resource_overview-82596b64.json`) |
| `ev-log_overview-4d39cf70` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:14' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:14' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ah", "severity": "ERROR", "message": "[message text withheld by policy]", "count_now": 15, "count_last_33m": 90, "first_see... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-log_overview-4d39cf70.json`) |
| `ev-search_traces-f6acbd6e` | `jaeger` | `svc-aq` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-aq", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-aq", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z"}` | error_origin_counts: {"svc-aq": 9} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-search_traces-f6acbd6e.json`) |
| `ev-search_traces-8536cedb` | `jaeger` | `svc-ah` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z"}` | error_origin_counts: {"svc-aq": 9} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-search_traces-8536cedb.json`) |
| `ev-search_traces-1aa899a1` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:14Z", "query.start_time_max": "2026-12-02T16:18:14Z"}` | error_origin_counts: {"svc-aq": 3} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-search_traces-1aa899a1.json`) |
| `ev-query_logs-54ad7a2f` | `opensearch` | `svc-ah` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ah' and `@timestamp` >= '2026-12-02 16:15:14' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | [message text withheld by policy] (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-query_logs-54ad7a2f.json`) |
| `ev-service_health-14f69e7c` | `derived` | `svc-ah` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 5.0, "error_rate": 0.05, "p95_latency_ms": 130.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-catalog-partial-errors\evidence\ev-service_health-14f69e7c.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-3d067145`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3d067145`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3d067145`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-82596b64`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-82596b64`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-82596b64`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-f6acbd6e`: <http://localhost:8080/jaeger/ui/trace/7ab146349e2441d798e51be86d196ef6>
- `ev-search_traces-f6acbd6e`: <http://localhost:8080/jaeger/ui/trace/003b599329c71a2cdcce8261e717eb0a>
- `ev-search_traces-f6acbd6e`: <http://localhost:8080/jaeger/ui/trace/7aa6e00978cdb61875d9cad80dc58336>
- `ev-search_traces-8536cedb`: <http://localhost:8080/jaeger/ui/trace/7ab146349e2441d798e51be86d196ef6>
- `ev-search_traces-8536cedb`: <http://localhost:8080/jaeger/ui/trace/003b599329c71a2cdcce8261e717eb0a>
- `ev-search_traces-8536cedb`: <http://localhost:8080/jaeger/ui/trace/7aa6e00978cdb61875d9cad80dc58336>
- `ev-search_traces-1aa899a1`: <http://localhost:8080/jaeger/ui/trace/7ab146349e2441d798e51be86d196ef6>
- `ev-search_traces-1aa899a1`: <http://localhost:8080/jaeger/ui/trace/7aa6e00978cdb61875d9cad80dc58336>
- `ev-search_traces-1aa899a1`: <http://localhost:8080/jaeger/ui/trace/00d18c41a89e547328a368973b916a3c>

## 4. Diagnosis
- **Suspected Component**: `svc-aq`
- **Suspected Root Cause**: failing spans originate here in 9 trace(s) (searched from svc-aq); failing spans originate here in 9 trace(s) (searched from svc-ah); failing spans originate here in 3 trace(s) (searched from svc-ad)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-3d067145`, `ev-search_traces-1aa899a1`, `ev-search_traces-8536cedb`, `ev-search_traces-f6acbd6e`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect svc-aq

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.