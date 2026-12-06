# Incident Response Report: SIM-payment-unreachable

**Status**: `DIAGNOSED`  
**Remediation Outcome**: `not attempted`  
**Affected Service**: `Unknown`  
**Detection Time (UTC)**: `2026-12-02T16:18:05.320510+00:00`  
**Observation Window**: `2026-12-02T16:15:05.320510+00:00` to `2026-12-02T16:18:05.320510+00:00`

## 1. Symptom & Recovery Condition
- **Symptom**: Threshold alert: error rate of checkout is 50.0% (its 30-min baseline 0.0%); p95 latency of checkout is 2.1 s (its 30-min baseline 0.3 s); error rate of frontend is 3.0% (its 30-min baseline 0.4%)
- **Recovery Condition**: not provided - diagnosis only (CP0-CP2, no remediation)

## 2. Investigation Timeline
| Timestamp (UTC) | State | Description |
| --- | --- | --- |
| 2026-12-02T16:18:05.325325+00:00 | `RECEIVED` | Incident received from threshold-alert |
| 2026-12-02T16:18:05.325344+00:00 | `INVESTIGATING` | Investigation started |
| 2026-12-02T16:18:05.334867+00:00 | `INVESTIGATING` | Model requested 3 tool call(s): oracle policy |
| 2026-12-02T16:18:05.379376+00:00 | `INVESTIGATING` | overview({'window_minutes': 3}) -> ok [ev-overview-5a3f5d38] |
| 2026-12-02T16:18:05.407725+00:00 | `INVESTIGATING` | resource_overview({'window_minutes': 3}) -> ok [ev-resource_overview-df09bd0b] |
| 2026-12-02T16:18:05.416479+00:00 | `INVESTIGATING` | log_overview({'window_minutes': 3}) -> ok [ev-log_overview-1d565a91] |
| 2026-12-02T16:18:05.426676+00:00 | `INVESTIGATING` | Model requested 4 tool call(s): oracle policy |
| 2026-12-02T16:18:05.465822+00:00 | `INVESTIGATING` | search_traces({'service': 'checkout', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-6c3a7562] |
| 2026-12-02T16:18:05.514896+00:00 | `INVESTIGATING` | search_traces({'service': 'frontend', 'window_minutes': 3, 'errors_only': True, 'limit': 10}) -> ok [ev-search_traces-d1152aaf] |
| 2026-12-02T16:18:05.533005+00:00 | `INVESTIGATING` | query_logs({'service': 'checkout', 'window_minutes': 3, 'min_severity': 'WARN', 'limit': 20}) -> ok [ev-query_logs-05637bcf] |
| 2026-12-02T16:18:05.603485+00:00 | `INVESTIGATING` | service_health({'service': 'checkout', 'window_minutes': 3}) -> ok [ev-service_health-d0499e15] |
| 2026-12-02T16:18:05.678183+00:00 | `DIAGNOSED` | Diagnosis validated: payment (confidence high) |
| 2026-12-02T16:18:05.678854+00:00 | `ACTION_PROPOSED` | Proposed restart_service on payment: process-level fault: 8 call(s) to it got no response (searched from checkout) (awaiting human approval; not executed) |
| 2026-12-02T16:18:05.679087+00:00 | `DIAGNOSED` | Finished: diagnosed; 3 model calls, 7 tool calls, 0.4s |

## 3. Evidence Collection
| ID | Source | Service | Status | Tool / Query | Observed / Capture |
| --- | --- | --- | --- | --- | --- |
| `ev-overview-5a3f5d38` | `prometheus` | `-` | `ok` | `overview: {"request_rate": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "error_rate": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m])) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m]))", "p95_ms": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m])))", "request_rate_before": "sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "error_rate_before": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[3m] offset 3m))", "p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[3m] offset 3m)))", "request_rate_baseline": "sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "error_rate_baseline": "(sum by (service_name) (rate(traces_span_metrics_calls_total{status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m)) * 0) / sum by (service_name) (rate(traces_span_metrics_calls_total[30m] offset 3m))", "p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name) (rate(traces_span_metrics_duration_milliseconds_bucket[30m] offset 3m)))", "operation_request_rate": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_error_rate": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m])) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m])) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m]))", "operation_p95_ms": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m])))", "operation_request_rate_before": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_error_rate_before": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[3m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m))", "operation_p95_ms_before": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[3m] offset 3m)))", "operation_request_rate_baseline": "sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_error_rate_baseline": "(sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\",status_code=\"STATUS_CODE_ERROR\"}[30m] offset 3m)) or sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)) * 0) / sum by (service_name, span_name) (rate(traces_span_metrics_calls_total{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m))", "operation_p95_ms_baseline": "histogram_quantile(0.95, sum by (le, service_name, span_name) (rate(traces_span_metrics_duration_milliseconds_bucket{span_kind=\"SPAN_KIND_SERVER\"}[30m] offset 3m)))"}` | changed_since_previous_window: ["checkout: error_rate up 0.000 -> 0.500; p95 up 320 -> 2100 ms", "frontend: error_rate up 0.004 -> 0.030", "payment: no traff... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-overview-5a3f5d38.json`) |
| `ev-resource_overview-df09bd0b` | `prometheus` | `-` | `ok` | `resource_overview: cpu: rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7; cpu_prior: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 3m); cpu_prior_old: avg_over_time((rate(container_cpu_usage_nanoseconds_total[3m]) / 1e7)[30m:1m] offset 33m); mem: container_memory_percent_ratio; mem_prior: avg_over_time(container_memory_percent_ratio[30m] offset 3m); mem_prior_max: max_over_time(container_memory_percent_ratio[30m] offset 3m); mem_growth: deriv(container_memory_usage_total_bytes[3m]) * 180 / container_memory_usage_total_bytes; uptime: container_uptime_seconds; restarts: resets(container_uptime_seconds[30m]); mem_bytes: container_memory_usage_total_bytes; mem_slope: deriv(container_memory_usage_total_bytes[3m]); last_seen_age: time() - max_over_time(timestamp(container_uptime_seconds)[60m:10s])` | {"fleet": {"cpu_median_pct": 6.0, "uptime_median_s": 3600.0, "containers": 22}, "flagged": [], "flagged_total": 0, "restart_clusters": [], "telemetry_silence... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-resource_overview-df09bd0b.json`) |
| `ev-log_overview-1d565a91` | `opensearch` | `-` | `ok` | `` log_overview: {"now": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 16:15:05' and `severity.number` >= 13 \| stats count() as n by `resource.service.name`, `severity.text`, body \| sort - n \| head 200", "history": "source=otel-logs-* \| where `@timestamp` >= '2026-12-02 15:45:05' and `severity.number` >= 13 \| stats count() as n, min(`@timestamp`) as first, max(`@timestamp`) as last by `resource.service.name`, `severity.text`, body \| sort - n \| head 200"} `` | {"logging_now": [{"service": "checkout", "severity": "ERROR", "message": "failed to charge card: could not charge the card: rpc error: code = Unavailable", "... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-log_overview-1d565a91.json`) |
| `ev-search_traces-6c3a7562` | `jaeger` | `checkout` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "checkout", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z"}` | calls_with_no_response_from: {"payment": 8} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-search_traces-6c3a7562.json`) |
| `ev-search_traces-d1152aaf` | `jaeger` | `frontend` | `ok` | `search_traces: GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 20, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z", "query.attributes": "{\"error\": \"true\"}"} + GET /jaeger/ui/api/v3/traces {"query.service_name": "frontend", "query.num_traces": 40, "query.start_time_min": "2026-12-02T16:15:05Z", "query.start_time_max": "2026-12-02T16:18:05Z"}` | calls_with_no_response_from: {"payment": 8} (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-search_traces-d1152aaf.json`) |
| `ev-query_logs-05637bcf` | `opensearch` | `checkout` | `ok` | `` query_logs: source=otel-logs-* \| where resource.service.name = 'checkout' and `@timestamp` >= '2026-12-02 16:15:05' and `severity.number` >= 13 \| sort - `@timestamp` \| head 40 \| fields `@timestamp`, severity, body, traceId, _id `` | failed to charge card: could not charge the card: rpc error: code = Unavailable (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-query_logs-05637bcf.json`) |
| `ev-service_health-d0499e15` | `derived` | `checkout` | `ok` | `service_health: request_rate, error_rate, p95_latency_ms, container_cpu, container_memory, container_memory_trend, container_uptime, container_last_seen_age_s` | summary: {"request_rate": 0.3, "error_rate": 0.5, "p95_latency_ms": 2100.0, "container_cpu": 55.0, "container_memory": [{"__name__": "container_memory_usage_... (`evals\results\proof-20261202\20261202-214802-oracle\SIM-payment-unreachable\evidence\ev-service_health-d0499e15.json`) |

**Navigate to the evidence** (backend URLs from the operator's .env):
- `ev-overview-5a3f5d38`: <http://localhost:9090/query?g0.expr=sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-5a3f5d38`: <http://localhost:9090/query?g0.expr=%28sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%7Bstatus_code%3D%22STATUS_CODE_ERROR%22%7D%5B3m%5D%29%29+or+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29+%2A+0%29+%2F+sum+by+%28service_name%29+%28rate%28traces_span_metrics_calls_total%5B3m%5D%29%29&g0.tab=table>
- `ev-overview-5a3f5d38`: <http://localhost:9090/query?g0.expr=histogram_quantile%280.95%2C+sum+by+%28le%2C+service_name%29+%28rate%28traces_span_metrics_duration_milliseconds_bucket%5B3m%5D%29%29%29&g0.tab=table>
- `ev-resource_overview-df09bd0b`: <http://localhost:9090/query?g0.expr=rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7&g0.tab=table>
- `ev-resource_overview-df09bd0b`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+3m%29&g0.tab=table>
- `ev-resource_overview-df09bd0b`: <http://localhost:9090/query?g0.expr=avg_over_time%28%28rate%28container_cpu_usage_nanoseconds_total%5B3m%5D%29+%2F+1e7%29%5B30m%3A1m%5D+offset+33m%29&g0.tab=table>
- `ev-search_traces-6c3a7562`: <http://localhost:8080/jaeger/ui/trace/8cebd53a5bf2af24c02fa5f0cc8e2ffe>
- `ev-search_traces-6c3a7562`: <http://localhost:8080/jaeger/ui/trace/7f523e4f418fa4337839b87f15cc06fe>
- `ev-search_traces-6c3a7562`: <http://localhost:8080/jaeger/ui/trace/a91ddc2dbabdcdc9ffd7a0dd33c4a020>
- `ev-search_traces-d1152aaf`: <http://localhost:8080/jaeger/ui/trace/8cebd53a5bf2af24c02fa5f0cc8e2ffe>
- `ev-search_traces-d1152aaf`: <http://localhost:8080/jaeger/ui/trace/7f523e4f418fa4337839b87f15cc06fe>
- `ev-search_traces-d1152aaf`: <http://localhost:8080/jaeger/ui/trace/a91ddc2dbabdcdc9ffd7a0dd33c4a020>

## 4. Diagnosis
- **Suspected Component**: `payment`
- **Suspected Root Cause**: failing spans originate here in 8 trace(s) (searched from checkout); 8 call(s) to it got no response (searched from checkout); failing spans originate here in 8 trace(s) (searched from frontend)
- **Confidence**: `high`
- **Uncertainty / Notes**: cause inside the service unknown
- **Supporting Evidence**: `ev-overview-5a3f5d38`, `ev-search_traces-6c3a7562`, `ev-search_traces-d1152aaf`
- **Conflicting Evidence**: None
- **Alternative Hypotheses**: None
- **Next Step**: inspect payment

## 5. Action Proposals & Approvals
### Proposal 1 (Rev 1)
- **Runbook**: `restart_service` (restart_service) on `payment`
- **Parameters**: `{"grace_period_seconds": 10}`
- **Reason & Risk**: process-level fault: 8 call(s) to it got no response (searched from checkout) | Risk: In-flight requests to the service fail while it restarts (typically 5-20s). Does not fix bad code, configuration, dependencies or network faults.
- **Expected Effect**: The container restarts and resumes reporting; faults caused by a crashed, stopped or hung process clear.
- **Verification Plan**: Compare the service's error rate, p95 latency, CPU/memory and restarts with the pre-incident baseline for 3-5 min after the restart; if they do not return to baseline, escalate.
- **Supporting Evidence**: None
- **Rollback**: none documented | Action API: -

## 6. Verification
Verification not performed or pending.

## 7. Known Limitations & Escalation Notes
- No recovery condition supplied; recovery is out of scope for CP0-CP2.
- Confidence labels are model-reported (capped by evidence rules) and not statistically calibrated.
- Telemetry tools are live-only; queried windows are recorded per evidence item.