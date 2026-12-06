# Incident Response Report: SIM-payment-errors

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:13:28.115145+00:00`  
**Observation Window**: `2026-12-02T16:10:28.115145+00:00` to `2026-12-02T16:13:28.115145+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of svc-ad is 45.0% (its 30-min baseline 0.0%); error rate of svc-ah is 3.0% (its 30-min baseline 0.4%); error rate of svc-ai is 2.5% (its 30-min baseline 0.4%); error rate of svc-ao is 50.0% (its 30-min baseline 0.0%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:13:38.848250+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:13:38.848271+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:13:45.379904+00:00 | `INVESTIGATING` | Model requested 3 tool call(s):  |
| 2026-12-02T16:13:45.433469+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-9f9d6c43] |
| 2026-12-02T16:13:45.455595+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-ebf15af9] |
| 2026-12-02T16:13:45.465408+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-2e27a3b2] |
| 2026-12-02T16:13:46.932291+00:00 | `INVESTIGATING` | Model requested 4 tool call(s):  |
| 2026-12-02T16:13:46.975066+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ad', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-01ae3166] |
| 2026-12-02T16:13:47.029707+00:00 | `INVESTIGATING` | search_traces({'service': 'svc-ao', 'window_minutes': 5, 'errors_only': True, 'limit': 5}) -> ok [ev-search_traces-d5b4619c] |
| 2026-12-02T16:13:47.055534+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ad', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 10}) -> ok [ev-query_logs-cd612961] |
| 2026-12-02T16:13:47.068862+00:00 | `INVESTIGATING` | query_logs({'service': 'svc-ao', 'window_minutes': 5, 'min_severity': 'WARN', 'limit': 10}) -> ok [ev-query_logs-e0b5416d] |
| 2026-12-02T16:13:49.323993+00:00 | `DIAGNOSED` | Diagnosis validated: svc-ao (confidence high) |
| 2026-12-02T16:13:49.324061+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 10.5s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-9f9d6c43` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["svc-ao: error_rate up 0.000 -> 0.500", "svc-ad: error_rate up 0.000 -> 0.450", "svc-ah: error_rate up 0.004 -> 0.030", "svc-... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-overview-9f9d6c43.json`) |
| `ev-resource_overview-ebf15af9` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-resource_overview-ebf15af9.json`) |
| `ev-log_overview-2e27a3b2` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:10:45' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:40:45' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "svc-ao", "severity": "ERROR", "message": "svc-ao request failed. Invalid token.", "count_now": 20, "count_last_33m": 120, "firs... (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-log_overview-2e27a3b2.json`) |
| `ev-search_traces-01ae3166` | `jaeger` | `svc-ad` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:08:46Z", "query.start_time_max": "2026-12-02T16:13:46Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ad", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:08:46Z", "query.start_time_max": "2026-12-02T16:13:46Z"}` | error_origin_counts: {"svc-ao": 8} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-search_traces-01ae3166.json`) |
| `ev-search_traces-d5b4619c` | `jaeger` | `svc-ao` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 10, "query.start_time_min": "2026-12-02T16:08:46Z", "query.start_time_max": "2026-12-02T16:13:46Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "svc-ao", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:08:46Z", "query.start_time_max": "2026-12-02T16:13:46Z"}` | error_origin_counts: {"svc-ao": 8} (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-search_traces-d5b4619c.json`) |
| `ev-query_logs-cd612961` | `opensearch` | `svc-ad` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ad' and `@timestamp` >= '2026-12-02 16:08:47' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | failed to charge card: Invalid token (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-query_logs-cd612961.json`) |
| `ev-query_logs-e0b5416d` | `opensearch` | `svc-ao` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'svc-ao' and `@timestamp` >= '2026-12-02 16:08:47' and `severity.number` >= 13 \| sort - `@timestamp` \| head 20 \| fields `@timestamp`, severity, body, traceId, _id `` | svc-ao request failed. Invalid token. (`evals\results\proof-20261202\20261202-214327-llm-renamed\SIM-payment-errors\evidence\ev-query_logs-e0b5416d.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-9f9d6c43`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9f9d6c43`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-9f9d6c43`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-ebf15af9`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-ebf15af9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-ebf15af9`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-01ae3166`: <http://localhost:8080/jaeger/ui/trace/ca24080557c0c9c53588aec37b0be141>
- `ev-search_traces-01ae3166`: <http://localhost:8080/jaeger/ui/trace/6d54e3fc757e46a7ebad63810d40a26f>
- `ev-search_traces-01ae3166`: <http://localhost:8080/jaeger/ui/trace/973c9022f81ddebc7866d5f39d6efc5d>
- `ev-search_traces-d5b4619c`: <http://localhost:8080/jaeger/ui/trace/ca24080557c0c9c53588aec37b0be141>
- `ev-search_traces-d5b4619c`: <http://localhost:8080/jaeger/ui/trace/6d54e3fc757e46a7ebad63810d40a26f>
- `ev-search_traces-d5b4619c`: <http://localhost:8080/jaeger/ui/trace/973c9022f81ddebc7866d5f39d6efc5d>

## 4. Diagnosis
- **Suspected Component**: `svc-ao`
- **Suspected Root Cause**: svc-ao error rate rose to 50.0% with requests failing due to 'Invalid token' (seen in logs and traces), causing upstream failures in svc-ad, svc-ah, and svc-ai.
- **Confidence**: `high`
- **Uncertainty / Notes**: The exact cause of why the tokens are considered invalid (e.g. expired secret, auth service issue, or bad client requests) cannot be determined from telemetry alone.
- **Supporting Evidence**: `ev-overview-9f9d6c43`, `ev-search_traces-01ae3166`, `ev-query_logs-e0b5416d`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: Check client token configuration or recent auth changes interacting with svc-ao

## 5. Action Proposals & Approvals
No remediation actions proposed.

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.