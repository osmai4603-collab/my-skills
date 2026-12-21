import importlib.util
from pathlib import Path
import json

TOOL = Path(__file__).resolve().parents[1] / "tools" / "validate_orchestration_plan.py"
spec = importlib.util.spec_from_file_location("plan_validator", TOOL)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def example():
    path = Path(__file__).resolve().parents[1] / "contracts" / "examples" / "orchestration-plan.example.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_valid_acyclic_graph():
    assert module.validate_graph(example()) == []


def test_detects_dependency_cycle():
    plan = example()
    plan["dependency_edges"].append({"from": "WP-QE-001", "to": "WP-API-001", "type": "hard", "rationale": "Injected cycle for test."})
    assert any(item.startswith("dependency_cycle:") for item in module.validate_graph(plan))


def test_detects_unknown_node():
    plan = example()
    plan["dependency_edges"].append({"from": "WP-MISSING", "to": "WP-API-001", "type": "hard", "rationale": "Invalid ref."})
    assert any(item.startswith("unknown_dependency_source:") for item in module.validate_graph(plan))


def test_detects_self_dependency():
    plan = example()
    plan["dependency_edges"].append({"from": "WP-API-001", "to": "WP-API-001", "type": "hard", "rationale": "Invalid self edge."})
    assert any(item.startswith("self_dependency:") for item in module.validate_graph(plan))
