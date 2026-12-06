# Incident Response Report: SIM-memory-leak

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:16:58.568830+00:00`  
**Observation Window**: `2026-12-02T16:13:58.568830+00:00` to `2026-12-02T16:16:58.568830+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: p95 latency of svc-ad is 1.7 s (its 30-min baseline 0.3 s); p95 latency of svc-af is 1.4 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:17:03.966828+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:17:03.966849+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:17:12.149689+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:17:12.204118+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-3a1de828] |
| 2026-12-02T16:17:12.242198+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-3e97f8ee] |
| 2026-12-02T16:17:12.253797+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-69445b68] |
| 2026-12-02T16:17:13.607738+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:17:13.636505+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-5e36573f] |
| 2026-12-02T16:17:13.656433+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-af', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-d5636219] |
| 2026-12-02T16:17:13.664521+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-af', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> empty [ev-query_logs-1175e3fb] |
| 2026-12-02T16:17:15.541404+00:00 | `INVESTIGATING` | Model requested 1 tool call(s):  |
| 2026-12-02T16:17:15.548580+00:00 | `INVESTIGATING` | query_metrics({'service': 'svc-af', 'metric': 'container_memory', 'window_minutes': 3}) -> ok [ev-query_metrics-45996050] |
| 2026-12-02T16:17:18.734297+00:00 | `DIAGNOSED` | Diagnosis validated: svc-af (confidence high) |
| 2026-12-02T16:17:18.734390+00:00 | `DIAGNOSED` | Finished: diagnosed; 4 model calls, 7 tool calls, 14.8s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-3a1de828` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-af: p95 up 45 -> 1400 ms", "svc-ad: p95 up 320 -> 1700 ms"] (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-overview-3a1de828.json`) |
| `ev-resource_overview-3e97f8ee` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | svc-af: memory 93% of limit, up from 62% in the prior window (prior peak 66%), memory grew 25% over the window (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-resource_overview-3e97f8ee.json`) |
| `ev-log_overview-69445b68` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:14:12' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:44:12' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-al", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m": 54, "f... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-log_overview-69445b68.json`) |
| `ev-search_traces-5e36573f` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:14:13Z", "query.start_time_max": "2026-12-02T16:17:13Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:14:13Z", "query.start_time_max": "2026-12-02T16:17:13Z"}` | {"traces_scanned": 14, "error_origin_counts": {}, "latency_origin_counts": {"svc-af": 5}, "edges": {"svc-ai -> svc-ah": 14, "svc-ah -> svc-ad": 14, "svc-ad -... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-search_traces-5e36573f.json`) |
| `ev-search_traces-d5636219` | `jaeger` | `svc-af` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-af", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:14:13Z", "query.start_time_max": "2026-12-02T16:17:13Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-af", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:14:13Z", "query.start_time_max": "2026-12-02T16:17:13Z"}` | {"traces_scanned": 8, "error_origin_counts": {}, "latency_origin_counts": {"svc-af": 5}, "edges": {"svc-ai -> svc-ah": 8, "svc-ah -> svc-ad": 8, "svc-ad -> s... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-search_traces-d5636219.json`) |
| `ev-query_logs-1175e3fb` | `opensearch` | `svc-af` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-af' and `@timestamp` >= '2026-12-02 16:14:13' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-query_logs-1175e3fb.json`) |
| `ev-query_metrics-45996050` | `prometheus` | `svc-af` | `ok` | `query_metrics: {__name__=~"container_memory_(usage_total\|percent\|rss).*",container_name="svc-af"}` | series: [{"__name__": "container_memory_usage_total_bytes", "value": 280000000.0}, {"__name__": "container_memory_percent_ratio", "value": 93.0}] (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-memory-leak\evidence\ev-query_metrics-45996050.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-3a1de828`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3a1de828`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-3a1de828`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-3e97f8ee`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-3e97f8ee`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-3e97f8ee`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-5e36573f`: <http://localhost:8080/jaeger/ui/trace/327031911d0d75eccf54472a864a817f>
- `ev-search_traces-5e36573f`: <http://localhost:8080/jaeger/ui/trace/4477859be74ca70ebdca3ca5a7d313a1>
- `ev-search_traces-5e36573f`: <http://localhost:8080/jaeger/ui/trace/67dbcf7453a3c7077e6c37f38fa7c7fa>
- `ev-search_traces-d5636219`: <http://localhost:8080/jaeger/ui/trace/327031911d0d75eccf54472a864a817f>
- `ev-search_traces-d5636219`: <http://localhost:8080/jaeger/ui/trace/4477859be74ca70ebdca3ca5a7d313a1>
- `ev-search_traces-d5636219`: <http://localhost:8080/jaeger/ui/trace/67dbcf7453a3c7077e6c37f38fa7c7fa>
- `ev-query_metrics-45996050`: <http://localhost:9090/query?g0.expr=%7B__name__%3D~%22container_memory_%28usage_total%7Cpercent%7Crss%29.%2A%22%2Ccontainer_name%3D%22svc-af%22%7D&g0.tab=table>

## 4. Diagnosis
- **Suspected Component**: `svc-af`
- **Suspected Root Cause**: Memory usage of svc-af reached 93% of limit (growing 25% over the window, up from 62%), causing p95 latency to spike to 1400 ms (from 45 ms) which in turn slowed down its caller svc-ad.
- **Confidence**: `high`
- **Uncertainty / Notes**: Exact code path or object allocation causing the memory accumulation in svc-af.
- **Supporting Evidence**: `ev-overview-3a1de828`, `ev-resource_overview-3e97f8ee`, `ev-search_traces-5e36573f`, `ev-query_metrics-45996050`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: also active: svc-al - old connection refused errors in log (started earlier)
- **Next Step**: Inspect memory allocation profiling and GC metrics for svc-af to identify the source of the memory growth.

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- No fix proposed: restart_service may not target 'svc-af' (Action API allowlist)
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.