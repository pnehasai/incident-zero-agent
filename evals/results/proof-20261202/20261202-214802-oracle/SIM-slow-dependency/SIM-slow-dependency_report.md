# Incident Response Report: SIM-slow-dependency

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:05.847447+00:00`  
**Observation Window**: `2026-12-02T16:15:05.847447+00:00` to `2026-12-02T16:18:05.847447+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of checkout is 4.5 s (its 30-min baseline 0.3 s); p95 latency of frontend is 1.8 s (its 30-min baseline 0.1 s); error rate of frontend-proxy is 3.0% (its 30-min baseline 0.4%); p95 latency of frontend-proxy is 2.5 s (its 30-min baseline 0.2 s); p95 latency of shipping is 4.2 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:05.851985+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:05.852087+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:05.861004+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:05.917062+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-5a29c4bc] |
| 2026-12-02T16:18:05.950067+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-78376112] |
| 2026-12-02T16:18:05.966767+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-83ffbae4] |
| 2026-12-02T16:18:05.980686+00:00 | `INVESTIGATING` | Model requested 5 tool call(s): oracle policy |
| 2026-12-02T16:18:06.032996+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-897fb1a1] |
| 2026-12-02T16:18:06.073962+00:00 | `INVESTIGATING` | search_traces({'service': 'shipping', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-4a9444e0] |
| 2026-12-02T16:18:06.140996+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend-proxy', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-9090b1b1] |
| 2026-12-02T16:18:06.149025+00:00 | `INVESTIGATING` | query_logs({'service': 'frontend-proxy', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-42284013] |
| 2026-12-02T16:18:06.237180+00:00 | `INVESTIGATING` | service_health({'service': 'frontend-proxy', 'window_minutes': 3}) -> ok [ev-service_health-b7481236] |
| 2026-12-02T16:18:06.266258+00:00 | `DIAGNOSED` | Diagnosis validated: shipping (confidence medium) |
| 2026-12-02T16:18:06.266340+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 8 tool calls, 0.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-5a29c4bc` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["frontend-proxy: error_rate up 0.004 -> 0.030; p95 up 160 -> 2500 ms", "shipping: p95 up 30 -> 4200 ms", "checkout: p95 up 32... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-overview-5a29c4bc.json`) |
| `ev-resource_overview-78376112` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-resource_overview-78376112.json`) |
| `ev-log_overview-83ffbae4` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:05' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:05' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-log_overview-83ffbae4.json`) |
| `ev-search_traces-897fb1a1` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-search_traces-897fb1a1.json`) |
| `ev-search_traces-4a9444e0` | `jaeger` | `shipping` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "shipping", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-search_traces-4a9444e0.json`) |
| `ev-search_traces-9090b1b1` | `jaeger` | `frontend-proxy` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend-proxy", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:06Z", "query.start_time_max": "2026-12-02T16:18:06Z"}` | error_origin_counts: {"frontend-proxy": 6} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-search_traces-9090b1b1.json`) |
| `ev-query_logs-42284013` | `opensearch` | `frontend-proxy` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'frontend-proxy' and `@timestamp` >= '2026-12-02 16:15:06' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-query_logs-42284013.json`) |
| `ev-service_health-b7481236` | `derived` | `frontend-proxy` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 6.0, "error_rate": 0.03, "p95_latency_ms": 2500.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-slow-dependency\evidence\ev-service_health-b7481236.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-5a29c4bc`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-5a29c4bc`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-5a29c4bc`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-78376112`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-78376112`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-78376112`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-897fb1a1`: <http://localhost:8080/jaeger/ui/trace/cd7801cf4b8c9d1932aae37de56d03d1>
- `ev-search_traces-897fb1a1`: <http://localhost:8080/jaeger/ui/trace/b2edff7b693946de8ecdceff4ef06b82>
- `ev-search_traces-897fb1a1`: <http://localhost:8080/jaeger/ui/trace/d6a0526f26fab625d83953d689acb84d>
- `ev-search_traces-4a9444e0`: <http://localhost:8080/jaeger/ui/trace/cd7801cf4b8c9d1932aae37de56d03d1>
- `ev-search_traces-4a9444e0`: <http://localhost:8080/jaeger/ui/trace/b2edff7b693946de8ecdceff4ef06b82>
- `ev-search_traces-4a9444e0`: <http://localhost:8080/jaeger/ui/trace/d6a0526f26fab625d83953d689acb84d>
- `ev-search_traces-9090b1b1`: <http://localhost:8080/jaeger/ui/trace/cd7801cf4b8c9d1932aae37de56d03d1>
- `ev-search_traces-9090b1b1`: <http://localhost:8080/jaeger/ui/trace/b2edff7b693946de8ecdceff4ef06b82>
- `ev-search_traces-9090b1b1`: <http://localhost:8080/jaeger/ui/trace/d6a0526f26fab625d83953d689acb84d>

## 4. Diagnosis
- **Suspected Component**: `shipping`
- **Suspected Root Cause**: shipping: p95 up 30 -> 4200 ms; shipping "shipping.Handle": p95 up 30 -> 4200 ms (now 0.600 req/s, error_rate 0.000, p95 4200 ms); slow path ends here in 10 trace(s) (time not explained by finished spans)
- **Confidence**: `medium`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-5a29c4bc`, `ev-search_traces-4a9444e0`, `ev-search_traces-897fb1a1`, `ev-search_traces-9090b1b1`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect shipping

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.