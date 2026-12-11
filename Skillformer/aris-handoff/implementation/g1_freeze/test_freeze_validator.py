import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from g1_freeze.freeze_validator import FreezeValidationError, main, validate_g1_freeze


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Workspace:
    """Synthetic contract, preregistration and policy in a temporary tree."""

    def __init__(self, root: Path):
        self.root = root
        self.config = root / "config"
        self.config.mkdir()
        (root / "runs").mkdir()
        self.contract = root / "contract.md"
        self.contract.write_text("frozen core", encoding="utf-8")
        self.manifest = root / "runs" / "manifest.json"
        self.manifest.write_text('{"roles": []}', encoding="utf-8")
        self.decision = root / "runs" / "approval.json"
        self.decision.write_text('{"approved": true}', encoding="utf-8")
        self.planned_b_target = root / "runs" / "y_b_planned.npy"
        self.prereg = self.config / "preregistration.json"
        self.policy = self.config / "execution_policy.json"
        self.payload = {
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "unresolved": {
                "seed_list": self.frozen([1001, 1002, 1003]),
                "D0_V0_A_B_parent_log_manifests": self.frozen(
                    {"manifest": "runs/manifest.json"}, evidence=[{"path": "../runs/manifest.json", "sha256": sha(self.manifest)}]
                ),
                "test_freeze_record": {"status": "OPEN_UNTIL_G1", "decision": {"path": "../runs/freeze_record.json"}},
            },
            "registered_additions": {"history_length": self.frozen({"past_s": 2})},
        }
        self.policy_payload = {"P0": {"formal_B_access_authorized": False}, "formal_test_unlock": False}
        self.write()

    def frozen(self, value, evidence=None):
        if evidence is None:
            evidence = [{"path": "../runs/approval.json", "sha256": sha(self.decision)}]
        return {"status": "FROZEN", "value": value, "basis": "registered before B", "evidence": evidence}

    def write(self):
        self.prereg.write_text(json.dumps(self.payload), encoding="utf-8")
        self.policy.write_text(json.dumps(self.policy_payload), encoding="utf-8")

    def validate(self, **overrides):
        kwargs = {
            "contract_path": self.contract, "expected_contract_sha256": sha(self.contract),
            "preregistration_path": self.prereg, "execution_policy_path": self.policy,
            "b_target_paths": [self.planned_b_target],
        }
        kwargs.update(overrides)
        return validate_g1_freeze(**kwargs)


class FreezeValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ws = Workspace(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    def test_fully_frozen_state_is_ready_for_signature_only(self):
        report = self.ws.validate()
        self.assertEqual(report["status"], "G1_READY_FOR_USER_SIGNATURE", report["blockers"])
        self.assertFalse(report["writes_files"])
        self.assertFalse(report["signs_or_unlocks"])
        self.assertEqual(report["b_targets_checked"], [{"path": str(self.ws.planned_b_target), "exists": False}])
        self.assertFalse((self.ws.root / "runs" / "freeze_record.json").exists())

    def test_registered_but_not_frozen_blocks(self):
        self.ws.payload["unresolved"]["seed_list"] = {"status": "REGISTERED", "decision": {"seeds": [1]}}
        self.ws.write()
        report = self.ws.validate()
        self.assertEqual(report["status"], "G1_NOT_READY")
        self.assertIn("unresolved.seed_list", report["not_frozen_items"])

    def test_frozen_without_evidence_blocks(self):
        for evidence in (None, []):
            entry = {"status": "FROZEN", "value": [1001], "basis": "registered before B"}
            if evidence is not None:
                entry["evidence"] = evidence
            self.ws.payload["unresolved"]["seed_list"] = entry
            self.ws.write()
            report = self.ws.validate()
            self.assertEqual(report["status"], "G1_NOT_READY")
            self.assertIn("unresolved.seed_list: FROZEN without evidence", report["blockers"])

    def test_frozen_needs_value_basis_and_matching_evidence(self):
        self.ws.payload["registered_additions"]["history_length"] = {"status": "FROZEN", "value": None, "basis": " "}
        self.ws.write()
        self.ws.manifest.write_text('{"roles": ["changed"]}', encoding="utf-8")
        blockers = " | ".join(self.ws.validate()["blockers"])
        self.assertIn("without a value", blockers)
        self.assertIn("without a basis", blockers)
        self.assertIn("evidence hash mismatch", blockers)
        self.ws.manifest.unlink()
        self.assertIn("evidence file missing", " | ".join(self.ws.validate()["blockers"]))

    def test_contract_hash_mismatch_blocks(self):
        report = self.ws.validate(expected_contract_sha256="0" * 64)
        self.assertIn("contract hash differs from the sealed core contract", report["blockers"])

    def test_b_must_still_be_locked(self):
        self.ws.policy_payload = {"P0": {"formal_B_access_authorized": True}, "formal_test_unlock": True}
        self.ws.write()
        blockers = " | ".join(self.ws.validate()["blockers"])
        self.assertIn("formal_test_unlock must be false", blockers)
        self.assertIn("formal_B_access_authorized must be false", blockers)

    def test_b_target_locations_are_required_and_checked(self):
        report = self.ws.validate(b_target_paths=[])
        self.assertIn("no B target location was checked; name every planned local Y_B path", report["blockers"])
        self.ws.planned_b_target.write_bytes(b"x")
        (self.ws.root / "runs" / "freeze_record.json").write_text("{}", encoding="utf-8")
        blockers = " | ".join(self.ws.validate()["blockers"])
        self.assertIn("B targets present before freeze", blockers)
        self.assertIn("a freeze record already exists", blockers)

    def test_freeze_record_item_must_still_be_open(self):
        self.ws.payload["unresolved"]["test_freeze_record"] = self.ws.frozen("signed")
        self.ws.write()
        self.assertIn("test_freeze_record must still be OPEN_UNTIL_G1 before validation", self.ws.validate()["blockers"])

    def test_validator_writes_nothing(self):
        before = sorted((path, path.stat().st_mtime_ns) for path in self.ws.root.rglob("*"))
        self.ws.validate()
        after = sorted((path, path.stat().st_mtime_ns) for path in self.ws.root.rglob("*"))
        self.assertEqual(before, after)

    def test_unreadable_inputs_raise(self):
        self.ws.prereg.write_text("[]", encoding="utf-8")
        with self.assertRaises(FreezeValidationError):
            self.ws.validate()

    def test_cli_exit_codes(self):
        seal = self.ws.root / "seal.json"
        seal.write_text(json.dumps({"files": [{"path": "idea-stage/docs/research_contract.md", "sha256": sha(self.ws.contract)}]}), encoding="utf-8")
        args = [
            "--contract", str(self.ws.contract), "--contract-seal", str(seal), "--preregistration", str(self.ws.prereg),
            "--execution-policy", str(self.ws.policy), "--b-target", str(self.ws.planned_b_target),
        ]
        with contextlib.redirect_stdout(io.StringIO()) as ready:
            self.assertEqual(main(args), 0)
        self.assertEqual(json.loads(ready.getvalue())["status"], "G1_READY_FOR_USER_SIGNATURE")
        self.ws.payload["unresolved"]["seed_list"] = {"status": "REGISTERED"}
        self.ws.write()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(args), 3)


class ProjectStateTests(unittest.TestCase):
    def test_current_project_preregistration_is_not_ready(self):
        root = Path(__file__).resolve().parents[2]
        paths = {
            "contract": root / "idea-stage" / "docs" / "research_contract.md",
            "seal": root / "CONTRACT_SEAL.json",
            "prereg": root / "config" / "preregistration.json",
            "policy": root / "config" / "execution_policy.json",
        }
        if not all(path.is_file() for path in paths.values()):
            self.skipTest("project handoff files are not beside this copy")
        seal = json.loads(paths["seal"].read_text(encoding="utf-8"))
        expected = next(item["sha256"] for item in seal["files"] if item["path"] == "idea-stage/docs/research_contract.md")
        report = validate_g1_freeze(
            contract_path=paths["contract"], expected_contract_sha256=expected,
            preregistration_path=paths["prereg"], execution_policy_path=paths["policy"],
            b_target_paths=[root / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "b_targets_not_extracted"],
        )
        self.assertEqual(report["status"], "G1_NOT_READY")
        self.assertEqual(report["frozen_items"], [])
        self.assertNotIn("contract hash differs from the sealed core contract", report["blockers"])


if __name__ == "__main__":
    unittest.main()
