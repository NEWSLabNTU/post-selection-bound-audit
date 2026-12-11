"""Exercise the production A4 v2 CLI with draft/synthetic controls, without a worker."""

import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from prepare_a4_readiness_v1 import (ENTRY, HANDOFF, OLD_SHA, PREREG, REVIEWED, TOOLS,
                                    canonical, drafts, propose_prereg, role_manifests, sha, write)
from formal_a4_calibration_plan_gate_v1 import DESIGN_STATUS
from formal_data_boundary_v5 import CODE_FILES
from formal_training_boundary_v4 import TRAINING_FILES
from test_calibration_fixtures_v1 import CalibrationFixture
from test_formal_a4_calibration_plan_gate_v1 import valid_plan

DRAFT = HERE / "DRAFT_V1"
POLICY = HANDOFF / "config/execution_policy.json"
ENTRYPOINT = ENTRY / "a4_remote_stage_v2.py"


def write_pin(path, raw):
    path.write_bytes(raw)
    return {"path": str(path), "sha256": sha(raw)}


def invoke(label, script, args, code, stderr=None, expected_stdout=None):
    result = subprocess.run([sys.executable, "-I", "-B", str(script), *args],
                            capture_output=True, text=True, timeout=45)
    assert result.returncode == code, (label, result.returncode, result.stdout, result.stderr)
    assert result.stderr.strip() == (stderr or ""), (label, result.stderr)
    if expected_stdout is None:
        assert result.stdout == "", (label, result.stdout)
    else:
        assert json.loads(result.stdout) == expected_stdout, (label, result.stdout)
    return {"case": label, "exit_code": result.returncode, "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip()}


def entry_args(spec):
    return ["codec-1", "--spec", spec["path"], "--spec-sha256", spec["sha256"], "--preflight-only"]


def synthetic_spec(root, original_policy, prereg):
    fixture = CalibrationFixture(root)
    fixture.request["training"]["epochs"] = 400
    fixture.request["code_sha256"] = {name: sha((TOOLS / name).read_bytes()) for name in CODE_FILES}
    fixture.request["training_code_sha256"] = {name: sha((TOOLS / name).read_bytes())
                                               for name in TRAINING_FILES}
    fixture.request["calibration_code_sha256"] = {
        "formal_calibration_run_v3.py": REVIEWED["formal_calibration_run_v3.py"]}
    fixture.auth.update(tool_sha256=fixture.request["code_sha256"],
                        training_tool_sha256=fixture.request["training_code_sha256"],
                        calibration_tool_sha256=fixture.request["calibration_code_sha256"])
    data, hashes = fixture.controls()
    overlay = json.loads(data["policy"])
    policy_copy = json.loads(original_policy)
    policy_copy.update(overlay)
    policy_copy["calibration_pilot"]["preregistration_sha256"] = sha(prereg)
    data.update(policy=canonical(policy_copy), preregistration=prereg)
    controls = {key: write_pin(root / (key + ".control"), raw) for key, raw in data.items()}
    plan = valid_plan()
    plan["u_rule"]["updates"] = 20
    plan["stages"][0]["training"]["epochs"] = 400
    for stage in plan["stages"][1:]:
        stage["training"]["updates"] = 20
    for role, parts in fixture.request["data_artifacts"].items():
        for kind, item in parts.items():
            plan["data_scope"][role + "_" + kind + "_manifest_sha256"] = item["sha256"]
            # Preflight must not open artifacts, even synthetic ones.
            Path(item["path"]).unlink()
    spec = {"schema": "skillformer_a4_remote_action_v1",
            "status": "READY_FOR_SEPARATE_USER_APPROVAL", "stage": "codec-1",
            "not_confirmatory": True, "module_root": str(TOOLS),
            "module_sha256": REVIEWED, "controls": controls, "output_dir": str(fixture.output),
            "per_task_user_execution_authorized": False,
            "paired_provisional_updates": 20, "stage2_update_budget_cap": None,
            "codec_completion": {"path": None, "sha256": None},
            "reuse_conditions": [{"condition": i, "evidence_locations": ["SYNTHETIC TEST"]}
                                 for i in range(1, 6)]}
    return spec, plan, fixture.output


def verify_patch(original, proposed):
    proof = json.loads((DRAFT / "PREREGISTRATION_BYTE_CHECK_V1.json").read_bytes())
    a, b = proof["original_entry_span"]
    x, y = proof["proposed_entry_span"]
    assert original[:a] == proposed[:x] and original[b:] == proposed[y:]
    assert sha(original[:a]) == proof["common_prefix_sha256"]
    assert sha(original[b:]) == proof["common_suffix_sha256"]
    assert sha(proposed) == proof["candidate"]["sha256"]


def main():
    original_policy, original = POLICY.read_bytes(), PREREG.read_bytes()
    assert sha(original) == OLD_SHA
    proposed = (DRAFT / "PREREGISTRATION_K_FREEZE_PROPOSED_V1.json").read_bytes()
    verify_patch(original, proposed)
    real_draft = DRAFT / "A4_CODEC1_SPEC_V2_DRAFT.json"
    results = [invoke("real codec-1 draft", ENTRYPOINT, entry_args({
        "path": str(real_draft), "sha256": sha(real_draft.read_bytes())}), 2, "A4 draft/identity differs")]
    probe = DRAFT / "A4_GPU_IDLE_PROBE_APPROVAL_V1_DRAFT.json"
    results.append(invoke("real unapproved GPU probe draft", ENTRY / "a4_gpu_idle_probe_v1.py",
                          ["--approval", str(probe), "--approval-sha256", sha(probe.read_bytes())],
                          2, "separate status approval absent"))
    with tempfile.TemporaryDirectory(prefix="a4_codec1_readiness_") as temp:
        root = Path(temp)
        regenerated, freeze = propose_prereg(root)
        roles = {role: role_manifests(root, role) for role in ("D0", "V0")}
        index = write(root, "D0_V0_MANIFEST_SOURCE_PINS_V1.json", canonical({
            "status": "DRAFT_METADATA_ONLY_NOT_DEPLOYED", "roles": roles}))
        drafts(root, regenerated, freeze, roles, index)
        expected_drafts = {path.relative_to(DRAFT): path.read_bytes()
                           for path in DRAFT.rglob("*") if path.is_file()}
        reproduced_drafts = {path.relative_to(root): path.read_bytes()
                             for path in root.rglob("*") if path.is_file()}
        assert reproduced_drafts == expected_drafts
        current = root / "actual_prereg_copy"
        ready = root / "proposed_prereg_copy"
        current.mkdir()
        ready.mkdir()
        spec, plan, output = synthetic_spec(current, original_policy, original)
        next_spec, next_plan, next_output = synthetic_spec(ready, original_policy, proposed)

        def case(label, spec, plan, code, stderr=None, expected_stdout=None):
            variant = copy.deepcopy(spec)
            variant["plan"] = write_pin(root / "plan.json", canonical(plan))
            pin = write_pin(root / "spec.json", canonical(variant))
            results.append(invoke(label, ENTRYPOINT, entry_args(pin), code, stderr, expected_stdout))

        broken = copy.deepcopy(plan)
        broken["k_freeze"]["status"] = "PENDING_PREREGISTRATION_APPROVAL"
        case("K plan projection pending", spec, broken, 2, "A4 requires an actual reviewed user-frozen K")
        broken = copy.deepcopy(plan)
        broken["u_rule"]["updates"] = None
        case("provisional U absent", spec, broken, 2, "A4 provisional U/convergence rule differs")
        case("live prereg bytes copied with valid test U", spec, plan, 2,
             "A4 requires an approved K freeze with evidence")
        broken = copy.deepcopy(next_plan)
        broken["stages"][1]["training"]["codec_reference_sha256"] = None
        case("future codec digest absent", next_spec, broken, 2, "A4 codec reference SHA-256 differs")
        broken = copy.deepcopy(next_spec)
        broken["reuse_conditions"].pop()
        case("reuse evidence item missing", broken, next_plan, 2, "five reuse evidence entries required")
        assert plan["status"] == next_plan["status"] == DESIGN_STATUS
        assert next_spec["stage2_update_budget_cap"] is None
        case("proposed K bytes plus test U, numeric stage2 cap unset", next_spec, next_plan, 0,
             expected_stdout={"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": "codec-1",
                              "arrays_read": False, "gpu_used": False})
        assert not output.exists() and not next_output.exists()
    assert POLICY.read_bytes() == original_policy and PREREG.read_bytes() == original
    print(json.dumps({"status": "PASS_LOCAL_PREFLIGHT", "python": sys.version.split()[0],
                      "draft_files_reproduced_byte_for_byte": len(expected_drafts),
                      "live_policy_sha256_before_and_after": sha(original_policy),
                      "live_preregistration_sha256_before_and_after": sha(original),
                      "worker_started": False, "ssh_popen_exercised": False, "cases": results},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
