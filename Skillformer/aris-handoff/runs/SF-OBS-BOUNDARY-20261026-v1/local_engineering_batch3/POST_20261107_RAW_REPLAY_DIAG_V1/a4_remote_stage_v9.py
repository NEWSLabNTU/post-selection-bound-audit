"""Authenticated A4 phase entry. A plan alone never authorizes a task."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REVIEWED = {
    "raw_replay_precision_v1.py": "e8dd34cc88ece2fd029ff028cb49ad0e65afa900e6c739631d8cdff7a0f1a3f9",
    "raw_replay_observation_v1.py": "69b46ff3ab1841fcca48d0146a3417b97d53cf654b0ff70c06bcb6693ed08847",
    "formal_training_boundary_v8.py": "02eff9c63bee326e3714490ad381770a4e8bcaf7e360ed2485a64fc04bae303d",
    "formal_training_run_v8.py": "e7662249d660ac0c295901426c51d06d4ad38f4b433a2097f3154e33f58ec713",
    "formal_s6_replay_diag_v2.py": "8c61436b96ebd93d93c1c53c7fd69123fcecbd3f5c4bdb221e01c34811649562",
    "formal_data_replay_load_v1.py": "9027253b0a93fd3d0747585af2914dfddc26d37f73455d078df082ace3b9743d",
    "raw_replay_scope_v2.py": "07f7c6829cf734380263383dc4e62643ece825d74a1fc6d411567822454acbff",
    "formal_a4_calibration_plan_gate_v1.py": "63432646652b1a460b9ef1d4550145ee849b9a168234396ce318262283ea4692",
    "formal_a4_calibration_plan_gate_v4.py": "4c17ff220d956d92cb0b9d223c892db2f1a4da0ca278c0152b4427c86322dfd1",
    "formal_calibration_run_v7.py": "4c8f43d45c75575a8f2f59ac58b953d4c455c75ddeb6b03d56a6bbb6be53fe16",
    "formal_training_run_v5.py": "196c816659020e2448f5a576e0d38e0c4a393c7ee8949f746dbb6953c2cde270",
    "formal_training_boundary_v5.py": "56ebbcddb353c56832e9e4b1899fc2e42305b8062a50facb43a31bd1fa160028",
    "formal_native_model_v2.py": "ae541f24b68ecb8f57725f0ef4675cc506f43963666daa3ba3a02e824ef63aa6",
    "formal_codec_train_v2.py": "469821f8962b35593c2ad22964c90c12eec63401ba9720611b6ae42c2b202a26",
    "formal_s6_train_v2.py": "3304eaa9a2bc288d0ab59007eddde99a5071ea81ab1854b98483f5842bd767b4",
    "formal_data_boundary_v5.py": "89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0",
    "formal_data_boundary_v3.py": "4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b",
    "formal_data_extract_v5.py": "32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44",
    "formal_data_extract_v3.py": "7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161",
    "formal_data_load_v5.py": "877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac",
    "formal_data_load_v3.py": "a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6",
    "formal_data_store_v5.py": "d5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b",
    "formal_data_supervisor_v3.py": "f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02",
    "formal_nuplan_source_v3.py": "8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c",
    "formal_nuplan_sql_v3.py": "bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03",
    "formal_nuplan_processor_v3.py": "45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c",
    "formal_time_grid_v3.py": "78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538",
}
SPEC_SCHEMA = "skillformer_a4_remote_action_v3"
CONTROL_KEYS = {"policy", "freeze", "parents", "contract", "request", "preregistration", "old_assets"}
PREDECESSOR_KEYS = {"codec_plan", "codec_completion", "codec_producer_request"}
GPU_INSUFFICIENT = "INSUFFICIENT_GPU_MEMORY_DO_NOT_START"


class GpuRefused(ValueError):
    def __init__(self, observation):
        super().__init__(GPU_INSUFFICIENT)
        self.observation = observation


def post_load_refusal(evidence_dir):
    path = evidence_dir / "post_load.json"
    if not path.is_file():
        return None
    with path.open("rb") as stream:
        raw = stream.read(16385)
    require(0 < len(raw) <= 16384, "post-load GPU observation size differs")
    observation = json.loads(raw)
    require(observation["schema"] == "skillformer_gpu_capacity_observation_v1"
            and observation["phase"] == "post_load", "post-load GPU observation identity differs")
    return observation if observation["decision"] in {"INSUFFICIENT", "UNKNOWN"} else None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(item, cap=8 << 20):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, "A4 pin fields differ")
    path = Path(item["path"])
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "A4 pin path differs")
    require(0 < path.stat().st_size <= cap, "A4 pin size differs: " + path.name)
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(0 < len(raw) <= cap and hashlib.sha256(raw).hexdigest() == item["sha256"],
            "A4 pin SHA/size differs: " + path.name)
    return raw


def codec_training_compatible(provenance_codes, producer, consumer):
    recorded = producer["training_code_sha256"]
    expected = dict(recorded)
    if consumer.get("diagnostic_observation") is True:
        require(consumer.get("calibration_stage") == "raw", "diagnostic codec reuse is raw only")
        from formal_training_boundary_v8 import DIAGNOSTIC_ADDITIONS
        additions = DIAGNOSTIC_ADDITIONS
        require(not any(name in expected for name in additions), "codec producer cannot use diagnostic modules")
        expected.update({name: REVIEWED[name] for name in additions})
    return (provenance_codes == recorded and expected == consumer["training_code_sha256"]
            and all(REVIEWED.get(name) == sha for name, sha in recorded.items()))


def check_codec(scope, plan, inputs, validated):
    """Verify metadata and bytes for both native arms, without deserializing here."""
    completion, producer = validated["predecessor"]
    request, hashes = scope["request"], scope["hashes"]
    entry = request["codec"]
    require(inputs["codec_completion"] == {"path": entry["completion_path"], "sha256": entry["completion_sha256"]}
            and Path(entry["completion_path"]).name == "completion.json"
            and completion["attempt_id"] == entry["producer_attempt_id"]
            and completion["request_sha256"] == entry["producer_request_sha256"]
            and completion["freeze_sha256"] == hashes["freeze"]
            and completion["provenance_sha256"] == entry["provenance_sha256"]
            and completion["checkpoint_sha256"] == entry["sha256"] == plan["predecessor"]["codec_checkpoint_sha256"],
            "same completed codec-1 reference required")
    require(entry["sha256"] not in scope["old_sha256"], "historical codec is forbidden")
    # The actual provenance includes every D0/V0 record ID. Use the approved
    # producer output cap, with the same compiled ceiling as the A4 transport.
    remaining = min(producer["limits"]["output_bytes"], 32 << 20) - len(pin(inputs["codec_completion"]))
    provenance_raw = pin({"path": entry["provenance_path"], "sha256": entry["provenance_sha256"]}, remaining)
    provenance = json.loads(provenance_raw)
    require(provenance.get("schema") == "skillformer_training_provenance_v3"
            and provenance.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and provenance.get("authorization_key") == "calibration_pilot"
            and all(provenance.get(key) == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and provenance["input_control_sha256"]["preregistration"] == hashes["preregistration"],
            "codec-1 provenance/controls differ")
    expected_data = {role: {kind: item["sha256"] for kind, item in parts.items()}
                     for role, parts in request["data_artifacts"].items()}
    result = provenance["result"]
    require(provenance["data_sha256"] == expected_data
            and codec_training_compatible(provenance["code_sha256"], producer, request)
            and provenance["R03_code_sha256"] == producer["code_sha256"] == request["code_sha256"]
            and provenance["model_sources"] == producer["model_sources"]
            and {k: v["sha256"] for k, v in producer["model_sources"].items()}
            == {k: v["sha256"] for k, v in request["model_sources"].items()}
            and provenance["training_request"] == producer["training"]
            and result["codec_id"] == "codec-1" and result["seed"] == 1 and result["epochs"] == 400
            and result["training_role"] == result["normalization_role"] == "D0"
            and result["selection_role"] == "V0", "codec-1 data/code/training provenance differs")
    # Raw replay consumes no codec weights. The accepted producer identity
    # and control provenance are checked without opening its checkpoint.


def run(spec, stage, preflight, supervised_deadline=None):
    started = time.monotonic()
    require(spec.get("status") == "READY_FOR_SEPARATE_USER_APPROVAL" and spec.get("schema") == SPEC_SCHEMA
            and spec.get("stage") == stage == "raw" and spec.get("not_confirmatory") is True, "A4 draft/identity differs")
    require(spec["module_sha256"] == REVIEWED, "reviewed A4 module closure differs")
    root = Path(spec["module_root"])
    require(root.is_absolute() and root.resolve() == root, "A4 module root differs")
    for name, expected in REVIEWED.items():
        pin({"path": str(root / name), "sha256": expected})
    sys.path.insert(0, str(root))
    from formal_a4_calibration_plan_gate_v4 import check_request, validate_plan
    from formal_calibration_run_v7 import (
        bounded_call, calibration_gate, read_training_controls, select_worker,
    )
    from formal_training_boundary_v8 import check_budget
    from formal_training_run_v5 import GpuCapacityError, observe_gpu

    plan = json.loads(pin(spec["plan"]))
    inputs = spec["predecessor"]
    if stage == "codec-1":
        require(inputs is None and plan.get("phase") == "codec-1", "A4 codec-1 phase differs")
        evidence = None
    else:
        require(isinstance(inputs, dict) and set(inputs) == PREDECESSOR_KEYS
                and plan.get("phase") == "native", "A4 native phase/predecessor differs")
        evidence = {name: pin(item) for name, item in inputs.items()}
    validated = validate_plan(plan, evidence)
    checks = spec["reuse_conditions"]
    require(isinstance(checks, list) and len(checks) == 5
            and [x["condition"] for x in checks] == list(range(1, 6))
            and all(isinstance(x["evidence_locations"], list) and x["evidence_locations"]
                    and all(isinstance(place, str) and place.strip() for place in x["evidence_locations"])
                    for x in checks), "five reuse evidence entries required")
    require(set(spec["controls"]) == CONTROL_KEYS, "A4 control fields differ")
    entries = {name: (Path(item["path"]), item["sha256"]) for name, item in spec["controls"].items()}
    extra = {name: entries.pop(name) for name in ("preregistration", "old_assets")}
    data, hashes = read_training_controls(entries, extra)
    require(hashes["preregistration"] == plan["preregistration_sha256"], "A4 preregistration differs from plan")
    scope = calibration_gate(data, hashes, Path(spec["output_dir"]))
    request = scope["request"]
    check_request(plan, spec["plan"]["sha256"], request, stage)
    if stage != "codec-1":
        updates = plan["u_rule"]["updates"]
        cap = spec["stage2_update_budget_cap"]
        require(spec["paired_provisional_updates"] == updates and type(cap) is int and cap >= updates,
                "paired U/budget differs")
        check_codec(scope, plan, inputs, validated)
    if preflight:
        return {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": stage,
                "arrays_read": False, "gpu_used": False}
    require(spec["per_task_user_execution_authorized"] is True, "task execution not separately approved")
    expiry = scope["auth"]["expires_at"]
    seconds_left = (datetime.fromisoformat(expiry) - datetime.now(timezone.utc)).total_seconds()
    require(type(supervised_deadline) in (int, float) and math.isfinite(supervised_deadline),
            "remote supervisor deadline required")
    deadline = min(started + request["limits"]["seconds"], time.monotonic() + seconds_left,
                   supervised_deadline)
    check_budget(deadline, expiry)
    require(request["training"]["device"] == "cuda:0", "A4 shared capacity requires the approved GPU device")
    cap = request["limits"]["gpu_memory_cap_mib"]
    evidence_dir = Path(spec["output_dir"]).parent / "gpu_checks"
    evidence_dir.mkdir(exist_ok=False)
    try:
        startup = observe_gpu(cap, "startup", evidence_dir)
    except GpuCapacityError as exc:
        raise GpuRefused(exc.observation) from exc
    scope.update(gpu_startup_observation=startup, gpu_evidence_dir=str(evidence_dir))
    check_budget(deadline, expiry)
    try:
        candidate = bounded_call(select_worker(scope), (scope, deadline), deadline)
    except (ValueError, RuntimeError) as exc:
        # The supervisor transmits an error string, so use the child's
        # structured observation to distinguish rejection from training failure.
        rejected = post_load_refusal(evidence_dir)
        if rejected is not None:
            raise GpuRefused(rejected) from exc
        raise
    checks = {phase: hashlib.sha256((evidence_dir / (phase + ".json")).read_bytes()).hexdigest()
              for phase in ("startup", "post_load")}
    require(candidate["status"] == "REPLAY_COMPLETE", "raw replay worker did not report completion")
    return dict(candidate, gpu_checks_sha256=checks)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("codec-1", "raw", "output_only"))
    parser.add_argument("--spec", required=True)
    parser.add_argument("--spec-sha256", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--supervised-deadline", type=float)
    args = parser.parse_args(argv)
    try:
        result = run(json.loads(pin({"path": args.spec, "sha256": args.spec_sha256})),
                     args.stage, args.preflight_only, args.supervised_deadline)
    except GpuRefused as exc:
        observation = exc.observation
        print(json.dumps({"status": GPU_INSUFFICIENT, "phase": observation["phase"],
                          "retry": False, "observation": observation}, sort_keys=True))
        return 3
    except (OSError, ValueError, KeyError, TypeError, ImportError, RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
