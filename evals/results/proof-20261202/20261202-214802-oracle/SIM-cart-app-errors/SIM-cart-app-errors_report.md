# Incident Response Report: SIM-cart-app-errors

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:04.951553+00:00`  
**Observation Window**: `2026-12-02T16:15:04.951553+00:00` to `2026-12-02T16:18:04.951553+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of cart is 12.0% (its 30-min baseline 0.0%); error rate of checkout is 30.0% (its 30-min baseline 0.0%); error rate of frontend is 4.0% (its 30-min baseline 0.4%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:04.954759+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:04.954774+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:04.963999+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:05.008174+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-9131d654] |
| 2026-12-02T16:18:05.030545+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-de97d7c1] |
| 2026-12-02T16:18:05.044783+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-7f3155a8] |
| 2026-12-02T16:18:05.062749+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:05.097726+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-715136e6] |
| 2026-12-02T16:18:05.122926+00:00 | `INVESTIGATING` | search_traces({'service': 'cart', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-713a45bc] |
| 2026-12-02T16:18:05.131649+00:00 | `INVESTIGATING` | query_logs({'service': 'cart', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-9de544e7] |
| 2026-12-02T16:18:05.193209+00:00 | `INVESTIGATING` | service_health({'service': 'cart', 'window_minutes': 3}) -> ok [ev-service_health-cac7b25e] |
| 2026-12-02T16:18:05.209935+00:00 | `DIAGNOSED` | Diagnosis validated: cart (confidence high) |
| 2026-12-02T16:18:05.210010+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-9131d654` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.300", "cart: error_rate up 0.000 -> 0.120", "frontend: error_rate up 0.004 -> 0.040"] (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-overview-9131d654.json`) |
| `ev-resource_overview-de97d7c1` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-resource_overview-de97d7c1.json`) |
| `ev-log_overview-7f3155a8` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:05' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:05' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "cart", "severity": "ERROR", "message": "Can't access cart storage", "count_now": 20, "count_last_33m": 120, "first_seen_min_ago... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-log_overview-7f3155a8.json`) |
| `ev-search_traces-715136e6` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z"}` | error_origin_counts: {"cart": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-search_traces-715136e6.json`) |
| `ev-search_traces-713a45bc` | `jaeger` | `cart` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "cart", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "cart", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z"}` | error_origin_counts: {"cart": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-search_traces-713a45bc.json`) |
| `ev-query_logs-9de544e7` | `opensearch` | `cart` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'cart' and `@timestamp` >= '2026-12-02 16:15:05' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | Can't access cart storage (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-query_logs-9de544e7.json`) |
| `ev-service_health-cac7b25e` | `derived` | `cart` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 2.0, "error_rate": 0.12, "p95_latency_ms": 14.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_to... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-cart-app-errors\evidence\ev-service_health-cac7b25e.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-9131d654`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9131d654`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9131d654`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-de97d7c1`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-de97d7c1`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-de97d7c1`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-715136e6`: <http://localhost:8080/jaeger/ui/trace/7f13f8b161afeb5cf57189a1e7e9862c>
- `ev-search_traces-715136e6`: <http://localhost:8080/jaeger/ui/trace/875c74551bd7ef9e8a8e5d40b87ac0f7>
- `ev-search_traces-715136e6`: <http://localhost:8080/jaeger/ui/trace/cc7044ad52b75ee0425d98c6c2a3a949>
- `ev-search_traces-713a45bc`: <http://localhost:8080/jaeger/ui/trace/7f13f8b161afeb5cf57189a1e7e9862c>
- `ev-search_traces-713a45bc`: <http://localhost:8080/jaeger/ui/trace/875c74551bd7ef9e8a8e5d40b87ac0f7>
- `ev-search_traces-713a45bc`: <http://localhost:8080/jaeger/ui/trace/cc7044ad52b75ee0425d98c6c2a3a949>

## 4. Diagnosis
- **Suspected Component**: `cart`
- **Suspected Root Cause**: failing spans originate here in 6 trace(s) (searched from checkout); failing spans originate here in 6 trace(s) (searched from cart); cart: error_rate up 0.000 -> 0.120
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-log_overview-7f3155a8`, `ev-overview-9131d654`, `ev-query_logs-9de544e7`, `ev-search_traces-713a45bc`, `ev-search_traces-715136e6`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect cart

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.