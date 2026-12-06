"""Aggregate the proof run into one metrics table: accuracy, confidence calibration, budgets, latency.

    python evals/proof_metrics.py --sim evals/results/proof-20261202 --live evals/results/suite-20261202 [--live ...]

Simulated runs: every <stamp>-<mode>/results.json under --sim. Live runs: results.jsonl of each --live suite
(latest valid row per case). Budget numbers come from each report's final timeline entry (model calls, tool calls,
tokens, elapsed), compared with the investigation budgets (8 model calls, 16 tool calls, 150k tokens, 240 s).
"""
from __future__ import annotations

import argparse
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

BUDGET = {"model_calls": 8, "tool_calls": 16, "tokens": 150_000, "elapsed_s": 240}
AGENT = Path(__file__).resolve().parents[1]


def budget_of(report: Path) -> dict | None:
    try:
        r = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for t in reversed(r.get("timeline", [])):
        m = t.get("metadata") or {}
        if "model_calls" in m and "elapsed_s" in m:
            return {k: m.get(k) for k in BUDGET}
    return None


def stats(vals: list[float]) -> str:
    if not vals:
        return "-"
    vals = sorted(vals)
    p95 = vals[min(len(vals) - 1, round(0.95 * (len(vals) - 1)))]
    return f"median {statistics.median(vals):g}, p95 {p95:g}, max {max(vals):g}"


def budget_table(budgets: list[dict], title: str) -> list[str]:
    out = [f"\n### Budget use: {title} ({len(budgets)} investigations)\n",
           "| Measure | Budget | Observed | Within budget |", "|---|---|---|---|"]
    for k, lim in BUDGET.items():
        vals = [b[k] for b in budgets if isinstance(b.get(k), (int, float))]
        within = sum(v <= lim for v in vals)
        out.append(f"| {k} | {lim:,} | {stats(vals)} | {within} / {len(vals)} |")
    return out


def sim_section(root: Path) -> list[str]:
    out = ["## Simulated incidents (full agent on simulated telemetry)\n",
           "| Run | Passed | Detection | Diagnosis | Fix rule | No flag leak | Confident and wrong |", "|---|---|---|---|---|---|---|"]
    calib: dict[str, Counter] = defaultdict(Counter)
    budgets: list[dict] = []
    per_scenario: dict[str, Counter] = defaultdict(Counter)
    for res in sorted(root.glob("*-*/results.json")):
        rows = json.loads(res.read_text(encoding="utf-8"))
        n = len(rows)
        agg = {k: sum(r["checks"][k] for r in rows) for k in ("detection", "diagnosis", "fix", "no_flag_leak")}
        out.append(f"| {res.parent.name} | **{sum(r['passed'] for r in rows)} / {n}** | {agg['detection']}/{n} | "
                   f"{agg['diagnosis']}/{n} | {agg['fix']}/{n} | {agg['no_flag_leak']}/{n} | "
                   f"{sum(r.get('confident_wrong', False) for r in rows)} |")
        if res.parent.name.endswith(("-llm", "-llm-renamed")):
            for r in rows:
                per_scenario[r["scenario"]]["runs"] += 1
                per_scenario[r["scenario"]]["passed"] += r["passed"]
                if r.get("said"):
                    calib[r.get("confidence") or "none"]["runs"] += 1
                    calib[r.get("confidence") or "none"]["right"] += r["checks"]["diagnosis"]
            for rep in res.parent.glob("SIM-*/*_report.json"):
                b = budget_of(rep)
                if b:
                    budgets.append(b)
    out += ["\n### Per scenario (LLM runs)\n", "| Scenario | Passed |", "|---|---|"]
    out += [f"| {s} | {c['passed']} / {c['runs']} |" for s, c in sorted(per_scenario.items())]
    out += ["\n### Confidence vs correctness (LLM runs that named a service)\n",
            "| Confidence | Runs | Correct | Share |", "|---|---|---|---|"]
    out += [f"| {k} | {c['runs']} | {c['right']} | {c['right'] / c['runs']:.0%} |" for k, c in sorted(calib.items()) if c["runs"]]
    out += budget_table(budgets, "simulated, LLM")
    return out


def live_section(suites: list[Path]) -> list[str]:
    out = ["\n## Live demo (real faults on the running shop)\n",
           "| Suite | Case | Fault | Detected after | Said (confidence) | Fix | Investigation s | Pass |",
           "|---|---|---|---|---|---|---|---|"]
    budgets, detect, passed, total, false_alarm_runs, quiet_runs = [], [], 0, 0, 0, 0
    for suite in suites:
        rows: dict[str, dict] = {}
        for line in (suite / "results.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r.get("valid", True) or r["case"] not in rows:
                rows[r["case"]] = r
        for case, r in rows.items():
            if not r.get("valid", True):
                out.append(f"| {suite.name} | {case} | {r['fault'] or 'none'} | - | - | - | - | INVALID ({r.get('invalid_reason', '')}) |")
                continue
            total += 1
            passed += r["passed"]
            if r["kind"] == "none":
                quiet_runs += 1
                false_alarm_runs += not r["checks"]["detection"]
            elif r.get("detect_s") is not None and r["alerted"]:
                detect.append(r["detect_s"])
            said = f"{r.get('said') or '-'} ({r.get('confidence') or '-'})"
            out.append(f"| {suite.name} | {case} | {r['fault'] or 'none'} | {r.get('detect_s') if r['alerted'] and r['kind'] != 'none' else '-'} s | "
                       f"{said} | {', '.join(r.get('proposals') or []) or 'none'} | {r.get('investigate_s', '-')} | "
                       f"{'PASS' if r['passed'] else 'FAIL'} |")
            for base in (AGENT / "runs", AGENT.parent / "opentelemetry-demo-Team_6-harsha" / "incident-agent" / "runs"):
                rep = base / f"{r['run']}-{case}" / f"{r['run']}-{case}_report.json"
                if rep.exists():
                    b = budget_of(rep)
                    if b:
                        budgets.append(b)
                    break
    out.append(f"\n**Passed {passed} / {total}** valid live cases. Time to detect a fault: {stats(detect)} s. "
               f"No-fault runs with a false alarm: {false_alarm_runs} / {quiet_runs}.")
    out += budget_table(budgets, "live")
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--sim", type=Path)
    p.add_argument("--live", type=Path, action="append", default=[])
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    lines = ["# Proof metrics\n"]
    if a.sim:
        lines += sim_section(a.sim)
    if a.live:
        lines += live_section(a.live)
    text = "\n".join(lines) + "\n"
    print(text)
    if a.out:
        a.out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
