"""Executable schema and handoff checks for the simulated greenfield fixture."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


FIXTURE_ROOT = Path(__file__).resolve().parent
ECOSYSTEM_ROOT = FIXTURE_ROOT.parents[2]
SCHEMA_ROOT = ECOSYSTEM_ROOT / "contracts" / "json-schema"

ARTIFACTS = {
    "artifacts/product-brief.json": (
        "product-brief.schema.json",
        "software-construction.ProductBrief@1.0.0:PB-HANDOVER-001",
    ),
    "artifacts/requirement.json": (
        "requirement-v2.schema.json",
        "software-construction.Requirement@2.0.0:REQ-HANDOVER-001",
    ),
    "artifacts/requirements-baseline.json": (
        "requirements-baseline.schema.json",
        "software-construction.RequirementsBaseline@1.0.0:RB-HANDOVER-001",
    ),
    "artifacts/architecture-decision.json": (
        "architecture-decision.schema.json",
        "ArchitectureDecision@1.0.0:ADR-HANDOVER-001",
    ),
    "artifacts/design-artifact.json": (
        "design-artifact.schema.json",
        "DesignArtifact@1.0.0:ART-HANDOVER-001",
    ),
    "artifacts/api-contract.json": (
        "api-contract-artifact.schema.json",
        "software-construction.APIContractArtifact@1.0.0:API-HANDOVER-001",
    ),
    "artifacts/implementation-artifact.json": (
        "implementation-artifact.schema.json",
        "software-construction.ImplementationArtifact@1.0.0:IMPL-HANDOVER-001",
    ),
    "artifacts/validation-result.json": (
        "validation-result.schema.json",
        "ValidationResult@1.0.0:VAL-HANDOVER-FIXTURE-001",
    ),
}

EXPECTED_HANDOFFS = [
    ("product-manager", "requirements-analyst"),
    ("requirements-analyst", "solution-architect"),
    ("solution-architect", "api-contract-architect"),
    ("api-contract-architect", "backend-engineer"),
    ("backend-engineer", "quality-engineer"),
    ("quality-engineer", "delivery-orchestrator"),
]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_schema(schema_name: str) -> dict:
    schema = read_json(SCHEMA_ROOT / schema_name)
    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        raise AssertionError(f"{schema_name} does not declare Draft 2020-12")
    Draft202012Validator.check_schema(schema)
    return schema


def validate_document(instance: dict, schema_name: str) -> None:
    schema = load_schema(schema_name)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda error: list(error.path))
    if errors:
        details = "; ".join(
            f"{'/'.join(map(str, error.path)) or '<root>'}: {error.message}"
            for error in errors
        )
        raise AssertionError(f"{schema_name}: {details}")


def all_handoffs() -> list[Path]:
    return sorted((FIXTURE_ROOT / "handoffs").glob("*.json"))


class GreenfieldFixtureTests(unittest.TestCase):
    def test_all_artifact_contracts_validate(self) -> None:
        actual_paths = {
            path.relative_to(FIXTURE_ROOT).as_posix()
            for path in (FIXTURE_ROOT / "artifacts").glob("*.json")
        }
        self.assertEqual(actual_paths, set(ARTIFACTS))
        for relative_path, (schema_name, _) in ARTIFACTS.items():
            with self.subTest(artifact=relative_path):
                artifact = read_json(FIXTURE_ROOT / relative_path)
                validate_document(artifact, schema_name)

    def test_all_handoffs_validate_and_are_accepted(self) -> None:
        handoffs = all_handoffs()
        self.assertEqual(len(handoffs), len(EXPECTED_HANDOFFS))
        for path in handoffs:
            with self.subTest(handoff=path.name):
                handoff = read_json(path)
                validate_document(handoff, "handoff.schema.json")
                self.assertEqual(handoff["status"], "accepted")
                self.assertTrue(handoff["artifact_refs"])
                self.assertEqual(handoff["open_items"], [])

    def test_handoffs_form_the_expected_role_sequence(self) -> None:
        observed = [
            (read_json(path)["source_skill"], read_json(path)["target_skill"])
            for path in all_handoffs()
        ]
        self.assertEqual(observed, EXPECTED_HANDOFFS)

    def test_artifact_refs_resolve_to_matching_contracts(self) -> None:
        expected_refs = set()
        for relative_path, (_, identity) in ARTIFACTS.items():
            expected_refs.add(f"{relative_path}#{identity}")

        referenced = set()
        for handoff_path in all_handoffs():
            handoff = read_json(handoff_path)
            for reference in handoff["artifact_refs"]:
                relative_path, separator, identity = reference.partition("#")
                self.assertTrue(separator, f"reference has no contract identity: {reference}")
                self.assertIn(relative_path, ARTIFACTS, reference)
                target = (FIXTURE_ROOT / relative_path).resolve()
                self.assertTrue(target.is_relative_to(FIXTURE_ROOT.resolve()), reference)
                self.assertTrue(target.is_file(), reference)
                self.assertEqual(identity, ARTIFACTS[relative_path][1], reference)
                referenced.add(reference)

        self.assertEqual(referenced, expected_refs)

    def test_requirement_design_and_implementation_traceability(self) -> None:
        requirement = read_json(FIXTURE_ROOT / "artifacts/requirement.json")
        baseline = read_json(FIXTURE_ROOT / "artifacts/requirements-baseline.json")
        decision = read_json(FIXTURE_ROOT / "artifacts/architecture-decision.json")
        design = read_json(FIXTURE_ROOT / "artifacts/design-artifact.json")
        api = read_json(FIXTURE_ROOT / "artifacts/api-contract.json")
        implementation = read_json(
            FIXTURE_ROOT / "artifacts/implementation-artifact.json"
        )
        validation = read_json(FIXTURE_ROOT / "artifacts/validation-result.json")

        self.assertEqual(baseline["requirements"][0]["requirement_id"], requirement["requirement_id"])
        self.assertIn(requirement["requirement_id"], decision["source_requirement_ids"])
        self.assertIn(requirement["requirement_id"], design["source_requirement_ids"])
        self.assertIn(requirement["requirement_id"], api["requirement_refs"])
        self.assertIn(decision["decision_id"], api["decision_refs"])
        self.assertIn(requirement["requirement_id"], implementation["requirement_refs"])
        self.assertIn(api["artifact_id"], implementation["api_contract_refs"])
        self.assertEqual(
            implementation["implementation_status"], "Not Implemented"
        )
        self.assertEqual(implementation["verification_status"], "Not Assessed")
        self.assertEqual(
            validation["subject_ref"],
            "artifacts/implementation-artifact.json#"
            "software-construction.ImplementationArtifact@1.0.0:"
            f"{implementation['artifact_id']}",
        )
        self.assertEqual(validation["validation_type"], "schema")
        self.assertEqual(validation["status"], "passed")

    def test_referenced_content_files_exist_and_are_explicitly_simulated(self) -> None:
        for relative_path in (
            "notes/design-outline.md",
            "notes/api-outline.md",
            "notes/implementation-not-performed.md",
        ):
            with self.subTest(content=relative_path):
                self.assertTrue((FIXTURE_ROOT / relative_path).is_file())

        for relative_path in ARTIFACTS:
            artifact = read_json(FIXTURE_ROOT / relative_path)
            content_ref = artifact.get("content_ref")
            if content_ref:
                with self.subTest(artifact=relative_path):
                    self.assertTrue((FIXTURE_ROOT / content_ref).is_file())

        implementation_note = (
            FIXTURE_ROOT / "notes/implementation-not-performed.md"
        ).read_text(encoding="utf-8")
        self.assertIn("no source code", implementation_note)

        validation = read_json(FIXTURE_ROOT / "artifacts/validation-result.json")
        for evidence_ref in validation["evidence_refs"]:
            evidence_path = (
                FIXTURE_ROOT.parent / evidence_ref
                if evidence_ref == "greenfield-slice-report.md"
                else FIXTURE_ROOT / evidence_ref
            )
            with self.subTest(evidence=evidence_ref):
                self.assertTrue(evidence_path.is_file())

        product_brief = read_json(FIXTURE_ROOT / "artifacts/product-brief.json")
        self.assertEqual(product_brief["handoff"]["status"], "accepted")

    def test_qg_evidence_referrals_preserve_independence(self) -> None:
        referrals_doc = read_json(FIXTURE_ROOT / "qg-referrals.json")
        self.assertEqual(referrals_doc["overall_chain_status"], "BLOCKED")
        referrals = referrals_doc["referrals"]
        self.assertEqual([r["gate_id"] for r in referrals], [f"QG-{i}" for i in range(1, 7)])
        for entry in referrals:
            with self.subTest(gate=entry["gate_id"]):
                self.assertEqual(entry["verdict_status"], "NOT ASSESSED")
                self.assertTrue(entry["evidence_refs"])
                for ref in entry["evidence_refs"]:
                    rel_path = ref.partition("#")[0]
                    target = (FIXTURE_ROOT / rel_path).resolve()
                    self.assertTrue(target.is_relative_to(FIXTURE_ROOT.resolve()), ref)
                    self.assertTrue(target.is_file(), ref)


if __name__ == "__main__":
    unittest.main(verbosity=2)
