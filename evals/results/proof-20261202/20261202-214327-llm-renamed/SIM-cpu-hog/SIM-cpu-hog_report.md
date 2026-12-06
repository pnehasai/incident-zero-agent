# Incident Response Report: SIM-cpu-hog

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:14:14.822575+00:00`  
**Observation Window**: `2026-12-02T16:11:14.822575+00:00` to `2026-12-02T16:14:14.822575+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: CPU of svc-ab is 390% of a core (its 30-min average 6%); p95 latency of svc-ab is 1.5 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:14:19.025435+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:14:19.025457+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:14:38.094100+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:14:38.147305+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-52c2f665] |
| 2026-12-02T16:14:38.176465+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-1780e6a8] |
| 2026-12-02T16:14:38.195412+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-1986112f] |
| 2026-12-02T16:14:44.810109+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:14:44.841135+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ab', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-498e3692] |
| 2026-12-02T16:14:44.851535+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ab', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-bfcff530] |
| 2026-12-02T16:14:44.919142+00:00 | `INVESTIGATING` | service_health({'service': 'svc-ab', 'window_minutes': 3}) -> ok [ev-service_health-972a6407] |
| 2026-12-02T16:14:48.207383+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:14:48.215272+00:00 | `INVESTIGATING` | query_metrics({'service': 'svc-ab', 'metric': 'container_cpu', 'window_minutes': 3}) -> ok [ev-query_metrics-f67137fb] |
| 2026-12-02T16:14:48.227330+00:00 | `INVESTIGATING` | query_metrics({'service': 'svc-ab', 'metric': 'p95_latency_ms', 'window_minutes': 3}) -> ok [ev-query_metrics-7a5b3b84] |
| 2026-12-02T16:14:50.205855+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ab (confidence high) |
| 2026-12-02T16:14:50.205944+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 8 tool calls, 31.2s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-52c2f665` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ab: p95 up 7 -> 1500 ms", "svc-ah: p95 up 130 -> 420 ms"] (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-overview-52c2f665.json`) |
| `ev-resource_overview-1780e6a8` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | svc-ab: cpu 390% is 65.0x its prior-window average (6.0%), cpu 390% is 65.0x the fleet median (6.0%) (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-resource_overview-1780e6a8.json`) |
| `ev-log_overview-1986112f` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:11:38' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:41:38' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-al", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m": 54, "f... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-log_overview-1986112f.json`) |
| `ev-search_traces-498e3692` | `jaeger` | `svc-ab` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ab", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:11:44Z", "query.start_time_max": "2026-12-02T16:14:44Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ab", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:11:44Z", "query.start_time_max": "2026-12-02T16:14:44Z"}` | {"traces_scanned": 9, "error_origin_counts": {}, "latency_origin_counts": {"svc-ab": 6}, "edges": {"svc-ai -> svc-ah": 9, "svc-ah -> svc-ab": 9}, "patterns":... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-search_traces-498e3692.json`) |
| `ev-query_logs-bfcff530` | `opensearch` | `svc-ab` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ab' and `@timestamp` >= '2026-12-02 16:11:44' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-query_logs-bfcff530.json`) |
| `ev-service_health-972a6407` | `derived` | `svc-ab` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 1.5, "error_rate": 0.0, "p95_latency_ms": 1500.0, "container_cpu": 390.0, "container_memory": [{"__name__": "container_memory_usage... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-service_health-972a6407.json`) |
| `ev-query_metrics-f67137fb` | `prometheus` | `svc-ab` | `ok` | `query_metrics: sum(rate(container_cpu_usage_nanoseconds_total{container_name="svc-ab"}[3m])) / 1e7` | value: 390.0 (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-query_metrics-f67137fb.json`) |
| `ev-query_metrics-7a5b3b84` | `prometheus` | `svc-ab` | `ok` | `query_metrics: histogram_quantile(0.95, sum by (le) (rate(traces_span_metrics_duration_milliseconds_bucket{service_name="svc-ab"}[3m])))` | value: 1500.0 (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-cpu-hog\evidence\ev-query_metrics-7a5b3b84.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-52c2f665`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-52c2f665`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-52c2f665`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-1780e6a8`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-1780e6a8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-1780e6a8`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-498e3692`: <http://localhost:8080/jaeger/ui/trace/4f410d9835a3cf40152bdd003c60223c>
- `ev-search_traces-498e3692`: <http://localhost:8080/jaeger/ui/trace/3d3344debee4888c328f7c38150aea38>
- `ev-search_traces-498e3692`: <http://localhost:8080/jaeger/ui/trace/0a55ac59313d43adc25c09c84a299b47>
- `ev-query_metrics-f67137fb`: <http://localhost:9090/query?g0.expr=sum%28rate%28container_cpu_usage_nanoseconds_total%7Bcontainer_name%3D%22svc-ab%22%7D%5B3m%5D%29%29+%2F+1e7&g0.tab=table>
- `ev-query_metrics-7a5b3b84`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%7Bservice_name%3D%22svc-ab%22%7D%5B3m%5D%29%29%29&g0.tab=table>

## 4. Diagnosis
- **Suspected Component**: `svc-ab`
- **Suspected Root Cause**: svc-ab experienced an extreme CPU spike to 390% of a core (65x its baseline), causing its p95 latency to jump from 7ms to 1500ms and impacting callers like svc-ah.
- **Confidence**: `high`
- **Uncertainty / Notes**: The exact internal code path or algorithmic trigger causing the CPU exhaustion in svc-ab cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-resource_overview-1780e6a8`, `ev-overview-52c2f665`, `ev-search_traces-498e3692`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: svc-ah - p95 latency increased from 130ms to 420ms due to downstream dependency svc-ab
- **Next Step**: Inspect svc-ab code or configuration for CPU-heavy processing loops or algorithmic bottlenecks during request handling.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- No fix proposed: restart_service may not target 'svc-ab' (Action API allowlist)
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.