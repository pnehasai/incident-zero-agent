# Incident Response Report: SIM-payment-unreachable

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:15.989459+00:00`  
**Observation Window**: `2026-12-02T16:15:15.989459+00:00` to `2026-12-02T16:18:15.989459+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ad is 50.0% (its 30-min baseline 0.0%); p95 latency of svc-ad is 2.1 s (its 30-min baseline 0.3 s); error rate of svc-ah is 3.0% (its 30-min baseline 0.4%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:15.994701+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:15.994729+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:16.002766+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:16.041656+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-12d726f7] |
| 2026-12-02T16:18:16.070332+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-5eebc0c0] |
| 2026-12-02T16:18:16.082429+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-b4ebc75c] |
| 2026-12-02T16:18:16.096110+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:16.160954+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ah', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-03f21bee] |
| 2026-12-02T16:18:16.200012+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-c594bce7] |
| 2026-12-02T16:18:16.212114+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ad', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-36df02d9] |
| 2026-12-02T16:18:16.274438+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ad', 'window_minutes': 3}) -> ok [ev-service_health-718d0fab] |
| 2026-12-02T16:18:16.292606+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ao (confidence high) |
| 2026-12-02T16:18:16.292691+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-12d726f7` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ad: error_rate up 0.000 -> 0.500; p95 up 320 -> 2100 ms", "svc-ah: error_rate up 0.004 -> 0.030", "svc-ao: no traffic no... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-overview-12d726f7.json`) |
| `ev-resource_overview-5eebc0c0` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-resource_overview-5eebc0c0.json`) |
| `ev-log_overview-b4ebc75c` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:16' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:16' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ad", "severity": "ERROR", "message": "failed to charge card: could not charge the card: rpc error: code = Unavailable", "co... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-log_overview-b4ebc75c.json`) |
| `ev-search_traces-03f21bee` | `jaeger` | `svc-ah` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z"}` | calls_with_no_response_from: {"svc-ao": 8} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-search_traces-03f21bee.json`) |
| `ev-search_traces-c594bce7` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:16Z", "query.start_time_max": "2026-12-02T16:18:16Z"}` | calls_with_no_response_from: {"svc-ao": 8} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-search_traces-c594bce7.json`) |
| `ev-query_logs-36df02d9` | `opensearch` | `svc-ad` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ad' and `@timestamp` >= '2026-12-02 16:15:16' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | failed to charge card: could not charge the card: rpc error: code = Unavailable (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-query_logs-36df02d9.json`) |
| `ev-service_health-718d0fab` | `derived` | `svc-ad` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.5, "p95_latency_ms": 2100.0, "container_cpu": 55.0, "container_memory": [{"__name__": "container_memory_usage_... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-payment-unreachable\evidence\ev-service_health-718d0fab.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-12d726f7`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-12d726f7`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-12d726f7`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-5eebc0c0`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-5eebc0c0`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-5eebc0c0`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-03f21bee`: <http://localhost:8080/jaeger/ui/trace/2e02ad30f3c25f224f6c297e928acbe7>
- `ev-search_traces-03f21bee`: <http://localhost:8080/jaeger/ui/trace/4a5e437c97e217d329c2180a0543915d>
- `ev-search_traces-03f21bee`: <http://localhost:8080/jaeger/ui/trace/697fdb95da1267ed612a978bba7fd13a>
- `ev-search_traces-c594bce7`: <http://localhost:8080/jaeger/ui/trace/2e02ad30f3c25f224f6c297e928acbe7>
- `ev-search_traces-c594bce7`: <http://localhost:8080/jaeger/ui/trace/4a5e437c97e217d329c2180a0543915d>
- `ev-search_traces-c594bce7`: <http://localhost:8080/jaeger/ui/trace/697fdb95da1267ed612a978bba7fd13a>

## 4. Diagnosis
- **Suspected Component**: `svc-ao`
- **Suspected Root Cause**: failing spans originate here in 8 trace(s) (searched from svc-ah); 8 call(s) to it got no response (searched from svc-ah); failing spans originate here in 8 trace(s) (searched from svc-ad)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-12d726f7`, `ev-search_traces-03f21bee`, `ev-search_traces-c594bce7`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect svc-ao

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- No fix proposed: restart_service may not target 'svc-ao' (Action API allowlist)
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.