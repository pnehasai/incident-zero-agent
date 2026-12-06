# Incident Response Report: SIM-leftover-plus-new

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:06.401541+00:00`  
**Observation Window**: `2026-12-02T16:15:06.401541+00:00` to `2026-12-02T16:18:06.401541+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 30.0% (its 30-min baseline 0.0%); error rate of frontend is 2.5% (its 30-min baseline 0.4%); error rate of payment is 30.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:06.405795+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:06.405812+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:06.419022+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:06.465979+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-231ff70f] |
| 2026-12-02T16:18:06.496814+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-6644fda9] |
| 2026-12-02T16:18:06.511315+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-99716ff3] |
| 2026-12-02T16:18:06.524206+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:06.549256+00:00 | `INVESTIGATING` | search_traces({'service': 'payment', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-9fa9115e] |
| 2026-12-02T16:18:06.622762+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-6c1f98a1] |
| 2026-12-02T16:18:06.639347+00:00 | `INVESTIGATING` | query_logs({'service': 'payment', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-08c9a5d6] |
| 2026-12-02T16:18:06.711885+00:00 | `INVESTIGATING` | service_health({'service': 'payment', 'window_minutes': 3}) -> ok [ev-service_health-8a48842b] |
| 2026-12-02T16:18:06.727359+00:00 | `DIAGNOSED` | Diagnosis validated: payment (confidence high) |
| 2026-12-02T16:18:06.727441+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-231ff70f` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.300", "payment: error_rate up 0.000 -> 0.300", "frontend: error_rate up 0.004 -> 0.025"] (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-overview-231ff70f.json`) |
| `ev-resource_overview-6644fda9` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-resource_overview-6644fda9.json`) |
| `ev-log_overview-99716ff3` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:06' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:06' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "payment", "severity": "ERROR", "message": "Payment request failed. Invalid token.", "count_now": 14, "count_last_33m": 84, "fir... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-log_overview-99716ff3.json`) |
| `ev-search_traces-9fa9115e` | `jaeger` | `payment` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z"}` | error_origin_counts: {"payment": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-search_traces-9fa9115e.json`) |
| `ev-search_traces-6c1f98a1` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z"}` | error_origin_counts: {"payment": 6, "cart": 2} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-search_traces-6c1f98a1.json`) |
| `ev-query_logs-08c9a5d6` | `opensearch` | `payment` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'payment' and `@timestamp` >= '2026-12-02 16:15:06' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | Payment request failed. Invalid token. (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-query_logs-08c9a5d6.json`) |
| `ev-service_health-8a48842b` | `derived` | `payment` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.3, "p95_latency_ms": 22.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_tot... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-leftover-plus-new\evidence\ev-service_health-8a48842b.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-231ff70f`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-231ff70f`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-231ff70f`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-6644fda9`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-6644fda9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-6644fda9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-9fa9115e`: <http://localhost:8080/jaeger/ui/trace/040e960b4181e5c14a81e7d644715666>
- `ev-search_traces-9fa9115e`: <http://localhost:8080/jaeger/ui/trace/5b36ed53a456b52345759cc7c74c1fd0>
- `ev-search_traces-9fa9115e`: <http://localhost:8080/jaeger/ui/trace/fd88217ce76d7b788724ac7f9602620d>
- `ev-search_traces-6c1f98a1`: <http://localhost:8080/jaeger/ui/trace/2f47dc796ecdc8a8495b7d7b5e921c68>
- `ev-search_traces-6c1f98a1`: <http://localhost:8080/jaeger/ui/trace/040e960b4181e5c14a81e7d644715666>
- `ev-search_traces-6c1f98a1`: <http://localhost:8080/jaeger/ui/trace/a13e59248600b90688810ecc256d120b>

## 4. Diagnosis
- **Suspected Component**: `payment`
- **Suspected Root Cause**: failing spans originate here in 6 trace(s) (searched from payment); failing spans originate here in 6 trace(s) (searched from checkout); payment: error_rate up 0.000 -> 0.300
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-log_overview-99716ff3`, `ev-overview-231ff70f`, `ev-query_logs-08c9a5d6`, `ev-search_traces-6c1f98a1`, `ev-search_traces-9fa9115e`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect payment

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.