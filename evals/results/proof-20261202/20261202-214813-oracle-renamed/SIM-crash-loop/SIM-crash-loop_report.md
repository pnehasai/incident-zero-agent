# Incident Response Report: SIM-crash-loop

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:15.287944+00:00`  
**Observation Window**: `2026-12-02T16:15:15.287944+00:00` to `2026-12-02T16:18:15.287944+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ah is 6.0% (its 30-min baseline 0.4%); p95 latency of svc-ah is 1.3 s (its 30-min baseline 0.1 s); error rate of svc-ai is 5.0% (its 30-min baseline 0.4%); p95 latency of svc-ai is 1.4 s (its 30-min baseline 0.2 s); error rate of svc-at is 30.0% (its 30-min baseline 0.0%); p95 latency of svc-at is 1.6 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:15.291460+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:15.291475+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:15.298267+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:15.340087+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-3ba9d1d9] |
| 2026-12-02T16:18:15.360158+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-c802cb05] |
| 2026-12-02T16:18:15.367945+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-cf8301ed] |
| 2026-12-02T16:18:15.377235+00:00 | `INVESTIGATING` | Model requested 5 tool call(s): oracle policy |
| 2026-12-02T16:18:15.412769+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ai', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-b0600bc4] |
| 2026-12-02T16:18:15.425026+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-at', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-3f6914df] |
| 2026-12-02T16:18:15.457237+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ah', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-e226b1dd] |
| 2026-12-02T16:18:15.462990+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-at', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-bede6da7] |
| 2026-12-02T16:18:15.502893+00:00 | `INVESTIGATING` | service_health({'service': 'svc-at', 'window_minutes': 3}) -> ok [ev-service_health-9794e685] |
| 2026-12-02T16:18:15.514536+00:00 | `DIAGNOSED` | Diagnosis validated: svc-at (confidence high) |
| 2026-12-02T16:18:15.514617+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 8 tool calls, 0.2s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-3ba9d1d9` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-at: error_rate up 0.000 -> 0.300; p95 up 25 -> 1600 ms; traffic down 1.50 -> 0.60 req/s", "svc-ah: error_rate up 0.004 -... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-overview-3ba9d1d9.json`) |
| `ev-resource_overview-c802cb05` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | svc-at: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit, memory 88% of limit, up from 50% ... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-resource_overview-c802cb05.json`) |
| `ev-log_overview-cf8301ed` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:15' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:15' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ah", "severity": "ERROR", "message": "failed to get recommendations: rpc error: code = Unavailable", "count_now": 12, "coun... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-log_overview-cf8301ed.json`) |
| `ev-search_traces-b0600bc4` | `jaeger` | `svc-ai` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ai", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ai", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z"}` | calls_with_no_response_from: {"svc-at": 5} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-search_traces-b0600bc4.json`) |
| `ev-search_traces-3f6914df` | `jaeger` | `svc-at` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-at", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-at", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z"}` | {"traces_scanned": 6, "error_origin_counts": {}, "latency_origin_counts": {"svc-at (unexplained)": 3}, "edges": {"svc-ai -> svc-ah": 6, "svc-ah -> svc-at": 6... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-search_traces-3f6914df.json`) |
| `ev-search_traces-e226b1dd` | `jaeger` | `svc-ah` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ah", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:15Z", "query.start_time_max": "2026-12-02T16:18:15Z"}` | calls_with_no_response_from: {"svc-at": 5} (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-search_traces-e226b1dd.json`) |
| `ev-query_logs-bede6da7` | `opensearch` | `svc-at` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-at' and `@timestamp` >= '2026-12-02 16:15:15' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-query_logs-bede6da7.json`) |
| `ev-service_health-9794e685` | `derived` | `svc-at` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.6, "error_rate": 0.3, "p95_latency_ms": 1600.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-crash-loop\evidence\ev-service_health-9794e685.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-3ba9d1d9`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3ba9d1d9`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3ba9d1d9`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-c802cb05`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-c802cb05`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-c802cb05`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-b0600bc4`: <http://localhost:8080/jaeger/ui/trace/65993af60b6068286f67e9b3edb98510>
- `ev-search_traces-b0600bc4`: <http://localhost:8080/jaeger/ui/trace/2c522075ac600a2713d1c068a8b6a4f5>
- `ev-search_traces-b0600bc4`: <http://localhost:8080/jaeger/ui/trace/339f28144225b65af553681b4a8f8bc4>
- `ev-search_traces-3f6914df`: <http://localhost:8080/jaeger/ui/trace/71e21809aa405cd2c44a3446f8d8775e>
- `ev-search_traces-3f6914df`: <http://localhost:8080/jaeger/ui/trace/46432f351bd9ff464967c423841d2f47>
- `ev-search_traces-3f6914df`: <http://localhost:8080/jaeger/ui/trace/180307db14111a356602dabad3eef904>
- `ev-search_traces-e226b1dd`: <http://localhost:8080/jaeger/ui/trace/65993af60b6068286f67e9b3edb98510>
- `ev-search_traces-e226b1dd`: <http://localhost:8080/jaeger/ui/trace/2c522075ac600a2713d1c068a8b6a4f5>
- `ev-search_traces-e226b1dd`: <http://localhost:8080/jaeger/ui/trace/339f28144225b65af553681b4a8f8bc4>

## 4. Diagnosis
- **Suspected Component**: `svc-at`
- **Suspected Root Cause**: resources: CRASH LOOP: 4 restarts in the last 30 min (uptime now 95s); memory 88% and rising 20.0 MB/min, ~3 min to its limit; memory 88% of limit, up from 50% in the prio; failing spans originate here in 5 trace(s) (searched from svc-ai); 5 call(s) to it got no response (searched from svc-ai)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-3ba9d1d9`, `ev-resource_overview-c802cb05`, `ev-search_traces-3f6914df`, `ev-search_traces-b0600bc4`, `ev-search_traces-e226b1dd`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect svc-at

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- No fix proposed: restart_service may not target 'svc-at' (Action API allowlist)
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.