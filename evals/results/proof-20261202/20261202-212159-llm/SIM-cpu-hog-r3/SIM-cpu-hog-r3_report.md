# Incident Response Report: SIM-cpu-hog-r3

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:09:22.155005+00:00`  
**Observation Window**: `2026-12-02T16:06:22.155005+00:00` to `2026-12-02T16:09:22.155005+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: CPU of ad is 390% of a core (its 30-min average 6%); p95 latency of ad is 1.5 s (its 30-min baseline 0.0 s)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:09:25.154411+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:09:25.154439+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:09:26.621013+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:09:26.681854+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-39b99a5c] |
| 2026-12-02T16:09:26.701662+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-db3f8cac] |
| 2026-12-02T16:09:26.770167+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-bfce2dc1] |
| 2026-12-02T16:09:36.732049+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:09:36.752862+00:00 | `INVESTIGATING` | search_traces({'service': 'ad', 'window_minutes': 3, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-2f2d17df] |
| 2026-12-02T16:09:36.768877+00:00 | `INVESTIGATING` | query_logs({'service': 'ad', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 10}) -> empty [ev-query_logs-5aa42857] |
| 2026-12-02T16:09:39.429992+00:00 | `INVESTIGATING` | Model requested 2 tool call(s):  |
| 2026-12-02T16:09:39.454810+00:00 | `INVESTIGATING` | query_metrics({'service': 'ad', 'metric': 'container_cpu', 'window_minutes': 3}) -> ok [ev-query_metrics-de5c5968] |
| 2026-12-02T16:09:39.484536+00:00 | `INVESTIGATING` | query_metrics({'service': 'ad', 'metric': 'p95_latency_ms', 'window_minutes': 3}) -> ok [ev-query_metrics-8aa66e20] |
| 2026-12-02T16:09:42.691408+00:00 | `INVESTIGATING` | Unusable model output: invalid finish arguments (supporting_evidence_ids: Field required). Use exactly these field names: suspected_component, suspected_cause, supporting_evidence_ids, conflicting_evidence_ids, alternatives, uncertainty, confidence_label, next_step, proposed_fix |
| 2026-12-02T16:09:44.192915+00:00 | `DIAGNOSED` | Diagnosis validated: ad (confidence high) |
| 2026-12-02T16:09:44.192994+00:00 | `DIAGNOSED` | Finished: diagnosed; 5 model calls, 7 tool calls, 19.0s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-39b99a5c` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["ad: p95 up 7 -> 1500 ms", "frontend: p95 up 130 -> 420 ms"] (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-overview-39b99a5c.json`) |
| `ev-resource_overview-db3f8cac` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | ad: cpu 390% is 65.0x its prior-window average (6.0%), cpu 390% is 65.0x the fleet median (6.0%) (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-resource_overview-db3f8cac.json`) |
| `ev-log_overview-bfce2dc1` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:06:26' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:36:26' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "load-generator", "severity": "WARN", "message": "request to agent failed: connection refused", "count_now": 9, "count_last_33m"... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-log_overview-bfce2dc1.json`) |
| `ev-search_traces-2f2d17df` | `jaeger` | `ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:06:36Z", "query.start_time_max": "2026-12-02T16:09:36Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:06:36Z", "query.start_time_max": "2026-12-02T16:09:36Z"}` | {"traces_scanned": 9, "error_origin_counts": {}, "latency_origin_counts": {"ad": 6}, "edges": {"frontend-proxy -> frontend": 9, "frontend -> ad": 9}, "patter... (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-search_traces-2f2d17df.json`) |
| `ev-query_logs-5aa42857` | `opensearch` | `ad` | `empty` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'ad' and `@timestamp` >= '2026-12-02 16:06:36' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | no WARN+ logs in window (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-query_logs-5aa42857.json`) |
| `ev-query_metrics-de5c5968` | `prometheus` | `ad` | `ok` | `query_metrics: sum(rate(container_cpu_usage_nanoseconds_total{container_name="ad"}[3m])) / 1e7` | value: 390.0 (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-query_metrics-de5c5968.json`) |
| `ev-query_metrics-8aa66e20` | `prometheus` | `ad` | `ok` | `query_metrics: histogram_quantile(0.95, sum by (le) (rate(traces_span_metrics_duration_milliseconds_bucket{service_name="ad"}[3m])))` | value: 1500.0 (`evals\results\proof-20261202\20261202-212159-llm\SIM-cpu-hog-r3\evidence\ev-query_metrics-8aa66e20.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-39b99a5c`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-39b99a5c`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-39b99a5c`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-db3f8cac`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-db3f8cac`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-db3f8cac`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-2f2d17df`: <http://localhost:8080/jaeger/ui/trace/6658d502ba9bd7ac8e261cddb5b25033>
- `ev-search_traces-2f2d17df`: <http://localhost:8080/jaeger/ui/trace/281003590e2879a759ce8539ec0be1a1>
- `ev-search_traces-2f2d17df`: <http://localhost:8080/jaeger/ui/trace/d001573345413ed8912691cb5f9c2a9d>
- `ev-query_metrics-de5c5968`: <http://localhost:9090/query?g0.expr=sum%28rate%28container_cpu_usage_nanoseconds_total%7Bcontainer_name%3D%22ad%22%7D%5B3m%5D%29%29+%2F+1e7&g0.tab=table>
- `ev-query_metrics-8aa66e20`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%7Bservice_name%3D%22ad%22%7D%5B3m%5D%29%29%29&g0.tab=table>

## 4. Diagnosis
- **Suspected Component**: `ad`
- **Suspected Root Cause**: ad experienced a massive spike in CPU usage (390% of a core, 65.0x baseline) and an accompanying p95 latency jump to 1500.0 ms (up from 7.0 ms), causing latency increases in downstream callers like frontend.
- **Confidence**: `high`
- **Uncertainty / Notes**: The exact code execution path or internal cause of the high CPU utilization in ad cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-39b99a5c`, `ev-resource_overview-db3f8cac`, `ev-search_traces-2f2d17df`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: frontend - p95 latency increased due to slow calls to ad
- **Next Step**: Inspect ad container resource limits or code for high CPU usage (CPU hog / infinite loop / heavy computation).

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.