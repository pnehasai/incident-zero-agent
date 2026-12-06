# Steps and rules: what the agent does, where, and how it is proven

Checked against the organisers' slides ("What a Team's Solution Should Do", "Deliverables and Rules",
"Setup, Guidelines and Rules"). Status as of the proof run of 2 Dec 2026 and the flag-fault and full-chain runs of 3-5 Dec
(`EVALUATION.md`, sections 4 and 5; raw results in `evals/results/`).

## Steps

| Step (slide) | What we do | Where | Proven by |
|---|---|---|---|
| **1 Detect the incident**: receive an error-rate or latency threshold alert on the demo's metrics and start an investigation automatically | `python cli.py watch` polls Prometheus every 15 s. Alert per service vs its own 30-min baseline (10-min while warming up): error rate ≥ 2 % and > 3× baseline + 1 pt with ≥ 3 failed calls; p95 ≥ 1 s, ≥ 3× baseline, with ≥ 3 requests slower than 1 s; plus rules for one failing operation, a container's CPU or memory jump, and a traffic flood. Must hold on 2 consecutive checks. Breaching services are grouped into one alert; a service that breaches later raises a new alert (overlapping faults). | `detector.py`, `cli.py watch` | Live: 5/5 crashed services detected (median 81 s); feature-flag faults 14/16 detected incl. the crashes (2 faults too small or too rare to alert on). Replay of 15 h of traffic with no injected fault: 21 false alarms with the old rules, 3 with the 2 Dec fix. 22 unit tests. |
| **2 Investigate with tools**: the agent decides which tool to call next, not one big prompt | Bounded LLM tool loop (LangChain; ≤ 8 model requests, ≤ 16 tool calls, 240 s, 150k tokens). Read-only tools: `overview`, `resource_overview`, `log_overview`, `search_traces`, `query_logs`, `query_metrics`, `service_health`, `container_state`. Each result is evidence with an ID. After each round code adds an *evidence picture* (ranked candidates) as a summary to check. | `orchestrator.py`, `reasoning.py`, `telemetry.py`, `resources.py`, `candidates.py` | Every investigation in the proof run stayed inside every budget. |
| **3 Diagnose with evidence**: failing component, cause, confidence, exact traces / log lines / metric values; invented evidence penalised | `finish` returns component, observed/likely cause, unknowns, confidence, alternatives, next step and cited evidence IDs. Guardrails reject uncited or unknown IDs, evidence that is not `ok`, components not in the evidence, and any flag wording. Confidence capped: high needs 2 sources; weak evidence -> low. Not confident -> `inconclusive` (escalate). | `guardrails.py`, `orchestrator.py`, `candidates.py` | Simulated: 11 incidents × 4 runs (incl. invented names and a prompt-injection case). Live: 5/5 crashes right, all high confidence; flag faults: 14/16 right service, 0 confident-and-wrong after the 4 Dec evidence-picture fix (`candidates.py`). |
| **4 Propose a safe fix**: only allowlisted runbook actions in the Action API, with a short reason | Deterministic rules (no AI): `restart_service` only for a *process* fault in the diagnosed service (crash loop, CPU/memory jump, unanswered calls) on an allowlisted target; anything else escalates with the diagnosis' next step. Payloads are validated against `schemas/action_api/ActionPayload.schema.json`. | `remediation.py`, `runbooks.py`, `action_catalog.json` | 7 planner tests (every branch); fix decision right in every simulated and live run. |
| **5 Human approval** | The Action API opens an approval bound to the SHA-256 of the exact payload; a one-time code is printed only on its console; the human approves on a browser page. 5 wrong codes lock it; it expires (max 15 min) and fails closed. | `action_server.py`, `approval_ui.py` | Black-box test of the real server: 21/21 attacks refused, nothing executed (`evals/live_action_api_security.py`). Live with a person (3 Dec): approved -> executed; an approval left to expire -> nothing ran. |
| **6 Execute** | Only the Action API process can restart containers, only allowlisted targets, idempotent, one action per incident; the kill switch blocks everything. | `action_server.py`, `action_executor.py`, `safety.py` | Same black-box test (kill switch, allowlist, payload swap); live 3 Dec: cart restarted by the Action API after approval. |
| **7 Verify recovery** | After a 120 s settle, 2 samples 30 s apart are judged against the pre-action baseline; an Action API "success" is never treated as recovery. | `verify.py`, `response.py` | Live: a service left down -> NOT_RECOVERED; restarted -> VERIFIED_RECOVERY (`evals/live_verify.py`); full chain 3 Dec: VERIFIED_RECOVERY 4.6 min after the alert. The services the alert names are verified too, so a just-stopped service whose own metrics read clean still gets an approval request (live 6 Dec, `INC-20261206-120518`). |
| **Report** | JSON + Markdown per incident, schema-validated. | `report.py`, `schemas/incident_report.schema.json` | 203 / 203 reports ever written validate. |
| **Demo on Grafana** | Team 6's own Grafana (port 3001), separate from the demo's: alerts, diagnoses and proposals as annotations; Incidents table; one page per incident. | `grafana/`, `grafana_publish.py`, `grafana_dashboards.py` | Live run: every diagnosis read back from Grafana's API (annotations 229-233, one dashboard per incident). |

## Rules

| Rule (slides) | Status |
|---|---|
| Do not edit the demo's source/config, faultctl or the scoring harness | ✅ during the hackathon. After it (from 4 Nov) the team changed the demo's configuration slightly (memory limits, 15 s span metrics, load-generator fix, Prometheus volume); those changes are in `demo-patches/`. |
| Do not read feature-flag settings (flagd files, flag UI, flag API) to diagnose | ✅ The agent never queries flag services (code scan: every flag reference is a blocklist or filter); flag wording is removed from all telemetry; diagnoses mentioning flags are rejected. "No flag leak" is checked in every simulated run. (Developers set flags only to inject test faults; that ground truth lives in `evals/*.local.json`, never read by the agent.) |
| No action without human approval; agent changes the demo only through the Action API | ✅ Proven by the black-box security test above. The team API is team-defined: no organiser Action API contract was supplied. |
| No hard-coded answers to the practice incidents | ✅ No service, fault or flag names in the decision logic or prompt (a test enforces this for the prompt); simulated runs with invented service names pass. |
| Nothing outside your own laptop | ✅ Every URL in the code is localhost; the only outbound call is the LLM API (Gemini). |
| Output per incident follows the provided JSON schema | ⚠️ No organiser schema was received; reports follow the team schema `schemas/incident_report.schema.json` (203 / 203 valid). |
| Read the LLM tool-calling primer | ⚠️ No primer was supplied. The loop uses the same pattern as the demo's own agent (LangChain, tools bound to the model, `tool_calls` answered by ID, bounded loop), plus explicit budgets and a terminal `finish` / `inconclusive` tool. |
| Python 3.11 | ✅ Fresh clone from GitHub, installed and tested in the official `python:3.11-slim` container: all tests pass. |
| Code written on the day from 09:15; commits before then not allowed | ⚠️ Check with the organisers: the team repo has commits from 23 Oct. |
| Be honest about what does not work | `EVALUATION.md` (measured results, open items) and `DIAGNOSIS_NOTES.md`. |
| Evaluation | ✅ `evals/run_scenarios.py` (simulated, scored), `evals/live_suite.py` (real faults on the demo, scored), `evals/replay_detector.py` (detector on recorded data), `evals/live_verify.py`, `evals/live_action_api_security.py`, `evals/proof_metrics.py`. |

## Run it

```powershell
.\.venv\Scripts\python.exe cli.py doctor          # every prerequisite, with fixes
docker compose -f grafana/compose.yaml up -d      # once: our Grafana on http://localhost:3001
.\.venv\Scripts\python.exe cli.py watch           # steps 1-7 on threshold alerts (see README for the Action API)
# or by hand:
.\.venv\Scripts\python.exe cli.py investigate --incident-id INC-1 --symptom "Alert: ..."
```
