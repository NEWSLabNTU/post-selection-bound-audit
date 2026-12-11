"""A4 v2 phase regression using real v3 CLI and parent completion writer."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
sys.path[:0] = [str(HERE), str(TOOLS)]

import a4_remote_stage_v3 as stage
import formal_a4_calibration_plan_gate_v2 as gate
from formal_data_boundary_v5 import CODE_FILES, canonical, digest
from formal_training_boundary_v4 import TRAINING_FILES
from formal_training_run_v4 import accept_candidate
from test_calibration_fixtures_v1 import CalibrationFixture
from test_formal_a4_calibration_plan_gate_v1 import valid_plan


def pinned(path, raw):
    path.write_bytes(raw)
    return {"path": str(path), "sha256": digest(raw)}


def local_sha(path):
    return digest(Path(path).read_bytes())


def modules(path):
    path.mkdir()
    for name, expected in stage.REVIEWED.items():
        source = HERE / name if (HERE / name).is_file() else TOOLS / name
        assert local_sha(source) == expected, name
        shutil.copyfile(source, path / name)


def fixture(root, module_root, phase_plan, task, predecessor=None, codec=None):
    base = CalibrationFixture(root)
    if task != "codec-1":
        base.s6(task)
        base.request["codec"] = codec
    base.request["training"].update(next(x["training"] for x in phase_plan["stages"] if x["stage"] == task))
    base.request["training"].pop("codec_reference_sha256", None)
    base.request["limits"] = next(x["limits"] for x in phase_plan["stages"] if x["stage"] == task)
    base.request["code_sha256"] = {n: stage.REVIEWED[n] for n in CODE_FILES}
    base.request["training_code_sha256"] = {n: stage.REVIEWED[n] for n in TRAINING_FILES}
    base.request["calibration_code_sha256"] = {"formal_calibration_run_v3.py": stage.REVIEWED["formal_calibration_run_v3.py"]}
    base.request["attempt_id"] = "SYNTHETIC-ONLY-" + task
    base.auth.update(limits=base.request["limits"], tool_sha256=base.request["code_sha256"],
                     training_tool_sha256=base.request["training_code_sha256"],
                     calibration_tool_sha256=base.request["calibration_code_sha256"])
    prereg_sha = digest(canonical(base.prereg))
    for role, parts in base.request["data_artifacts"].items():
        for kind, item in parts.items():
            # The fixture shares role metadata across all three synthetic requests.
            phase_plan["data_scope"][f"{role}_{kind}_manifest_sha256"] = item["sha256"]
            Path(item["path"]).unlink()
    phase_plan["preregistration_sha256"] = prereg_sha
    plan_pin = pinned(root / "plan.json", canonical(phase_plan))
    base.request.update(a4_plan_sha256=plan_pin["sha256"], a4_plan_phase=phase_plan["phase"],
                        preregistration_sha256=prereg_sha)
    control, extra = base.entries()
    spec = {"schema": stage.SPEC_SCHEMA, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "stage": task, "not_confirmatory": True, "module_root": str(module_root),
            "module_sha256": stage.REVIEWED, "plan": plan_pin, "predecessor": predecessor,
            "controls": {name: {"path": str(value[0]), "sha256": value[1]}
                         for name, value in {**control, **extra}.items()},
            "output_dir": str(base.output), "per_task_user_execution_authorized": False,
            "reuse_conditions": [{"condition": n, "evidence_locations": ["SYNTHETIC ONLY"]}
                                 for n in range(1, 6)],
            "paired_provisional_updates": phase_plan["u_rule"]["updates"],
            "stage2_update_budget_cap": 40 if task != "codec-1" else None}
    return spec, base


def synthetic_completion(base, spec):
    request = base.request
    _, hashes = base.controls()
    base.output.mkdir()
    checkpoint = pinned(base.output / "checkpoint.pt", b"SYNTHETIC CHECKPOINT BYTES -- no training\n")
    provenance = {
        "schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",
        "authorization_key": "calibration_pilot", "attempt_id": request["attempt_id"],
        "request_sha256": spec["controls"]["request"]["sha256"], "contract_id": gate.CONTRACT_ID,
        "freeze_sha256": hashes["freeze"], "checkpoint_sha256": checkpoint["sha256"],
        "input_control_sha256": hashes, "training_request": request["training"],
        "code_sha256": request["training_code_sha256"], "R03_code_sha256": request["code_sha256"],
        "model_sources": request["model_sources"],
        "data_sha256": {role: {kind: x["sha256"] for kind, x in group.items()}
                        for role, group in request["data_artifacts"].items()},
        "result": {"codec_id": "codec-1", "seed": 1, "epochs": 400,
                   "training_role": "D0", "selection_role": "V0", "normalization_role": "D0"},
    }
    provenance_pin = pinned(base.output / "provenance.json", canonical(provenance))
    # The writer sees a synthetic candidate, not a worker or training result.
    result = accept_candidate(
        {"request": request, "hashes": hashes, "output": str(base.output), "auth": base.auth},
        {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": checkpoint["sha256"],
         "provenance_sha256": provenance_pin["sha256"], "artifact_bytes": 4096}, time.monotonic() + 60)
    completion = {"path": str(base.output / "completion.json"), "sha256": result["completion_sha256"]}
    codec = dict(checkpoint, completion_path=completion["path"], completion_sha256=completion["sha256"],
                 provenance_path=provenance_pin["path"], provenance_sha256=provenance_pin["sha256"],
                 producer_attempt_id=request["attempt_id"],
                 producer_request_sha256=spec["controls"]["request"]["sha256"])
    previous = {"codec_plan": spec["plan"], "codec_completion": completion,
                "codec_producer_request": spec["controls"]["request"]}
    return previous, codec


def phased():
    v1 = valid_plan()
    codec = copy.deepcopy(v1)
    codec.update(schema=gate.PLAN_SCHEMA, phase="codec-1", stages=[v1["stages"][0]], predecessor=None)
    codec["stages"][0]["training"]["epochs"] = 400
    for plan in (codec, v1):
        plan["u_rule"]["updates"] = 20
    native = copy.deepcopy(v1)
    native.update(schema=gate.PLAN_SCHEMA, phase="native", stages=v1["stages"][1:])
    for item in native["stages"]:
        item["training"]["updates"] = 20
    return codec, native


class TestPhasedEntry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        evidence = HERE / "test-evidence"
        evidence.mkdir(exist_ok=True)
        cls.temp = tempfile.TemporaryDirectory(prefix="phased_", dir=evidence)
        cls.root = Path(cls.temp.name)
        cls.module_root = cls.root / "modules"
        modules(cls.module_root)
        codec, native = phased()
        (cls.root / "codec").mkdir()
        cls.codec, base = fixture(cls.root / "codec", cls.module_root, codec, "codec-1")
        cls.preflight_before_completion = cls.call(cls.codec)
        cls.predecessor, codec_entry = synthetic_completion(base, cls.codec)
        native["predecessor"] = {name + "_sha256": pin["sha256"] for name, pin in cls.predecessor.items()}
        native["predecessor"]["codec_checkpoint_sha256"] = codec_entry["sha256"]
        for item in native["stages"]:
            item["training"]["codec_reference_sha256"] = codec_entry["sha256"]
        cls.tasks = {}
        for task in ("raw", "output_only"):
            folder = cls.root / task
            folder.mkdir()
            cls.tasks[task], _ = fixture(folder, cls.module_root, native, task, cls.predecessor, codec_entry)
        cls.native = copy.deepcopy(native)
        cls.evidence = {name: Path(item["path"]).read_bytes() for name, item in cls.predecessor.items()}

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    @classmethod
    def call(cls, spec):
        pin = pinned(cls.root / "stage-spec.json", canonical(spec))
        return subprocess.run([sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v3.py"),
                               spec["stage"], "--spec", pin["path"], "--spec-sha256", pin["sha256"],
                               "--preflight-only"], capture_output=True, text=True, timeout=45)

    def rejected(self, spec, expected):
        result = self.call(spec)
        self.assertEqual(result.returncode, 2, (result.stdout, result.stderr))
        self.assertIn(expected, result.stderr)

    def plan_variant(self, plan, evidence=None):
        spec = copy.deepcopy(self.tasks["raw"])
        spec["plan"] = pinned(self.root / "modified-plan.json", canonical(plan))
        if evidence:
            spec["predecessor"].update(evidence)
        return spec

    def test_three_real_preflights(self):
        for result in (self.preflight_before_completion, *(self.call(spec) for spec in self.tasks.values())):
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"], "A4_PREFLIGHT_ONLY_NO_EXECUTION")
            self.assertFalse(json.loads(result.stdout)["arrays_read"])
            self.assertFalse(json.loads(result.stdout)["gpu_used"])
        self.assertFalse(any(Path(spec["output_dir"]).exists() for spec in self.tasks.values()))

    def test_cross_phase_mutations(self):
        for key in gate.INHERITED:
            with self.subTest(key=key):
                plan = copy.deepcopy(self.native)
                if key == "data_scope":
                    plan[key]["D0_inputs_manifest_sha256"] = "a" * 64
                elif key == "k_freeze":
                    plan[key]["freeze_record_sha256"] = "a" * 64
                elif key == "u_rule":
                    plan[key]["updates"] = 40
                    for item in plan["stages"]:
                        item["training"]["updates"] = 40
                else:
                    plan[key] = "a" * 64
                self.rejected(self.plan_variant(plan), "A4 phases differ: " + key)

    def test_completion_and_checkpoint_mutations(self):
        for update in ({"status": "PENDING"}, {"parent_supervision": "FAILED"}, {"child_exit_code": 2},
                       {"child_exit_code": False}, {"checkpoint_sha256": "f" * 64}):
            with self.subTest(update=update):
                plan = copy.deepcopy(self.native)
                completion = dict(json.loads(self.evidence["codec_completion"]), **update)
                changed = self.root / "modified-completion"
                changed.mkdir(exist_ok=True)
                pin = pinned(changed / "completion.json", canonical(completion))
                plan["predecessor"]["codec_completion_sha256"] = pin["sha256"]
                expected = "checkpoint SHA differs" if "checkpoint_sha256" in update else "not accepted"
                self.rejected(self.plan_variant(plan, {"codec_completion": pin}), expected)
        path = Path(json.loads(Path(self.tasks["raw"]["controls"]["request"]["path"]).read_bytes())["codec"]["path"])
        raw = path.read_bytes()
        try:
            path.write_bytes(raw + b"fault")
            self.rejected(self.tasks["raw"], "checkpoint.pt")
        finally:
            path.write_bytes(raw)

    def test_tampered_first_plan_and_early_native(self):
        original = json.loads(self.evidence["codec_plan"])
        early = copy.deepcopy(original)
        early["stages"].append(self.native["stages"][0])
        spec = dict(self.codec, plan=pinned(self.root / "early-native.json", canonical(early)))
        self.rejected(spec, "phase stage count differs")
        # Reseal the file pin but keep the digest fixed by phase two.
        original["stages"][0]["limits"]["seconds"] += 1
        pin = pinned(self.root / "tampered-codec-plan.json", canonical(original))
        self.rejected(self.plan_variant(self.native, {"codec_plan": pin}), "predecessor SHA differs: codec_plan")
        # Resealing the phase-two pointer as well still conflicts with the accepted producer.
        plan = copy.deepcopy(self.native)
        plan["predecessor"]["codec_plan_sha256"] = pin["sha256"]
        self.rejected(self.plan_variant(plan, {"codec_plan": pin}), "request/plan identity differs")

    def test_native_real_scale_synthetic_provenance_size(self):
        path = self.root / "large_codec"
        path.mkdir()
        native_path = self.root / "large_native"
        native_path.mkdir()
        request = json.loads(Path(self.tasks["raw"]["controls"]["request"]["path"]).read_bytes())
        codec = request["codec"]
        provenance = json.loads(Path(codec["provenance_path"]).read_bytes())
        provenance["record_ids"] = {role: [digest(f"synthetic:{role}:{i}".encode()) for i in range(size)]
                                    for role, size in (("D0", 60830), ("V0", 78437))}
        raw = canonical(provenance)
        self.assertGreater(len(raw), 8 << 20)
        provenance_pin = pinned(path / "provenance.json", raw)
        completion = dict(json.loads(self.evidence["codec_completion"]), provenance_sha256=provenance_pin["sha256"])
        completion_pin = pinned(path / "completion.json", canonical(completion))
        new_codec = dict(codec, completion_path=completion_pin["path"], completion_sha256=completion_pin["sha256"],
                         provenance_path=provenance_pin["path"], provenance_sha256=provenance_pin["sha256"])
        plan = copy.deepcopy(self.native)
        plan["predecessor"]["codec_completion_sha256"] = completion_pin["sha256"]
        link = dict(self.predecessor, codec_completion=completion_pin)
        spec, _ = fixture(native_path, self.module_root, plan, "raw", link, new_codec)
        result = self.call(spec)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_original_gate_invariants_in_v2(self):
        base = json.loads(self.evidence["codec_plan"])
        mutations = [
            lambda x: x["authorization_boundary"].update(authorization_key="formal_training"),
            lambda x: x["authorization_boundary"].update(purpose="engineering"),
            lambda x: x["authorization_boundary"].update(engineering_mode=True),
            lambda x: x["authorization_boundary"].update(formal_training_unlock_supplied=True),
            lambda x: x["data_scope"].update(roles=["D0", "V0", "A"]),
            lambda x: x["data_scope"].update(roles=["D0", "V0", "B"]),
            lambda x: x["data_scope"].update(future_or_B_access=True),
            lambda x: x["k_freeze"].update(status="PENDING"),
            lambda x: x["k_freeze"].update(actual_K_frozen=False),
            lambda x: x["k_freeze"].update(selection_receipt_sha256="bad"),
            lambda x: x["u_rule"].update(updates=19),
            lambda x: x["u_rule"].update(updates=201),
            lambda x: x["u_rule"].update(validation_intervals=19),
            lambda x: x["u_rule"].update(automatic_U_freeze=True),
            lambda x: x["u_rule"].update(stage2_budget_cap_required=False),
            lambda x: x["stages"][0].update(retry=True),
            lambda x: x["stages"][0].update(approval_state="APPROVED"),
            lambda x: x["stages"][0]["training"].update(epochs=399),
            lambda x: x["stages"][0]["limits"].update(seconds=0),
            lambda x: x["stages"][0]["limits"].update(output_bytes=0),
            lambda x: x["execution"].update(max_parallel_runs=2),
            lambda x: x["execution"].update(queue_authorized=True),
            lambda x: x["execution"].update(automatic_retry=True),
            lambda x: x["execution"].update(cross_model_review_required=False),
            lambda x: x["execution"].update(gpu_memory_used_below_mib=2048),
            lambda x: x["execution"].update(per_task_user_approval_required=False),
        ]
        result = gate.validate_plan(base)
        self.assertFalse(result["execution_authorized"] or result["formal_training_unlocked"]
                         or result["actual_U_frozen"])
        for index, change in enumerate(mutations):
            with self.subTest(index=index):
                plan = copy.deepcopy(base)
                change(plan)
                with self.assertRaises(gate.A4PlanError):
                    gate.validate_plan(plan)
        for change in (lambda p: p["stages"].reverse(),
                       lambda p: p["stages"][0]["training"].update(seed=1002),
                       lambda p: p["stages"][1]["training"].update(updates=40)):
            plan = copy.deepcopy(self.native)
            change(plan)
            with self.assertRaises(gate.A4PlanError):
                gate.validate_plan(plan, self.evidence)
        broken = copy.deepcopy(self.codec)
        broken["reuse_conditions"].pop()
        self.rejected(broken, "five reuse evidence entries required")


if __name__ == "__main__":
    unittest.main(verbosity=2)
