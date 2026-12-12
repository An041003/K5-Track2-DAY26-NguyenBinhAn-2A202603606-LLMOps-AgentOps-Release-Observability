"""Additional contract checks; fixtures here are tests, not measured lab reports."""
import copy
import json
import math

import pytest

from lab.bundle import compute_digest
from lab.drift import psi
from lab.gate import REQUIRED_METRICS, decide
from lab.release import AUDIT_FIELDS, decide_and_record
from test_public import BUNDLE, FakeBundle, FakeRegistry


@pytest.mark.parametrize("side", ["baseline", "candidate"])
@pytest.mark.parametrize("key", REQUIRED_METRICS)
def test_missing_metric_has_priority_over_failed_quality(side, key, policy, metrics):
    inputs = {"baseline": metrics(), "candidate": metrics(json_valid_rate=0)}
    del inputs[side][key]
    result = decide(**inputs, policy=policy)
    assert result["decision"] == "INCONCLUSIVE"
    assert result["checks"] == []
    assert any(side in reason and key in reason for reason in result["reasons"])


@pytest.mark.parametrize("value", [None, float("nan"), float("inf"), "0.9", True])
def test_invalid_metric_is_not_pass(value, policy, metrics):
    assert decide(metrics(), metrics(score=value), policy)["decision"] == "INCONCLUSIVE"


def test_all_five_quality_failures_are_reported(policy, metrics):
    result = decide(metrics(), metrics(json_valid_rate=0, tool_error_rate=1, score=0,
                                      p95_latency_ms=10000, cost_per_item_usd=1), policy)
    assert result["decision"] == "FAIL"
    assert len(result["checks"]) == len(result["reasons"]) == 5
    assert all(not check["ok"] for check in result["checks"])


def test_policy_boundaries_are_inclusive(policy, metrics):
    base = metrics()
    absolute, relative = policy["absolute"], policy["relative"]
    candidate = metrics(n=policy["min_samples"], judge_coverage=policy["min_judge_coverage"],
                        json_valid_rate=absolute["json_valid_rate_min"],
                        tool_error_rate=absolute["tool_error_rate_max"],
                        score=base["score"]-relative["score_drop_max"],
                        p95_latency_ms=base["p95_latency_ms"]*relative["p95_latency_ratio_max"],
                        cost_per_item_usd=base["cost_per_item_usd"]*relative["cost_ratio_max"])
    assert decide(base, candidate, policy)["decision"] == "PASS"


@pytest.mark.parametrize("metric", ["p95_latency_ms", "cost_per_item_usd"])
@pytest.mark.parametrize("value", [0, -1])
def test_invalid_baseline_denominator(metric, value, policy, metrics):
    assert decide(metrics(**{metric:value}), metrics(), policy)["decision"] == "INCONCLUSIVE"


@pytest.mark.parametrize("field", ["model", "params", "prompt", "tools"])
def test_digest_pins_each_behavior_field(field):
    changed = copy.deepcopy(BUNDLE)
    changed[field] = {"model":"logix-pro", "params":{"temperature":0.3},
                      "prompt":"Different JSON instruction", "tools":[]}[field]
    assert compute_digest(changed) != compute_digest(BUNDLE)
    assert compute_digest(dict(reversed(list(BUNDLE.items())))) == compute_digest(BUNDLE)


@pytest.mark.parametrize("decision,action,production", [("PASS","promoted",2),
                          ("FAIL","blocked",1), ("INCONCLUSIVE","paused",1)])
def test_release_audit_matches_registry(decision, action, production, tmp_path, policy):
    registry = FakeRegistry()
    audit_path = tmp_path / "audit.jsonl"
    record = decide_and_record(release_id="rel-contract", gate_result={"decision":decision},
        candidate=FakeBundle(), baseline_entry=registry.by_label(), registry=registry,
        audit_path=audit_path, policy=policy, dataset_version="test-dataset", evidence={}, actor="test")
    assert set(AUDIT_FIELDS) <= record.keys()
    assert record["action"] == action
    assert record["production_version_after"] == registry.by_label()["version"] == production
    lines = audit_path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1 and json.loads(lines[0]) == record


@pytest.mark.parametrize("override", [
    {"name":"unknown", "reason":"test", "ticket":"INC-test"},
    {"name":"emergency-promotion-v1", "reason":"  ", "ticket":"INC-test"},
    {"name":"emergency-promotion-v1", "reason":"test", "ticket":"\t"},
    {"name":"emergency-promotion-v1", "reason":123, "ticket":"INC-test"},
])
def test_invalid_override_does_not_promote_or_append(override, tmp_path, policy):
    registry = FakeRegistry()
    audit = tmp_path / "audit.jsonl"
    audit.write_text('{"previous":"preserve"}\n', encoding="utf-8")
    before = audit.read_bytes()
    with pytest.raises(ValueError):
        decide_and_record(release_id="invalid", gate_result={"decision":"FAIL"},
            candidate=FakeBundle(), baseline_entry=registry.by_label(), registry=registry,
            audit_path=audit, policy=policy, dataset_version="test", evidence={}, actor="test",
            override=override)
    assert registry.by_label()["version"] == 1
    assert audit.read_bytes() == before


@pytest.mark.parametrize("decision", ["FAIL", "INCONCLUSIVE"])
def test_valid_override_promotes_and_appends_with_reason_and_ticket(decision, tmp_path, policy):
    registry = FakeRegistry()
    audit = tmp_path / "audit.jsonl"
    prefix = '{"previous":"preserve"}\n'
    audit.write_text(prefix, encoding="utf-8")
    override = {"name":"emergency-promotion-v1", "reason":"Isolated unit test", "ticket":"INC-test"}
    record = decide_and_record(release_id="override-test", gate_result={"decision":decision},
        candidate=FakeBundle(), baseline_entry=registry.by_label(), registry=registry,
        audit_path=audit, policy=policy, dataset_version="test", evidence={}, actor="test",
        override=override)
    assert record["action"] == "override-promoted"
    assert record["override"] == override
    assert registry.by_label()["version"] == record["production_version_after"] == 2
    assert audit.read_text(encoding="utf-8").startswith(prefix)
    assert len(audit.read_text(encoding="utf-8").splitlines()) == 2


def test_psi_equal_disjoint_and_known_values():
    assert psi({"a":0.2,"b":0.8}, {"a":0.2,"b":0.8}) == 0
    assert psi({"a":0.5,"b":0.5}, {"a":0.25,"b":0.75}) == pytest.approx(0.25*math.log(3))
    expected = 2 * (1-1e-4) * math.log(1/1e-4)
    assert psi({"a":1}, {"b":1}) == pytest.approx(expected)
    assert psi({"a":1}, {"b":1}) == psi({"b":1}, {"a":1})
