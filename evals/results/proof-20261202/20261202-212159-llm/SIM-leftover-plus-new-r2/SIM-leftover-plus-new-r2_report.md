# Incident Response Report: SIM-leftover-plus-new-r2

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:06:25.966556+00:00`  
**Observation Window**: `2026-12-02T16:03:25.966556+00:00` to `2026-12-02T16:06:25.966556+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 30.0% (its 30-min baseline 0.0%); error rate of frontend is 2.5% (its 30-min baseline 0.4%); error rate of payment is 30.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:06:29.537001+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:06:29.537021+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:06:47.273745+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:06:47.337785+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-88824571] |
| 2026-12-02T16:06:47.362833+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-dd89beae] |
| 2026-12-02T16:06:47.380332+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-c708722d] |
| 2026-12-02T16:06:49.000932+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:06:49.095882+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-31dbc3c4] |
| 2026-12-02T16:06:49.147918+00:00 | `INVESTIGATING` | search_traces({'service': 'payment', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-88b9520d] |
| 2026-12-02T16:06:50.792936+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:06:50.807966+00:00 | `INVESTIGATING` | query_logs({'service': 'payment', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-d1a0ceae] |
| 2026-12-02T16:06:54.287824+00:00 | `DIAGNOSED` | Diagnosis validated: payment (confidence high) |
| 2026-12-02T16:06:54.287893+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 6 tool calls, 24.8s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-88824571` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.300", "payment: error_rate up 0.000 -> 0.300", "frontend: error_rate up 0.004 -> 0.025"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-overview-88824571.json`) |
| `ev-resource_overview-dd89beae` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-resource_overview-dd89beae.json`) |
| `ev-log_overview-c708722d` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:03:47' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:33:47' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "payment", "severity": "ERROR", "message": "Payment request failed. Invalid token.", "count_now": 14, "count_last_33m": 84, "fir... (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-log_overview-c708722d.json`) |
| `ev-search_traces-31dbc3c4` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:03:49Z", "query.start_time_max": "2026-12-02T16:06:49Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:03:49Z", "query.start_time_max": "2026-12-02T16:06:49Z"}` | error_origin_counts: {"payment": 6, "cart": 2} (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-search_traces-31dbc3c4.json`) |
| `ev-search_traces-88b9520d` | `jaeger` | `payment` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:03:49Z", "query.start_time_max": "2026-12-02T16:06:49Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "payment", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:03:49Z", "query.start_time_max": "2026-12-02T16:06:49Z"}` | error_origin_counts: {"payment": 6} (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-search_traces-88b9520d.json`) |
| `ev-query_logs-d1a0ceae` | `opensearch` | `payment` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'payment' and `@timestamp` >= '2026-12-02 16:03:50' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | Payment request failed. Invalid token. (`evals\results\proof-20261202\20261202-212159-llm\SIM-leftover-plus-new-r2\evidence\ev-query_logs-d1a0ceae.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-88824571`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-88824571`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-88824571`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-dd89beae`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-dd89beae`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-dd89beae`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-31dbc3c4`: <http://localhost:8080/jaeger/ui/trace/f680979a4209ca2489bac8cf1615809f>
- `ev-search_traces-31dbc3c4`: <http://localhost:8080/jaeger/ui/trace/3394675c1b0a27f6dcb9eaedea1166ae>
- `ev-search_traces-31dbc3c4`: <http://localhost:8080/jaeger/ui/trace/ab49c1205ab285792d902cc668c4a7a0>
- `ev-search_traces-88b9520d`: <http://localhost:8080/jaeger/ui/trace/3394675c1b0a27f6dcb9eaedea1166ae>
- `ev-search_traces-88b9520d`: <http://localhost:8080/jaeger/ui/trace/e07eadaf22a5eba411960106567ac707>
- `ev-search_traces-88b9520d`: <http://localhost:8080/jaeger/ui/trace/6892bb2e2ee8e2988f15159340b536c2>

## 4. Diagnosis
- **Suspected Component**: `payment`
- **Suspected Root Cause**: payment error rate rose to 30.0% with error logs 'Payment request failed. Invalid token.', causing checkout and frontend failures.
- **Confidence**: `high`
- **Uncertainty / Notes**: Why payment tokens are invalid (whether client payload or token verification keys changed).
- **Supporting Evidence**: `ev-overview-88824571`, `ev-log_overview-c708722d`, `ev-search_traces-31dbc3c4`, `ev-query_logs-d1a0ceae`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: cart - Can't access cart storage error logs
- **Next Step**: Inspect payment service configuration and token validation logic.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.