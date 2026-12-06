"""The deterministic fix planner (remediation.RuleBasedPlanner): every branch of the rule
"restart only for a process fault, on an allowlisted target; otherwise escalate"."""
from types import SimpleNamespace

from actions import EMPTY_CATALOG, Catalog, Operation
from models import ConfidenceLabel, Diagnosis
from remediation import RuleBasedPlanner
from safety import Escalation, PlannedAction

import runbooks

TARGET = runbooks.operations()["restart_service"]["allowed_targets"][0]
CATALOG = Catalog(provenance="team", operations=[Operation(
    name="restart_service", description="restart one container", method="POST", path="/v1/actions/execute",
    target_kind="service", target_field="target", allowed_targets=[TARGET], risk="in-flight requests fail",
    parameters={"grace_period_seconds": {"type": "integer", "minimum": 0, "maximum": 60}})])
INV = [TARGET, "svc-x", "load-generator"]


def diag(component=TARGET):
    return Diagnosis(suspected_component=component, suspected_cause="c", supporting_evidence_ids=["ev-overview-1"],
                     uncertainty="u", confidence_label=ConfidenceLabel.HIGH, next_step="check the service's dependency")


def ev(tool, value):
    return SimpleNamespace(evidence_id=f"ev-{tool}-1", tool=tool, service=None, source="prometheus",
                           status=SimpleNamespace(value="ok"), observed_value={"value": value})


def flagged(container, reason):
    return ev("resource_overview", {"flagged": [{"container": container, "reasons": [reason], "severity": 4}]})


APP_ERRORS = [ev("overview", {"changed_since_previous_window": [f"{TARGET}: error_rate up 0.000 -> 0.300"]})]


def plan(evidence, component=TARGET, catalog=CATALOG, feedback=None):
    return RuleBasedPlanner().plan(None, diag(component), evidence, catalog, INV, feedback)


def test_crash_loop_gets_a_restart_of_exactly_the_diagnosed_service():
    p = plan(APP_ERRORS + [flagged(TARGET, "CRASH LOOP: 3 restarts in the last 30 min")])
    assert isinstance(p, PlannedAction)
    assert p.operation == "restart_service" and p.target == TARGET and p.arguments == {"grace_period_seconds": 10}
    assert p.supporting_evidence_ids == ["ev-overview-1"]
    checks = {(c.service, c.metric): c.max_value for c in p.verification_checks}
    assert checks[(TARGET, "container_last_seen_age_s")] == 150  # recovery is checked, not assumed


def test_cpu_fault_adds_a_cpu_recovery_check():
    p = plan([flagged(TARGET, "CPU 390% now, 65x its prior 6%")])
    assert isinstance(p, PlannedAction)
    assert any(c.metric == "container_cpu" and c.max_value == 150 for c in p.verification_checks)


def test_application_errors_alone_escalate_instead_of_restarting():
    p = plan(APP_ERRORS)
    assert isinstance(p, Escalation) and "not a process fault" in p.reason
    assert p.recommended_human_steps == ["check the service's dependency"]


def test_process_fault_on_a_target_outside_the_allowlist_escalates():
    p = plan([flagged("svc-x", "CRASH LOOP: 3 restarts in the last 30 min")], component="svc-x")
    assert isinstance(p, Escalation) and "not an allowed restart target" in p.reason


def test_no_restart_operation_in_the_catalog_escalates():
    p = plan([flagged(TARGET, "CRASH LOOP: 3 restarts in the last 30 min")], catalog=EMPTY_CATALOG)
    assert isinstance(p, Escalation) and "no restart_service" in p.reason


def test_a_plan_rejected_by_the_policy_engine_is_not_repeated():
    p = plan([flagged(TARGET, "CRASH LOOP: 3 restarts in the last 30 min")], feedback="target mismatch")
    assert isinstance(p, Escalation) and "rejected by the policy engine" in p.reason


def test_a_fault_in_another_service_does_not_justify_restarting_the_diagnosed_one():
    p = plan(APP_ERRORS + [flagged("svc-x", "CRASH LOOP: 3 restarts in the last 30 min")])
    assert isinstance(p, Escalation)
