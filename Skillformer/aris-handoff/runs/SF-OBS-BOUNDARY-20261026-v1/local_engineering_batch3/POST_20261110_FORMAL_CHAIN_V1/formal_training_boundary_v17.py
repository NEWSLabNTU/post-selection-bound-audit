"""R06 standard-library gate for the registered stabilization amendment (v11).
v17 (2026-11-13, package 1 round 2; closure-only, ENGINEERING_DECISIONS_V1 decision 1: the formal gate stays closed and
is renumbered to boundary v18):
- Closure: run v17 and trainer v8 (findings 5, 6, 7) and the shared failure_kind_v1 join the reviewed training
  closure; trainer v7 leaves it (trainer v8 does not import it); trainer v6 stays (v8 imports it).
- Codex P1 round 1 finding 4 (recorder quota not enforced at admission): RECORDER_QUOTA_BYTES (320 MiB, DD5 D5 and
  design V5 C7) and RECORDER_BLOCK (the 2026-11-08 cadences) are code constants; `check_recorder_block` is the one
  choke point, called by `common_gate` before any route reads arrays, loads a codec or touches the GPU, and again by
  run v17 as the first statement of the worker. An S6 request must carry exactly RECORDER_BLOCK (types and values);
  a cap above the quota (or any other value) is refused. `common_gate` also requires canonical request bytes
  (duplicate keys, NaN/Infinity and non-canonical encodings refused; integration conflict C13).
- updates_U in STABILIZATION_RULES stays the registered text: amendment v6.1 changes how U is determined but the
  preregistration file is rewritten only by the step-2 preregistration write; boundary v18 will bind that write.
v16 (2026-11-10, step-2 formal chain, FORMAL_GRID_CHAIN_DESIGN_V5): closure names only, plus a closed formal gate.
- The reviewed training closure becomes run v16 and trainer v7. Trainer v7 imports trainer v6, so both stay listed.
- `common_gate` is unchanged. Batch E's dedicated entry builds on it, as the diagnostic entry built on v15's.
- `formal_gate` refuses every job. Formal S6 needs the step-2 registration (frozen grids, attention, U), which does
  not exist yet; its gate is boundary v17 (design C1), written against that registration's format. The diagnostic
  batch keeps boundary v15.
v15 (2026-11-08 stabilization diagnostics): closure names only; the reviewed training closure is run v15,
native model v4, trainer v6 and diagnostic recorder v1, in addition to the unchanged v2/v3 modules it imports.

v11 (deployment review 1): closure names only (run v11, prefix persistence v2).
v12 (deployment re-review): closure names only (run v12, prefix persistence v3).
v13 (Codex review of fix2): closure names only (run v13).
v14 (Codex review of fix3): closure names only (run v14).

v10: exact check of the four registered stabilization keys (initialization, stable FP64
norm fallback, prefix validation, prefix-based U); native model v3, trainer v5 and prefix
persistence join the reviewed training closure; S6 jobs need an explicit prefix storage cap.

Contract sections 5/9/12. Local engineering permission never opens this gate.
R05 supplies its separate calibration predicate later; formal S6 requires its
frozen parameters, including explicit U. Control bytes are authenticated once.
"""
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import (CONTRACT, BoundaryError, canonical, digest, load_controls,
                                     read_verified, require, validate_frozen_roles, validate_tools)

TRAINING_FILES = ("formal_training_boundary_v17.py", "formal_training_run_v17.py",
                  "formal_native_model_v2.py", "formal_native_model_v3.py", "formal_native_model_v4.py",
                  "formal_codec_train_v2.py", "formal_s6_train_v2.py", "formal_s6_train_v6.py",
                  "formal_s6_train_v8.py", "failure_kind_v1.py", "formal_s6_diag_record_v1.py",
                  "formal_prefix_artifacts_v3.py")
RECORDER_QUOTA_BYTES = 320 << 20  # DD5 D5 (DELEGATED_DECISIONS_V5.md:166), design V5 C7: 320 MiB peak quota
RECORDER_BLOCK = {"recorder_byte_cap": RECORDER_QUOTA_BYTES, "diag_every": 100, "anomaly_norm": 100.0,
                  "anomaly_gap": 10, "snapshot_every": 960}  # the 2026-11-08 amendment cadences, kept for step 2
if not (RECORDER_BLOCK["recorder_byte_cap"] == RECORDER_QUOTA_BYTES == 335544320 > 4096):
    raise BoundaryError("recorder quota constants differ from the registered 320 MiB")
STABILIZATION_RULES = {'initialization': 'captured original WayformerPL init_weights '
                   '(aris-handoff/audit/source-text/current-wayformer-wayformer.py lines 102-123, '
                   'SHA-256 e08487c16d5aa370b0bdf01b64c1a98f6bdfaa4b2d914d2f6128641bd75100f8) '
                   'applied to backbone, decoder and regressor; decoder query re-drawn N(0, 0.01); '
                   'the frozen codec is never re-initialized; the re-initialization uses its own '
                   'stream seeded by one draw of the paired seed, so backbone, decoder and query '
                   'are identical across heads',
 'nonfinite_step_handling': {'all_elements_finite_fp32_total_norm_finite': 'clip_grad_norm_(clip '
                                                                           'parameter set, 5.0, '
                                                                           'error_if_nonfinite=False)',
                             'all_elements_finite_fp32_total_norm_positive_infinite': 'per-tensor '
                                                                                      'and total '
                                                                                      'L2 norm in '
                                                                                      'FP64; '
                                                                                      'FAIL_STOP '
                                                                                      'if that '
                                                                                      'norm is '
                                                                                      'non-finite; '
                                                                                      'otherwise '
                                                                                      'scale each '
                                                                                      'gradient in '
                                                                                      'FP64 by '
                                                                                      'min(1, '
                                                                                      '5/(norm+1e-6)) '
                                                                                      'and store '
                                                                                      'it in FP32; '
                                                                                      'then '
                                                                                      'advance '
                                                                                      'optimizer '
                                                                                      'and '
                                                                                      'scheduler',
                             'clip_parameter_set': 'exactly the optimizer trainable parameters '
                                                   'holding a gradient; every frozen codec '
                                                   'gradient must be None',
                             'departure_from_original': 'original Lightning clipping zeroes the '
                                                        'gradients when the FP32 total norm '
                                                        'overflows; this rule keeps their '
                                                        'direction and rescales them to norm 5',
                             'nonfinite_gradient_element': 'FAIL_STOP_BEFORE_CLIP',
                             'nonfinite_loss': 'FAIL_STOP',
                             'rescaled_step_evidence': 'update, FP64 total norm, clip coefficient, '
                                                       'top 10 parameter FP64 L2 norms, final '
                                                       'count',
                             'rule_id': 'STABLE_FP64_TOTAL_NORM_FALLBACK_V1',
                             'scope': 'all S6 grid arms and future registered norm-5 training, '
                                      'including A4 raw and output_only',
                             'supersedes': 'LIGHTNING_TOTAL_NORM_OVERFLOW_V1 (only its zeroing '
                                           'branch changes)'},
 'updates_U': 'identical for all arms; H = 19,200 calibration updates with V0 every 960; '
              'candidates t_k = 960k for k in {4, 8, 12, 16, 20}; t_k qualifies only if both A4 '
              'calibration runs have a certified complete V0 prefix through t_k and each improves '
              'V0 ADE by less than 1% from update 0.75 t_k to t_k, i.e. (ADE(0.75 t_k) - ADE(t_k)) '
              '/ ADE(0.75 t_k) < 0.01; U is the smallest qualifying t_k within the stage-2 budget; '
              'no interpolation, extrapolation, or failure step as U; a negative improvement '
              'satisfies the rule but is disclosed and is not evidence of convergence; any later '
              'failure is disclosed; if no t_k qualifies, U is undetermined',
 'validation': 'V0 evaluation every U/20 updates; checkpoint with the lowest V0 record-weighted '
               'ADE (earliest on ties); after every scheduled evaluation the curve to date and '
               'that checkpoint are persisted atomically; a run that later fails keeps its last '
               'committed prefix as CALIBRATION_PREFIX_ONLY, which is never promoted to a training '
               'product and never enters formal learning-rate selection or B scoring; every failed '
               'trial still counts against the budget'}
S6_ITEMS = ("codec_training_and_selection_provenance", "normalization_provenance",
            "codec_ids_and_replication_design", "seed_list", "search_grid_each_head_and_equal_budget",
            "training_updates_optimizer_scheduler_precision", "effective_agent_budget_and_masks",
            "smoothl1_beta_and_reduction", "joint_lambda_and_use_z_norm_grid",
            "formal_compute_job_time_storage_retry_limits")


def check_budget(deadline, expires_at):
    require(time.monotonic() < deadline, "training time budget exceeded")
    require(datetime.now(timezone.utc) < datetime.fromisoformat(expires_at), "training authorization expired")


def check_recorder_block(request):
    """Finding 4 choke point (pure, no I/O). An S6 request must carry exactly RECORDER_BLOCK (DD5 D5: step-2 runs
    keep the recorder on; 320 MiB peak quota) and no diagnostic markers; a non-S6 request carries no recorder.
    Returns a copy of the block, or None for a non-S6 request."""
    require(isinstance(request, dict), "training request is not an object")
    spec = request.get("training")
    require(isinstance(spec, dict), "training block is not an object")
    if spec.get("kind") != "s6":
        require("recorder" not in request, "only an S6 request carries a recorder block")
        return None
    block = request.get("recorder")
    require(isinstance(block, dict) and set(block) == set(RECORDER_BLOCK)
            and all(type(block[key]) is type(value) and block[key] == value for key, value in RECORDER_BLOCK.items()),
            "the S6 recorder block must equal the registered block (DD5 D5: 320 MiB peak quota, fixed cadences)")
    require("diagnostic" not in request and "diagnostic_observation" not in request
            and "diagnostic_variant" not in spec and "diagnostic_observation" not in spec,
            "a step-2 S6 request carries no diagnostic variant or observation")
    return dict(block)


def read_training_controls(entries, extra_entries):
    data, hashes = load_controls(entries)
    require(set(extra_entries) == {"preregistration", "old_assets"}, "two explicit training control files required")
    for name, entry in extra_entries.items():
        data[name] = read_verified(*entry)
        hashes[name] = digest(data[name])
    return data, hashes


def common_gate(data, hashes, output, authorization_key):
    require(authorization_key in {"formal_training", "calibration_pilot"}, "no engineering training mode")
    roles = validate_frozen_roles(data, hashes)
    require(all(digest(data[key]) == hashes[key] for key in ("request", "preregistration", "old_assets")),
            "training controls changed")
    request, policy, prereg = (json.loads(data[key]) for key in ("request", "policy", "preregistration"))
    require(canonical(request) == data["request"], "the training request is not canonical bytes")
    auth = policy.get(authorization_key, {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == hashes["request"],
            "exact training operation is not approved")
    require(auth.get("control_sha256") == {key: hashes[key] for key in ("freeze", "parents", "contract")},
            "training role/contract binding differs")
    require(auth.get("preregistration_sha256") == hashes["preregistration"]
            and auth.get("old_assets_sha256") == hashes["old_assets"], "training extra controls not approved")
    require(request.get("contract_id") == prereg.get("contract_id") == CONTRACT
            and request.get("allocation_id") == "run03", "training contract/allocation differs")
    require(isinstance(request.get("attempt_id"), str) and request["attempt_id"].strip(),
            "explicit production attempt ID required")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "training approval expired")
    require(auth.get("roles") == ["D0", "V0"], "training approves only D0/V0")
    validate_tools(request, auth)  # Reuse R03 exact reviewed-tool gate.
    codes = request.get("training_code_sha256", {})
    require(set(codes) == set(TRAINING_FILES) and codes == auth.get("training_tool_sha256"),
            "reviewed training-code authorization missing")
    for name, expected in codes.items():
        read_verified(Path(__file__).resolve().parent / name, expected)
    require(set(request.get("data_artifacts", {})) == {"D0", "V0"}, "only two training/selection roles allowed")
    for role, parts in request["data_artifacts"].items():
        require(set(parts) == {"inputs", "targets"}, "separate input and target artifacts required")
        for part in parts.values():
            parents = part.get("parent_logs", [])
            require(parents and len(parents) == len(set(parents))
                    and all(roles.get(parent) == role for parent in parents), "training parent role differs")
    output = Path(output)
    require(output.is_absolute() and str(output) == request.get("output_dir"), "unapproved training output path")
    require(not output.exists(), "training output already exists")
    limits = request.get("limits", {})
    require(limits == auth.get("limits") and type(limits.get("seconds")) in {int, float}
            and math.isfinite(limits["seconds"]) and limits["seconds"] > 0
            and type(limits.get("output_bytes")) is int and limits["output_bytes"] > 0,
            "finite explicit task time/storage limits required")
    spec = request.get("training", {})
    require(spec.get("kind") in {"codec-1", "s6"} and spec.get("resume") is False,
            "only new codec-1/S6 jobs; no silent resume")
    require(spec.get("device") in {"cpu", "cuda:0"} and spec.get("device") == auth.get("device"),
            "device not explicitly approved")
    if spec["device"] == "cuda:0":
        require(auth.get("gpu_startup_queries_and_run_authorized") is True,
                "GPU status queries and job require separate explicit approval")
        require(set(limits) == {"seconds", "output_bytes", "gpu_memory_cap_mib"}
                and type(limits["gpu_memory_cap_mib"]) is int
                and 256 <= limits["gpu_memory_cap_mib"] <= 32768
                and type(auth["limits"]["gpu_memory_cap_mib"]) is int,
                "shared GPU task needs an exact authorized integer cap")
    else:
        require("gpu_memory_cap_mib" not in limits, "CPU task cannot have a GPU cap")
    require(type(spec.get("shared_resource_timing")) is bool, "shared resource timing flag required")
    recorder = check_recorder_block(request)  # finding 4: before any route reads arrays or touches the GPU
    sources = request.get("model_sources", {})
    require(set(sources) == {"utils", "fourier", "state", "codec"}, "four explicit captured model sources required")
    for source in sources.values():
        require(Path(source["path"]).is_absolute(), "model source path must be absolute")
    old = json.loads(data["old_assets"])
    deny = {row["sha256"] for row in old.get("assets", [])}
    require(deny and all(len(value) == 64 for value in deny), "old asset denylist is empty or malformed")
    return {"data": data, "hashes": hashes, "request": request, "auth": auth, "prereg": prereg,
            "output": str(output), "authorization_key": authorization_key, "old_sha256": sorted(deny),
            "recorder": recorder}


def require_stabilization_rules(prereg):
    train = prereg["unresolved"]["training_updates_optimizer_scheduler_precision"]["decision"]
    require(all(train.get(key) == value for key, value in STABILIZATION_RULES.items()),
            "exact stabilization amendment is not registered")


def registered_constants(prereg):
    core, items = prereg["locked_core"], prereg["unresolved"]
    require(core["horizon_steps"] == 30 and core["horizon_seconds"] == 3
            and core["output_xy"] == 2 and core["latent_dim"] == 8, "model dimensions differ from registration")
    decision = items["effective_agent_budget_and_masks"]["decision"]
    require(decision["NUM_AGENTS"] == "19 plus ego" and decision["LANE_NUM"] == 60
            and decision["ROUTE_LANES_NUM"] == 10 and decision["CROSSWALKS_NUM"] == 5,
            "registered effective input budgets differ")
    require(items["seed_list"]["decision"]["seeds"] == [1001, 1002, 1003], "seed registration differs")
    require(items["smoothl1_beta_and_reduction"]["decision"]["beta_m"] == 1.0
            and items["smoothl1_beta_and_reduction"]["decision"]["reduction"] == "mean",
            "SmoothL1 registration differs")
    require(items["joint_lambda_and_use_z_norm_grid"]["decision"]["lambda_traj"] == 2.0
            and items["joint_lambda_and_use_z_norm_grid"]["decision"]["use_z_norm"] == [False],
            "joint loss/z normalization registration differs")
    train = items["training_updates_optimizer_scheduler_precision"]["decision"]
    require(train["optimizer"] == "AdamW weight_decay 1e-4 eps 1e-4"
            and train["scheduler"] == "OneCycleLR with max_lr equal to the grid learning rate"
            and train["gradient_clip"] == 5.0 and train["precision"] == "fp32"
            and train["batch_size"] == 32, "S6 optimizer/scheduler/precision registration differs")
    require_stabilization_rules(prereg)
    codec = items["codec_training_and_selection_provenance"]["decision"]
    require(codec["seeds"]["codec-1"] == 1
            and codec["optimizer"] == "Adam lr 1e-3, batch 128, at most 400 epochs"
            and codec["loss"] == "10 x reconstruction MSE + 3 x anchor MSE (mu[:2] to physical features) + 0.2 x Jacobian regularizer + 0.01 x KL",
            "codec optimizer/loss/seed registration differs")


def formal_gate(data, hashes, output):
    """Closed in v17: formal training opens with boundary v18, after the step-2 preregistration write (design C1,
    renumbered by ENGINEERING_DECISIONS_V1 decision 1)."""
    raise BoundaryError("formal training is closed in boundary v17; boundary v18 opens it after the step-2 "
                        "preregistration write (FORMAL_GRID_CHAIN_DESIGN_V5 C1; decision 1 renumbering)")


def load_codec_checkpoint(scope, model, entry):
    """Reject by expected and actual content SHA before deserialization, same bytes."""
    require(entry["sha256"] not in scope["old_sha256"], "historical asset SHA is forbidden")
    require(Path(entry["completion_path"]).name == "completion.json", "pending completion file cannot be consumed")
    completion = json.loads(read_verified(entry["completion_path"], entry["completion_sha256"]))
    require(completion.get("schema") == "skillformer_training_completion_v3"
            and completion.get("status") == "ACCEPTED_BY_PARENT_SUPERVISOR"
            and completion.get("parent_supervision") == "SUCCESS"
            and completion.get("child_exit_code") == 0, "producer was not accepted by its parent supervisor")
    require(completion.get("attempt_id") == entry["producer_attempt_id"]
            and completion.get("request_sha256") == entry["producer_request_sha256"]
            and completion.get("checkpoint_sha256") == entry["sha256"]
            and completion.get("provenance_sha256") == entry["provenance_sha256"],
            "completion attempt/request/artifact binding differs")
    provenance = json.loads(read_verified(entry["provenance_path"], entry["provenance_sha256"]))
    request = scope["request"]
    expected_data = {role: {kind: item["sha256"] for kind, item in parts.items()}
                     for role, parts in request["data_artifacts"].items()}
    require(provenance.get("schema") == "skillformer_training_provenance_v3"
            and provenance.get("status") == "PENDING_PARENT_ACCEPTANCE"
            and provenance.get("contract_id") == completion.get("contract_id") == CONTRACT
            and provenance.get("attempt_id") == completion.get("attempt_id")
            and provenance.get("request_sha256") == completion.get("request_sha256")
            and provenance.get("freeze_sha256") == completion.get("freeze_sha256")
            and provenance.get("freeze_sha256") == scope["hashes"]["freeze"]
            and provenance.get("checkpoint_sha256") == entry["sha256"]
            and provenance.get("data_sha256") == expected_data, "new codec provenance binding differs")
    result = provenance.get("result", {})
    require(result.get("codec_id") == "codec-1" and result.get("seed") == 1
            and result.get("training_role") == "D0" and result.get("selection_role") == "V0"
            and result.get("normalization_role") == "D0", "codec has wrong training/selection/statistics roles")
    blob = read_verified(entry["path"], entry["sha256"])
    require(digest(blob) not in scope["old_sha256"], "historical content is forbidden")
    import io
    import torch
    state = torch.load(io.BytesIO(blob), map_location="cpu", weights_only=True)
    model.load_state_dict(state, strict=True)
    model.eval()
    for parameter in model.parameters():
        parameter.requires_grad_(False)
    return model
