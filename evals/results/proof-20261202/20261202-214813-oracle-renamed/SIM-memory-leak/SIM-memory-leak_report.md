# Incident Response Report: SIM-memory-leak

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:17.699140+00:00`  
**Observation Window**: `2026-12-02T16:15:17.699140+00:00` to `2026-12-02T16:18:17.699140+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of svc-ad is 1.7 s (its 30-min baseline 0.3 s); p95 latency of svc-af is 1.4 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:17.705762+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:17.705781+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:17.714270+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:17.762614+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-2e3fbe55] |
| 2026-12-02T16:18:17.785145+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-28834a29] |
| 2026-12-02T16:18:17.796700+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-a8480ee6] |
| 2026-12-02T16:18:17.813441+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:17.844513+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-72a4354f] |
| 2026-12-02T16:18:17.865816+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-af', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-b8b2b26c] |
| 2026-12-02T16:18:17.876027+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-af', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-b3086d9a] |
| 2026-12-02T16:18:17.946971+00:00 | `INVESTIGATING` | service_health({'service': 'svc-af', 'window_minutes': 3}) -> ok [ev-service_health-c15dcd2b] |
| 2026-12-02T16:18:17.960604+00:00 | `DIAGNOSED` | Diagnosis validated: svc-af (confidence high) |
| 2026-12-02T16:18:17.960691+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.3s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-2e3fbe55` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-af: p95 up 45 -> 1400 ms", "svc-ad: p95 up 320 -> 1700 ms"] (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-overview-2e3fbe55.json`) |
| `ev-resource_overview-28834a29` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | svc-af: memory 93% of limit, up from 62% in the prior window (prior peak 66%), memory grew 25% over the window (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-resource_overview-28834a29.json`) |
| `ev-log_overview-a8480ee6` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:17' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:17' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-al", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m": 54, "f... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-log_overview-a8480ee6.json`) |
| `ev-search_traces-72a4354f` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z"}` | {"traces_scanned": 14, "error_origin_counts": {}, "latency_origin_counts": {"svc-af": 5}, "edges": {"svc-ai -> svc-ah": 14, "svc-ah -> svc-ad": 14, "svc-ad -... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-search_traces-72a4354f.json`) |
| `ev-search_traces-b8b2b26c` | `jaeger` | `svc-af` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-af", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-af", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:17Z", "query.start_time_max": "2026-12-02T16:18:17Z"}` | {"traces_scanned": 8, "error_origin_counts": {}, "latency_origin_counts": {"svc-af": 5}, "edges": {"svc-ai -> svc-ah": 8, "svc-ah -> svc-ad": 8, "svc-ad -> s... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-search_traces-b8b2b26c.json`) |
| `ev-query_logs-b3086d9a` | `opensearch` | `svc-af` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-af' and `@timestamp` >= '2026-12-02 16:15:17' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-query_logs-b3086d9a.json`) |
| `ev-service_health-c15dcd2b` | `derived` | `svc-af` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.0, "p95_latency_ms": 1400.0, "container_cpu": 6.0, "container_memory": [{"__name__": "container_memory_usage_t... (`evals\results\proof-20261202\20261202-214813-oracle-renamed\SIM-memory-leak\evidence\ev-service_health-c15dcd2b.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-2e3fbe55`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-2e3fbe55`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-2e3fbe55`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-28834a29`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-28834a29`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-28834a29`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-72a4354f`: <http://localhost:8080/jaeger/ui/trace/d337a95fb551099068ed59e756cd3315>
- `ev-search_traces-72a4354f`: <http://localhost:8080/jaeger/ui/trace/bc0555773ee6ea8536a788baa78280c3>
- `ev-search_traces-72a4354f`: <http://localhost:8080/jaeger/ui/trace/1cf1f1db20f6bf6bc1446ca35f72d062>
- `ev-search_traces-b8b2b26c`: <http://localhost:8080/jaeger/ui/trace/d337a95fb551099068ed59e756cd3315>
- `ev-search_traces-b8b2b26c`: <http://localhost:8080/jaeger/ui/trace/bc0555773ee6ea8536a788baa78280c3>
- `ev-search_traces-b8b2b26c`: <http://localhost:8080/jaeger/ui/trace/1cf1f1db20f6bf6bc1446ca35f72d062>

## 4. Diagnosis
- **Suspected Component**: `svc-af`
- **Suspected Root Cause**: resources: memory 93% of limit, up from 62% in the prior window (prior peak 66%); memory grew 25% over the window; svc-af: p95 up 45 -> 1400 ms; svc-af "email.Handle": p95 up 45 -> 1400 ms (now 0.300 req/s, error_rate 0.000, p95 1400 ms)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-2e3fbe55`, `ev-resource_overview-28834a29`, `ev-search_traces-72a4354f`, `ev-search_traces-b8b2b26c`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect svc-af

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- No fix proposed: restart_service may not target 'svc-af' (Action API allowlist)
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.