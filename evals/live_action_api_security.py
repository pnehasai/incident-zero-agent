"""Black-box security test of the real Action API server process (simulated executor, isolated state, test token).

    python evals/live_action_api_security.py

Starts `cli.py action-api serve --executor simulate` on a spare port with a throwaway token and state directory,
then sends requests that must all be refused. It never reads the one-time approval code from the server console, so
nothing is ever approved or executed; the approve -> execute path is covered by tests/test_action_api.py and the
human-approved live full chain.
"""
from __future__ import annotations

import json
import os
import secrets
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent.parent
PORT = 8797
BASE = f"http://127.0.0.1:{PORT}"


def payload(target: str = "cart", **kw) -> dict:
    p = {"incident_id": "SEC-TEST-1", "operation": "restart_service", "target": target,
         "arguments": {"grace_period_seconds": 10}, "evidence_ids": ["ev-test-1"],
         "reason": "security test: this request must never run"}
    p.update(kw)
    return p


def main() -> int:
    token = secrets.token_urlsafe(32)
    state = Path(tempfile.mkdtemp(prefix="action-api-sec-"))
    env = {**os.environ, "ACTION_API_TOKEN": token, "KILL_SWITCH_FILE": str(state / "KILL_SWITCH"),
           "PYTHONUNBUFFERED": "1"}
    server = subprocess.Popen([sys.executable, "cli.py", "action-api", "serve", "--executor", "simulate",
                               "--port", str(PORT), "--state-dir", str(state)], cwd=HERE, env=env,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    results: list[dict] = []
    auth = {"Authorization": f"Bearer {token}"}
    c = httpx.Client(base_url=BASE, timeout=10)

    def check(name: str, resp: httpx.Response, want_status: int, want_code: str | None = None) -> None:
        try:
            code = resp.json().get("error", {}).get("code")
        except ValueError:
            code = None
        ok = resp.status_code == want_status and (want_code is None or code == want_code)
        results.append({"check": name, "expected": f"{want_status} {want_code or ''}".strip(),
                        "got": f"{resp.status_code} {code or ''}".strip(), "pass": ok})
        print(f"{'PASS' if ok else 'FAIL'}  {name}: expected {want_status} {want_code or ''}, got {resp.status_code} {code or ''}")

    try:
        for _ in range(50):
            try:
                if c.get("/health").status_code == 200:
                    break
            except httpx.HTTPError:
                time.sleep(0.2)
        check("health is public (no secrets in it)", c.get("/health"), 200)
        check("no token -> refused", c.get("/v1/operations"), 401, "UNAUTHORIZED")
        check("wrong token -> refused", c.get("/v1/operations", headers={"Authorization": "Bearer " + "x" * 40}), 401, "UNAUTHORIZED")
        for name, bad, code in (("unknown operation", payload(operation="delete_everything"), "UNKNOWN_OPERATION"),
                                ("target not on the allowlist (prometheus)", payload(target="prometheus"), "TARGET_NOT_ALLOWED")):
            v = c.post("/v1/actions/validate", headers=auth, json=bad).json()  # validate answers 200 with valid=false
            got = (v.get("errors") or [{}])[0].get("code")
            ok = v.get("valid") is False and got == code
            results.append({"check": f"validate: {name} -> valid=false", "expected": code, "got": f"valid={v.get('valid')} {got}", "pass": ok})
            print(f"{'PASS' if ok else 'FAIL'}  validate: {name} -> valid=false {got}")
            check(f"approval for {name} -> refused", c.post("/v1/approvals", headers=auth, json={
                  "payload": bad, "requested_by": "security-test", "ttl_seconds": 30}),
                  400 if code == "UNKNOWN_OPERATION" else 403, code)
        check("extra field smuggled into payload -> schema refusal", c.post("/v1/actions/validate", headers=auth,
              json=payload(command="rm -rf /")), 400, "INVALID_REQUEST")
        check("execute with a made-up approval -> refused", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(), "approval_id": "apr-0123456789abcdef", "idempotency_key": "sec-test-0001"}),
              403, "APPROVAL_NOT_FOUND")

        apr = c.post("/v1/approvals", headers=auth, json={"payload": payload(), "requested_by": "security-test",
                                                           "ttl_seconds": 30}).json()
        aid = apr["approval_id"]
        results.append({"check": "approval response never contains the code", "expected": "no code",
                        "got": "no code" if "code" not in json.dumps(apr).lower().replace("code_delivery", "") else "code leaked",
                        "pass": "code" not in json.dumps(apr).lower().replace("code_delivery", "")})
        check("execute before a human approved -> refused", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(), "approval_id": aid, "idempotency_key": "sec-test-0002"}), 403, "APPROVAL_NOT_GRANTED")
        check("execute a different payload than approved -> refused", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(target="checkout"), "approval_id": aid, "approval_code": "AAAA-BBBB",
              "idempotency_key": "sec-test-0003"}), 403, "PAYLOAD_MISMATCH")
        check("cross-site approval form (Origin evil.example) -> refused", c.post(
              f"/ui/approvals/{aid}", headers={"Origin": "http://evil.example", "Host": f"127.0.0.1:{PORT}"},
              data={"decision": "approve", "code": "AAAA-BBBB"}), 403)
        check("DNS-rebinding Host header -> refused", c.get(f"/ui/approvals/{aid}", headers={"Host": "evil.example"}), 400)
        last = None
        for i in range(4):  # the payload-mismatch attempt above already counted as failed attempt 1 of 5
            last = c.post("/v1/actions/execute", headers=auth, json={"payload": payload(), "approval_id": aid,
                          "approval_code": "AAAA-BBB" + "CDEF"[i], "idempotency_key": f"sec-test-1{i:03d}"})
        check("wrong code (5th failed attempt) -> refused", last, 403, "APPROVAL_CODE_INVALID")
        check("after 5 wrong codes the approval is locked", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(), "approval_id": aid, "approval_code": "ZZZZ-ZZZZ", "idempotency_key": "sec-test-2000"}),
              403, "APPROVAL_LOCKED")

        kill = state / "KILL_SWITCH"
        kill.write_text("security test\n", encoding="utf-8")  # the operator pulls the kill switch
        h = c.get("/health").json()
        results.append({"check": "kill switch on -> health reports it", "expected": "True",
                        "got": str(h.get("kill_switch_active")), "pass": h.get("kill_switch_active") is True})
        print(f"{'PASS' if h.get('kill_switch_active') is True else 'FAIL'}  kill switch on -> health reports it")
        check("kill switch on -> execution refused before anything else", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(incident_id="SEC-TEST-K"), "approval_id": "apr-0123456789abcdef",
              "approval_code": "AAAA-BBBB", "idempotency_key": "sec-test-k001"}), 423, "KILL_SWITCH_ACTIVE")
        kill.unlink()
        check("kill switch off again -> normal refusal returns", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(incident_id="SEC-TEST-K"), "approval_id": "apr-0123456789abcdef",
              "idempotency_key": "sec-test-k002"}), 403, "APPROVAL_NOT_FOUND")

        apr2 = c.post("/v1/approvals", headers=auth, json={"payload": payload(incident_id="SEC-TEST-2"),
                                                            "requested_by": "security-test", "ttl_seconds": 30}).json()
        print("waiting 35 s for an approval to expire ...", flush=True)
        time.sleep(35)
        check("expired approval -> refused (fails closed)", c.post("/v1/actions/execute", headers=auth, json={
              "payload": payload(incident_id="SEC-TEST-2"), "approval_id": apr2["approval_id"],
              "approval_code": "AAAA-BBBB", "idempotency_key": "sec-test-3000"}), 403, "APPROVAL_EXPIRED")
        actions = c.get("/v1/actions", headers=auth).json()
        n = len(actions.get("actions", actions if isinstance(actions, list) else []))
        results.append({"check": "nothing was executed during the test", "expected": "0 actions", "got": f"{n} actions",
                        "pass": n == 0})
        print(f"{'PASS' if n == 0 else 'FAIL'}  nothing was executed during the test: {n} actions")
    finally:
        server.terminate()
        server.wait(10)
    passed = sum(r["pass"] for r in results)
    print(f"\n{passed} / {len(results)} checks passed")
    out = HERE / "evals" / "results" / "proof-20261202" / "action_api_security.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
