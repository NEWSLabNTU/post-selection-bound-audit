"""Regression: A4 task limits include control authentication time."""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
TOOLS = ROOT / "aris-handoff" / "tools"
sys.path[:0] = [str(HERE), str(TOOLS)]

import a4_remote_stage_v2 as stage_entry
import formal_calibration_run_v3 as calibration
from test_calibration_fixtures_v1 import CalibrationFixture
from test_formal_a4_calibration_plan_gate_v1 import valid_plan
from formal_data_boundary_v3 import canonical
from formal_data_boundary_v5 import CODE_FILES
from formal_training_boundary_v4 import TRAINING_FILES


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    Path(path).write_bytes(canonical(value))
    return {"path": str(Path(path)), "sha256": sha(path)}


def main():
    with tempfile.TemporaryDirectory(prefix="a4_timeout_v2_") as td:
        root = Path(td)
        fixture = CalibrationFixture(root)
        fixture.request["training"]["epochs"] = 400
        fixture.request["limits"]["seconds"] = 120
        fixture.request["code_sha256"] = {name: sha(TOOLS / name) for name in CODE_FILES}
        fixture.request["training_code_sha256"] = {name: sha(TOOLS / name) for name in TRAINING_FILES}
        fixture.request["calibration_code_sha256"] = {
            "formal_calibration_run_v3.py": sha(TOOLS / "formal_calibration_run_v3.py")}
        fixture.auth.update(
            tool_sha256=fixture.request["code_sha256"],
            training_tool_sha256=fixture.request["training_code_sha256"],
            calibration_tool_sha256=fixture.request["calibration_code_sha256"])
        entries, extras = fixture.entries()
        controls = {key: {"path": str(value[0]), "sha256": value[1]}
                    for key, value in {**entries, **extras}.items()}
        plan = valid_plan()
        plan["stages"][0]["training"]["epochs"] = 400
        for role, parts in fixture.request["data_artifacts"].items():
            for kind, item in parts.items():
                plan["data_scope"][role + "_" + kind + "_manifest_sha256"] = item["sha256"]
        plan_pin = write(root / "plan.json", plan)
        spec = {
            "schema": "skillformer_a4_remote_action_v1",
            "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "stage": "codec-1",
            "not_confirmatory": True,
            "module_root": str(TOOLS),
            "module_sha256": stage_entry.REVIEWED,
            "plan": plan_pin,
            "controls": controls,
            "output_dir": str(fixture.output),
            "per_task_user_execution_authorized": True,
            "paired_provisional_updates": 20,
            "stage2_update_budget_cap": 200,
            "codec_completion": {"path": str(root / "unused.json"), "sha256": "0" * 64},
            "reuse_conditions": [
                {"condition": index, "evidence_locations": ["SYNTHETIC ONLY"]}
                for index in range(1, 6)],
        }
        clock = {"now": 0.0}
        original_read = calibration.read_training_controls

        def delayed_read(*args, **kwargs):
            result = original_read(*args, **kwargs)
            clock["now"] = 121.0
            return result

        captured = {}

        def fake_bounded_call(worker, args, deadline):
            captured["deadline"] = deadline
            return {"synthetic": True}

        with patch.object(stage_entry.time, "monotonic", side_effect=lambda: clock["now"]), \
             patch.object(calibration, "read_training_controls", side_effect=delayed_read), \
             patch.object(calibration, "bounded_call", side_effect=fake_bounded_call), \
             patch.object(calibration, "training_worker", new=object()), \
             patch.object(calibration, "accept_candidate",
                          side_effect=lambda scope, candidate, deadline: {"deadline": deadline}):
            result = stage_entry.run(copy.deepcopy(spec), "codec-1", False)
        assert captured["deadline"] == 120.0, captured
        assert result["deadline"] == 120.0, result
        assert not fixture.output.exists()
        print(json.dumps({"status": "PASS", "whole_task_deadline": 120.0,
                          "control_authentication_finished_at": 121.0,
                          "worker_process_started": False}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
