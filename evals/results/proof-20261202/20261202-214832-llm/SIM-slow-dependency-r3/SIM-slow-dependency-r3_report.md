# Incident Response Report: SIM-slow-dependency-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:19:28.114204+00:00`  
**Observation Window**: `2026-12-02T16:16:28.114204+00:00` to `2026-12-02T16:19:28.114204+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 4.5 s (its 30-min baseline 0.3 s); p95 latency of frontend is 1.8 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 3.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 2.5 s (its 30-min baseline 0.2 s); p95 latency of shipping is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:19:31.678423+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:19:31.678440+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:19:39.093960+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:19:39.147362+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-59e127a8] |
| 2026-12-02T16:19:39.181850+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-bee3f579] |
| 2026-12-02T16:19:39.195272+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-6f0d70b4] |
| 2026-12-02T16:19:41.859332+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:19:41.910809+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-c3ca8600] |
| 2026-12-02T16:19:41.957258+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-937eed7f] |
| 2026-12-02T16:19:41.994599+00:00 | `INVESTIGATING` | search_traces({'service': 'shipping', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-0e2999e5] |
| 2026-12-02T16:19:43.456974+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:19:43.507388+00:00 | `INVESTIGATING` | query_logs({'service': 'shipping', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-68e17c5f] |
| 2026-12-02T16:19:47.255481+00:00 | `DIAGNOSED` | Diagnosis validated: shipping (confidence high) |
| 2026-12-02T16:19:47.255685+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 7 tool calls, 15.6s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-59e127a8` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["frontend-proxy: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "shipping: p95 up 30 -> 4200 ms", "checkout: p95 up 32... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-overview-59e127a8.json`) |
| `ev-resource_overview-bee3f579` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-resource_overview-bee3f579.json`) |
| `ev-log_overview-6f0d70b4` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:16:39' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:46:39' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-log_overview-6f0d70b4.json`) |
| `ev-search_traces-c3ca8600` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-search_traces-c3ca8600.json`) |
| `ev-search_traces-937eed7f` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-search_traces-937eed7f.json`) |
| `ev-search_traces-0e2999e5` | `jaeger` | `shipping` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:16:41Z", "query.start_time_max": "2026-12-02T16:19:41Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-search_traces-0e2999e5.json`) |
| `ev-query_logs-68e17c5f` | `opensearch` | `shipping` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'shipping' and `@timestamp` >= '2026-12-02 16:16:43' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214832-llm\SIM-slow-dependency-r3\evidence\ev-query_logs-68e17c5f.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-59e127a8`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-59e127a8`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-59e127a8`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-bee3f579`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-bee3f579`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-bee3f579`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-c3ca8600`: <http://localhost:8080/jaeger/ui/trace/9ce96c0595d3b6ac262ca8701d84dac8>
- `ev-search_traces-c3ca8600`: <http://localhost:8080/jaeger/ui/trace/46d935d49654c26df12fc685d38b65d0>
- `ev-search_traces-c3ca8600`: <http://localhost:8080/jaeger/ui/trace/ffb5b1efbe0acfc9c0b3e136de7dceb9>
- `ev-search_traces-937eed7f`: <http://localhost:8080/jaeger/ui/trace/9ce96c0595d3b6ac262ca8701d84dac8>
- `ev-search_traces-937eed7f`: <http://localhost:8080/jaeger/ui/trace/46d935d49654c26df12fc685d38b65d0>
- `ev-search_traces-937eed7f`: <http://localhost:8080/jaeger/ui/trace/ffb5b1efbe0acfc9c0b3e136de7dceb9>
- `ev-search_traces-0e2999e5`: <http://localhost:8080/jaeger/ui/trace/9ce96c0595d3b6ac262ca8701d84dac8>
- `ev-search_traces-0e2999e5`: <http://localhost:8080/jaeger/ui/trace/46d935d49654c26df12fc685d38b65d0>
- `ev-search_traces-0e2999e5`: <http://localhost:8080/jaeger/ui/trace/ffb5b1efbe0acfc9c0b3e136de7dceb9>

## 4. Diagnosis
- **Suspected Component**: `shipping`
- **Suspected Root Cause**: shipping p95 latency increased from 30 ms to 4200 ms (shipping.Handle taking ~4004 ms), causing upstream checkout requests to time out and frontend-proxy to return 504 errors.
- **Confidence**: `high`
- **Uncertainty / Notes**: Telemetry cannot determine why shipping service handle execution is slow.
- **Supporting Evidence**: `ev-overview-59e127a8`, `ev-search_traces-c3ca8600`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: checkout - p95 latency increased to 4500 ms due to waiting on shipping
- **Next Step**: Inspect shipping service code or downstream calls within shipping operation.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.