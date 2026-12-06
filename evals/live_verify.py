"""Live test of the recovery check (verify.py) on the running demo, without the LLM or the Action API.

    python evals/live_verify.py --service recommendation

Uses the same checks the planner attaches to a crash restart (container last seen <= 150 s, error rate <= 5 %) and
the chain's default timing (120 s settle, 2 samples 30 s apart, 2-min windows). It stops the container itself, so
the verdict is checked against a known truth:
  1. stopped and left stopped      -> must be NOT_RECOVERED (a fix that did nothing is not called a recovery)
  2. started again (the "restart") -> must be VERIFIED_RECOVERY
Writes a JSON result next to --out.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv  # noqa: E402

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

import verify  # noqa: E402
from integration import make_telemetry_runner  # noqa: E402
from safety import VerificationCheck  # noqa: E402


def log(msg: str) -> None:
    print(f"{datetime.now():%H:%M:%S} {msg}", flush=True)


def samples(checks, run_tool, n: int, interval_s: float, window: int):
    vals, traffic = [], []
    for i in range(n):
        if i:
            time.sleep(interval_s)
        v, t, _ = verify.collect(checks, run_tool, lambda ev: None, window)
        vals.append(v)
        traffic.append(t)
    return vals, traffic


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--service", default="recommendation")
    p.add_argument("--down-s", type=float, default=200, help="wait after stopping before the baseline (> 150 s)")
    p.add_argument("--settle-s", type=float, default=120)
    p.add_argument("--interval-s", type=float, default=30)
    p.add_argument("--out", default="evals/results/live_verify.json")
    a = p.parse_args()
    svc, window = a.service, 2
    checks = [VerificationCheck(service=svc, metric="container_last_seen_age_s", max_value=150),
              VerificationCheck(service=svc, metric="error_rate", max_value=0.05)]
    run_tool, _, _ = make_telemetry_runner(Path(tempfile.mkdtemp(prefix="live-verify-")))
    result: dict = {"service": svc, "started": datetime.now().isoformat(timespec="seconds"), "phases": {}}
    try:
        log(f"docker stop {svc}")
        subprocess.run(["docker", "stop", svc], check=True, capture_output=True)
        time.sleep(a.down_s)
        baseline, _, _ = verify.collect(checks, run_tool, lambda ev: None, window)
        log(f"baseline while down: {baseline}")

        log("phase 1: no fix applied, service stays stopped")
        time.sleep(a.settle_s)
        vals, traffic = samples(checks, run_tool, 2, a.interval_s, window)
        out1 = verify.judge(checks, baseline, vals, traffic, 0.05)
        log(f"phase 1 verdict: {out1.outcome} | {out1.details}")
        result["phases"]["left_stopped"] = {"expected": "NOT_RECOVERED", "got": out1.outcome, "details": out1.details}
    finally:
        log(f"docker start {svc}")
        subprocess.run(["docker", "start", svc], check=True, capture_output=True)

    log("phase 2: service started again (the restart)")
    time.sleep(a.settle_s)
    vals, traffic = samples(checks, run_tool, 2, a.interval_s, window)
    out2 = verify.judge(checks, baseline, vals, traffic, 0.05)
    log(f"phase 2 verdict: {out2.outcome} | {out2.details}")
    result["phases"]["restarted"] = {"expected": "VERIFIED_RECOVERY", "got": out2.outcome, "details": out2.details}
    result["passed"] = all(v["expected"] == v["got"] for v in result["phases"].values())
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(result, indent=2), encoding="utf-8")
    log(f"{'PASS' if result['passed'] else 'FAIL'} -> {a.out}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
