#!/usr/bin/env python3
"""Validate OrchestrationPlan JSON and its dependency graph; never dispatches work."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    jsonschema = None


def validate_graph(plan: dict) -> list[str]:
    errors: list[str] = []
    nodes = plan.get("work_packages", [])
    if len(nodes) != len(set(nodes)):
        errors.append("duplicate_work_package_id")
    node_set = set(nodes)
    adjacency = {node: [] for node in nodes}
    for edge in plan.get("dependency_edges", []):
        source, target = edge.get("from"), edge.get("to")
        if source not in node_set:
            errors.append(f"unknown_dependency_source:{source}")
            continue
        if target not in node_set:
            errors.append(f"unknown_dependency_target:{target}")
            continue
        if source == target:
            errors.append(f"self_dependency:{source}")
            continue
        adjacency[source].append(target)

    # Three-color DFS cycle detection; deterministic traversal for reproducible output.
    color = {node: 0 for node in nodes}
    stack: list[str] = []
    cycles: list[str] = []

    def visit(node: str) -> None:
        color[node] = 1
        stack.append(node)
        for nxt in sorted(adjacency[node]):
            if color[nxt] == 0:
                visit(nxt)
            elif color[nxt] == 1:
                start = stack.index(nxt)
                cycles.append(" -> ".join(stack[start:] + [nxt]))
        stack.pop()
        color[node] = 2

    for node in sorted(nodes):
        if color[node] == 0:
            visit(node)
    for cycle in cycles:
        errors.append(f"dependency_cycle:{cycle}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="OrchestrationPlan JSON file")
    parser.add_argument("--schema", type=Path, default=Path(__file__).resolve().parents[1] / "contracts/schemas/orchestration-plan.schema.json")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"INVALID_JSON: {exc}")
        return 2
    if jsonschema is None:
        print("SCHEMA_VALIDATION_UNAVAILABLE: install jsonschema to validate the contract")
        return 2
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema).validate(plan)
    except jsonschema.ValidationError as exc:
        print(f"SCHEMA_INVALID: {exc.message}")
        return 1
    except Exception as exc:
        print(f"SCHEMA_LOAD_ERROR: {exc}")
        return 2
    errors = validate_graph(plan)
    if errors:
        for error in errors:
            print(f"GRAPH_INVALID: {error}")
        return 1
    print("SCHEMA_VALID=PASS")
    print("DEPENDENCY_GRAPH=ACYCLIC")
    print("DISPATCHED=NO")
    return 0

if __name__ == "__main__":
    sys.exit(main())
