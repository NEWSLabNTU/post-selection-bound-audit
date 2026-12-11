"""CPU-only checks using the server's conda interpreter and synthetic arrays."""
import copy
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
DETACHED = HERE.parent / "POST_20261106_DETACHED_LAUNCH_V1"
DIAG = HERE.parent / "POST_20261106_RAW_DIVERGENCE_V1"
SHARED = HERE.parent / "POST_20261106_SHARED_GPU_V1"
TOOLS = HERE.parents[3] / "tools"
sys.path[:0] = list(map(str, (HERE, TOOLS, DIAG, SHARED, DETACHED)))

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
import formal_s6_replay_diag_v2 as replay
import formal_s6_train_v3 as original
from raw_replay_observation_v1 import mask_handles, attention_weights, install
from raw_replay_precision_v1 import relative, paired, health
import formal_data_replay_load_v1 as loader
from formal_data_boundary_v3 import canonical, digest
from formal_data_store_v5 import pack_inputs as store_inputs, pack_targets, write_group
from formal_native_model_v2 import SceneModel, native_types, pack_inputs
from raw_replay_scope_v2 import CAP, FILES, SEEDS, parse_reference


class Tiny(nn.Module):
    def __init__(self, *_args):
        super().__init__()
        self.norm = nn.LayerNorm(4)
        self.drop = nn.Dropout(0.1)
        self.regressor = nn.Linear(4, 60)

    def loss(self, x, target):
        prediction = self.regressor(self.drop(self.norm(x))).reshape_as(target)
        return F.smooth_l1_loss(prediction, target)


def equality(root):
    device = torch.device("cpu")
    rows = torch.arange(128, dtype=torch.float32).reshape(32, 4) / 41
    targets = torch.ones(32, 30, 2) * 4
    spec = dict(seed=1001, q="full", head="raw_waypoint", learning_rate=3e-4, updates=20,
                shared_resource_timing=True)
    models = []

    def create(*args):
        model = Tiny()
        models.append(model)
        return model

    def fixed_batches(*_):
        while True:
            yield list(range(32))

    with patch.multiple(original, SceneModel=create, pack_inputs=lambda rows, _: torch.stack(rows),
                        batches=fixed_batches,
                        measure_flops=lambda *_: {"fixed_batch_forward_backward_flops": 1},
                        evaluate=lambda *_: 1.0):
        _, history = original.train_s6(None, None, list(rows), targets, list(rows), targets,
                                       spec, None, device, lambda: None, progress_dir=root / "original")
    saved = torch.load(root / "original/last_validation_state.pt", weights_only=True)
    for observe in (False, True):
        original.paired_seed(1001, device)
        model = Tiny()
        optimizer = replay.make_optimizer(model, 3e-4)
        scheduler = replay.schedule(optimizer, 3e-4, 20)
        for row in history["losses"]:
            optimizer.zero_grad(set_to_none=True)
            got, finite = replay.step(model, rows, targets, list(map(str, range(32))), lambda: None, observe=observe)
            assert finite and got["loss"].hex() == row["loss"].hex()
            assert optimizer.param_groups[0]["lr"].hex() == row["learning_rate_used"].hex()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=False)
            optimizer.step()
            scheduler.step()
        assert all(torch.equal(value, saved["model"][name]) for name, value in model.state_dict().items())
        assert optimizer.state_dict()["param_groups"] == saved["optimizer"]["param_groups"]
        for param, state in optimizer.state_dict()["state"].items():
            assert all(torch.equal(value, saved["optimizer"]["state"][param][key]) for key, value in state.items())
    # Per-sample gradients are taken from one stochastic graph without changing its dropout masks.
    model = Tiny()
    parameters = list(model.parameters())
    prediction = model.regressor(model.drop(model.norm(rows))).reshape_as(targets)
    batch = torch.autograd.grad(F.smooth_l1_loss(prediction, targets), parameters, retain_graph=True)
    by_sample = list(replay.sample_gradients(prediction, targets, parameters, lambda: None))
    diff = max((torch.stack(samples).mean(0) - expected).abs().max().item()
               for samples, expected in zip(zip(*by_sample), batch))
    assert diff <= 1e-5
    # Trigger the full sample observer through its real norm threshold.
    extreme = Tiny()
    extreme.norm.weight.data.mul_(10000)
    plain, observed = copy.deepcopy(extreme), copy.deepcopy(extreme)
    original.paired_seed(1001, device)
    a, _ = replay.step(plain, rows, targets, list(map(str, range(32))), lambda: None, observe=False)
    original.paired_seed(1001, device)
    b, _ = replay.step(observed, rows, targets, list(map(str, range(32))), lambda: None)
    assert a["loss"].hex() == b["loss"].hex() and float(b["gradient_norm_before_clip"]) > 100
    assert len(b["sample_norms"]) == 32
    assert all(torch.equal(p.grad, q.grad) for p, q in zip(plain.parameters(), observed.parameters()))
    return diff


def native_precision():
    upload = json.loads((HERE / "DRAFTS_V2/REPLAY_BUNDLE_UPLOAD_DRAFT_V2.json").read_bytes())
    files = upload["payload"]["files"]
    request = json.loads((HERE / "DRAFTS_V2/TRAINING_REQUEST_DRAFT_V2.json").read_bytes())
    pins = {}
    for key, item in request["model_sources"].items():
        pin = files[item["path"].rsplit("/", 1)[-1]]
        path = Path(pin["path"].replace("\\", "/").replace("D:/", "/mnt/d/", 1))
        pins[key] = dict(pin, path=str(path))
    ns, config = native_types(pins, codec_only=False)
    torch.manual_seed(1001)
    model = SceneModel(ns, config, "full", "raw_waypoint", None).eval()
    state = copy.deepcopy(model.state_dict())
    rng = np.random.default_rng(1001)
    row = {"agents": rng.normal(size=(1, 20, 9)).astype(np.float32),
           "matrix": rng.normal(size=(1, 20, 32)).astype(np.float32),
           "agent_valid_mask": np.ones((1, 20), dtype=np.bool_),
           "map_valid_mask": np.ones((1, 20), dtype=np.bool_)}
    packed = pack_inputs([row], torch.device("cpu"))
    truth = torch.zeros(1, 30, 2)
    def factory(dtype):
        duplicate = SceneModel(ns, config, "full", "raw_waypoint", None).to(dtype=dtype)
        duplicate.load_state_dict(state)
        return duplicate
    full = {"agents": rng.normal(size=(20, 20, 9)).astype(np.float32),
            "matrix": rng.normal(size=(60, 20, 32)).astype(np.float32),
            "agent_valid_mask": np.ones((20, 20), dtype=np.bool_),
            "map_valid_mask": np.ones((60, 20), dtype=np.bool_)}
    full = pack_inputs([full], torch.device("cpu"))
    errors = {}
    for name, example in (("padded", packed), ("full", full)):
        result = paired(model, example, truth, replay.step, lambda: None, torch.device("cpu"))
        errors[name] = {key: relative(result["fp32"][key], result["fp64"][key])
                        for key in ("loss", "gradient_norm_before_clip")}
        assert max(errors[name].values()) <= 1e-5, errors
    plain, hooked = factory(torch.float32).train(), factory(torch.float32).train()
    optimizer_a, optimizer_b = (replay.make_optimizer(m, 3e-4) for m in (plain, hooked))
    torch.manual_seed(1001)
    base, _ = replay.step(plain, packed, truth, [], lambda: None, observe=False)
    rng_after = torch.get_rng_state().clone()
    handles = mask_handles(hooked)
    try:
        torch.manual_seed(1001)
        observed, _ = replay.step(hooked, packed, truth, [], lambda: None, samples=False)
    finally:
        for handle in handles:
            handle.remove()
    assert all(base[key].hex() == observed[key].hex() for key in ("loss", "gradient_norm_before_clip"))
    assert torch.equal(torch.get_rng_state(), rng_after)
    assert all(torch.equal(a.grad, b.grad) for a, b in zip(plain.parameters(), hooked.parameters())
               if a.grad is not None)
    for opt in (optimizer_a, optimizer_b):
        opt.step()
    assert all(torch.equal(a, b) for a, b in zip(plain.parameters(), hooked.parameters()))
    actual = observed["attention"]
    expected = {name for name, module in hooked.named_modules() if isinstance(module, nn.MultiheadAttention)}
    assert set(actual) == expected and len(actual) >= 10 and all(
        value["logit_abs_max"] is not None and value["softmax_entropy_min"] is not None
        for value in actual.values())
    assert any("tfm_layer.self_attn" in name for name in actual)
    assert any("roadgraph" in name for name in actual)
    assert any("decoder" in name and "multihead_attn" in name for name in actual)
    assert any("decoder" in name and "self_attn" in name for name in actual)
    certified = health(factory, packed, truth, replay.step, lambda: None, torch.device("cpu"))
    assert certified["status"] == "VALID", certified
    return {"relative_errors": errors, "fp32_masks_and_observers_bitwise": True,
            "observed_attention_modules": sorted(actual), "healthy_path": certified}


def mha_attention():
    torch.manual_seed(0)
    model = nn.MultiheadAttention(256, 2, dropout=0.1, batch_first=True).eval()
    x = torch.randn(81, 20, 256)
    double = copy.deepcopy(model).double()
    fp32 = copy.deepcopy(model)
    errors = {}
    for label, mask in (("zero", torch.zeros(162, 20, 20)), ("pad", torch.zeros(162, 20, 20))):
        if label == "pad":
            mask[:, :, 15:] = -1e5
        broken = double(x.double(), x.double(), x.double(), attn_mask=mask, need_weights=False)[0]
        corrected = double(x.double(), x.double(), x.double(), attn_mask=mask.double(), need_weights=False)[0]
        assert float((broken - corrected).norm() / corrected.norm()) > 0.01
        values = []
        for m, inp in ((fp32, x), (double, x.double())):
            m.zero_grad(set_to_none=True)
            handles = mask_handles(m)
            try:
                output = m(inp, inp, inp, attn_mask=mask, need_weights=False)[0]
                loss = F.smooth_l1_loss(output, torch.ones_like(output))
                loss.backward()
                values.append((float(loss.detach()), float(torch.nn.utils.get_total_norm([p.grad for p in m.parameters()]))))
            finally:
                for handle in handles:
                    handle.remove()
        errors[label] = [relative(a, b) for a, b in zip(*values)]
        assert max(errors[label]) <= 1e-5, errors
    probability_errors = {}
    for name, batched in (("encoder", True), ("roadgraph", False), ("decoder_cross", True)):
        layer = nn.MultiheadAttention(16, 2, dropout=0.2, batch_first=batched).eval()
        batch, length, source = 3, 5, 7 if name == "decoder_cross" else 5
        q, k = torch.randn(batch, length, 16), torch.randn(batch, source, 16)
        if not batched:
            q, k = q.transpose(0, 1), k.transpose(0, 1)
        if name == "encoder":
            additive = torch.zeros(batch * 2, length, source)
            additive[:, :, -1] = -1e5
            kwargs = {"attn_mask": additive}
        else:
            padding = torch.zeros(batch, source, dtype=torch.bool)
            padding[1:, -1] = True
            kwargs = {"key_padding_mask": padding}
        _, expected = layer(q, k, k, need_weights=True, **kwargs)
        with torch.no_grad():
            logits, weights, blocked = attention_weights(layer, (q, k, k), kwargs)
        delta = float((weights.mean(1) - expected).abs().max())
        assert delta <= 1e-6 and blocked.any() and torch.all(weights[blocked] == 0), (name, delta)
        assert torch.isfinite(logits[~blocked]).all()
        probability_errors[name] = delta
    # The explicit nested check is a hard refusal even before projection.
    nested = torch.nested.nested_tensor([torch.zeros(2, 16), torch.zeros(3, 16)])
    try:
        attention_weights(layer, (nested, nested, nested), {})
    except AssertionError as exc:
        assert "nested" in str(exc)
    else:
        raise AssertionError("nested tensor was observed")
    return {"loss_and_gradient_relative_error": errors, "attention_softmax_max_abs_error": probability_errors}


def preflight(root):
    def local(path):
        return Path(path.replace("\\", "/").replace("D:/", "/mnt/d/", 1))

    def rebase(item):
        return dict(item, path=str(local(item["path"])))

    def pin(path):
        return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}

    def save(name, value):
        path = root / name
        path.write_bytes(replay.json_bytes(value))
        return pin(path)

    source = json.loads((HERE / "DRAFTS_V2/REPLAY_LAUNCH_DRAFT_V2.json").read_bytes())["payload"]
    files = source["bundle"]["files"]
    req, spec, proj = [json.loads(local(source["files"][name]["path"]).read_bytes())
                       for name in ("training_request.json", "task_spec.json", "task_policy.json")]
    root.mkdir()
    modules = root / "bundle"
    modules.mkdir()
    for name in spec["module_sha256"]:
        shutil.copyfile(local(files[name]["path"]), modules / name)
    for key in ("contract", "parents", "freeze", "preregistration", "old_assets"):
        name = spec["controls"][key]["path"].rsplit("/", 1)[-1]
        spec["controls"][key] = rebase(files[name])
    output = str(root / "replay")
    spec.update(status="READY_FOR_SEPARATE_USER_APPROVAL", per_task_user_execution_authorized=True,
                module_root=str(modules), output_dir=output, plan=rebase(files["phase_plan.json"]))
    req["output_dir"] = output
    for item in req["model_sources"].values():
        item["path"] = str(modules / item["path"].rsplit("/", 1)[-1])
    for key in ("batches", "reference"):
        item = req["diag_replay"][key]
        item["path"] = str(modules / item["path"].rsplit("/", 1)[-1])
    snap = req["diag_replay"]["snapshot"]
    snap["sha256"] = hashlib.sha256(b"SYNTHETIC SNAPSHOT").hexdigest()
    req["diag_replay"]["snapshot_upload"] = {"entry": "a4_raw_replay_bundle_20261107_v2",
        "plan_sha256": "1" * 64, "receipt_sha256": "2" * 64,
        "evidence": {**snap, "size_bytes": 18, "mtime_ns": 1}}
    codec_entry = source["codec_task"]["entry"]
    shared = HERE.parent / "POST_20261106_SHARED_GPU_V1"
    stored = shared / "A4_ACTIONS" / codec_entry / "ATTEMPT1/RETURNED"
    policy = json.loads((TOOLS.parent / "config/execution_policy.json").read_bytes())
    producer = json.loads(local(policy[codec_entry]["plan"]["path"]).read_bytes())["payload"]
    spec["predecessor"] = {"codec_plan": rebase(producer["bundle"]["files"]["phase_plan.json"]),
                           "codec_producer_request": rebase(producer["files"]["training_request.json"]),
                           "codec_completion": pin(stored / "completion.json")}
    req["codec"].update(completion_path=str(stored / "completion.json"),
                        provenance_path=str(stored / "provenance.json"))
    spec["controls"]["request"] = save("request.json", req)
    proj["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                    expires_at=(datetime.now(timezone.utc) + timedelta(hours=3)).isoformat(),
                                    request_sha256=spec["controls"]["request"]["sha256"])
    spec["controls"]["policy"] = save("policy_projection.json", proj)
    bound = save("spec.json", spec)
    cmd = [sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v9.py"), "raw",
           "--spec", bound["path"], "--spec-sha256", bound["sha256"], "--preflight-only"]
    result = subprocess.run(cmd, capture_output=True, timeout=45)
    assert result.returncode == 0, result.stderr.decode()
    evidence = json.loads(result.stdout)
    assert evidence == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": "raw",
                        "arrays_read": False, "gpu_used": False} and not Path(output).exists()
    return evidence


def subset_loader(root):
    root.mkdir()
    for kind in ("inputs", "targets", "exclusions"):
        (root / kind).mkdir()
    inputs, targets = {"parents": []}, {"parents": []}
    all_ids = []
    chosen = None
    for parent, anchors in (("selected", (8000000, 14000000)), ("unselected", (16000000,))):
        rows, truth = [], []
        for anchor in anchors:
            record = digest(canonical({"parent_log": parent, "anchor_timestamp_us": anchor}))
            history = [anchor + i * 100000 for i in range(-20, 0)]
            future = [anchor + i * 100000 for i in range(1, 31)]
            rows.append({"record_id": record, "anchor_timestamp_us": anchor, "anchor_pose_timestamp_us": anchor,
                         "history_lidar_timestamps_us": history, "history_pose_timestamps_us": history,
                         "ego_global_pose": np.zeros(3), "agents": np.zeros((1, 20, 9), np.float32),
                         "matrix": np.zeros((1, 20, 32), np.float32),
                         "agent_valid_mask": np.ones((1, 20), bool), "map_valid_mask": np.ones((1, 20), bool)})
            truth.append({"record_id": record, "xy": np.full((30, 2), anchor / 1e6, np.float32),
                          "lidar_timestamps_us": future, "pose_timestamps_us": future})
        all_ids.extend(row["record_id"] for row in rows)
        if parent == "selected":
            chosen = rows[-1]["record_id"]
        rows.sort(key=lambda row: row["record_id"])
        for kind, arrays, manifest in (("inputs", store_inputs(rows), inputs),
                                        ("targets", pack_targets(truth), targets)):
            directory = f"{kind}/{parent}"
            files = write_group(root / directory, arrays, kind)
            item = {"directory": directory, "parent_log": parent, "records": len(rows), "files": files}
            if kind == "inputs":
                exclusion = f"exclusions/{parent}.json"
                (root / exclusion).write_bytes(b"{}\n")
                item["exclusions"] = {"path": exclusion, "sha256": digest(b"{}\n")}
            manifest["parents"].append(item)
    # If a nonselected parent's feature or target group is opened, the test fails.
    (root / "inputs/unselected/agents.npy").unlink()
    (root / "targets/unselected/xy.npy").unlink()

    def manifest(_data, _hashes, *, role, authorization_key, kind):
        assert role == "D0" and authorization_key == "calibration_pilot"
        return root, {"inputs": inputs, "targets": targets}[kind]

    batch = [{"d0_indices": [sorted(all_ids).index(chosen)], "record_ids": [chosen]}]
    scope = {"data": {}, "hashes": {}, "authorization_key": "calibration_pilot"}
    with patch.multiple(loader, authenticated_manifest=manifest, D0_RECORDS=3):
        selected = loader.load_replay(scope, batch, lambda: None)
        assert list(selected) == [chosen] and np.all(selected[chosen][1] == 14)
        with (root / "targets/selected/xy.npy").open("ab") as stream:
            stream.write(b"tampered")
        try:
            loader.load_replay(scope, batch, lambda: None)
        except ValueError as exc:
            assert "array SHA differs" in str(exc), exc
        else:
            raise AssertionError("selected target SHA mismatch was accepted")
    return {"selected": 1, "untouched_nonselected_feature_and_target": True, "tampered_selected_target_refused": True}


def finish_empty_steps(root):
    from a4_detached_supervisor_v5 import finish_stage
    root.mkdir()
    (root / "gpu_checks").mkdir()
    (root / "replay").mkdir()
    (root / "stderr.bin").write_bytes(b"")
    timestamp = datetime.now(timezone.utc).isoformat()
    hashes = {}
    for phase in ("startup", "post_load"):
        raw = canonical({"schema": "skillformer_gpu_capacity_observation_v1", "phase": phase,
                         "checked_at_utc": timestamp, "gpu_count": 1, "memory_total_mib": 32768,
                         "memory_used_mib": 0, "free_mib": 32768, "utilization_gpu_pct": 0,
                         "compute_process_count": 0, "cap_mib": 7168, "required_free_mib": 9216,
                         "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": []})
        (root / "gpu_checks" / (phase + ".json")).write_bytes(raw)
        hashes[phase] = digest(raw)
    files = {"replay/diag.json": canonical({"truncation": "time_budget"}), "replay/steps.jsonl": b""}
    for name, raw in files.items():
        (root / name).write_bytes(raw)
    (root / "stdout.bin").write_bytes(canonical({"status": "REPLAY_COMPLETE", "gpu_checks_sha256": hashes,
                                                "replay_sha256": {name: digest(raw) for name, raw in files.items()}}))
    launch = {"gpu_memory_cap_mib": 7168, "limits": {"output_bytes": CAP}}
    result = {"child_exit": 0, "child_started_at": timestamp, "child_finished_at": timestamp}
    assert finish_stage(root, launch, result) == "COMPLETE"
    assert result["status"] == "REPLAY_COMPLETE" and not result["artifacts"]
    return True


def modes(root):
    reference = parse_reference((DETACHED /
        "A4_ACTIONS/a4_raw_diag_readback_20261107_v1/ATTEMPT1/RETURNED/progress/progress.jsonl").read_bytes())
    rates = replay.schedule_rates(3e-4)
    errors = {step: abs(rates[step - 1] - row["learning_rate"]) for step, row in reference.items()}
    assert max(errors.values()) < 1e-12
    model = Tiny()
    optimizer = replay.make_optimizer(model, 3e-4)
    schedule = replay.schedule(optimizer, 3e-4)
    for _ in range(14400):
        optimizer.step()
        schedule.step()
    snapshot = {"step": 14400, "model": model.state_dict(), "optimizer": optimizer.state_dict()}
    rows = torch.arange(128, dtype=torch.float32).reshape(32, 4) / 41
    targets = torch.ones(32, 30, 2)
    items = [{"step": index, "record_ids": list(map(str, range(32)))} for index in range(14401, 14677)]
    pack = lambda _, dtype: (rows.to(dtype), targets.to(dtype))
    replay.run(lambda dtype: Tiny().to(dtype=dtype), pack, snapshot, items, reference,
               root / "all", torch.device("cpu"), 3e-4, time.monotonic() + 120)
    diag = json.loads((root / "all/diag.json").read_bytes())
    steps = [json.loads(line) for line in (root / "all/steps.jsonl").read_bytes().splitlines()]
    assert diag["reproduction"] == "NOT_REPRODUCED" and not diag["retry"] and diag["truncation"] is None
    assert all(diag["modes"][key]["status"] == "COMPLETE" for key in "ab")
    assert diag["modes"]["c"] == {"status": "VALID", "steps": []}, diag["precision_health"]
    assert [row["mode"] for row in steps] == ["a"] * 276 + ["b"] * 276 + ["d"] * 828
    assert set(diag["modes"]["d"]) == set(map(str, SEEDS))
    assert set(steps[-1]) == {"mode", "seed", "step", "loss", "gradient_norm_before_clip"}
    assert replay.compare_reproduction(reference, reference)[0] == "REPRODUCED"
    assert replay.compare_reproduction({14500: reference[14500]}, reference)[0] == "INCOMPLETE"
    assert replay.compare_reproduction({14500: reference[14500],
        14600: dict(reference[14600], loss=10000)}, reference)[0] == "PARTIAL"
    assert all(row["a_loss_absolute_difference"] == 0 for row in steps if row["mode"] == "d" and row["seed"] == 1001)
    replay.run(lambda dtype: Tiny().to(dtype=dtype), pack, snapshot, items, reference,
               root / "time", torch.device("cpu"), 3e-4, time.monotonic())
    limited = json.loads((root / "time/diag.json").read_bytes())
    assert limited["truncation"]["reason"] == "time_budget" and limited["reproduction"] == "INCOMPLETE"
    assert limited["incomplete"] == {"reason": "truncated", "step": 14401}
    cap = FILES["replay/diag.json"] + 100
    sink = replay.Evidence(root / "small", cap)
    try:
        sink.append({"oversize": "x" * 1000})
    except replay.Truncated as exc:
        assert str(exc) == "output_budget"
    else:
        raise AssertionError("missing output cap")
    sink.stream.close()
    sink.finish({"truncation": "output_budget"})
    assert sum(item.stat().st_size for item in (root / "all").iterdir()) <= CAP
    return errors, len(steps)


def precision_spikes(root):
    class LargeGradient(torch.autograd.Function):
        @staticmethod
        def forward(ctx, loss):
            return loss.clone()

        @staticmethod
        def backward(ctx, upstream):
            return upstream * 1e25

    class Spiky(Tiny):
        def loss(self, x, target):
            loss = super().loss(x, target) * 10000
            return LargeGradient.apply(loss) if x[0, 0] == 14410 else loss

    reference = parse_reference((DETACHED /
        "A4_ACTIONS/a4_raw_diag_readback_20261107_v1/ATTEMPT1/RETURNED/progress/progress.jsonl").read_bytes())
    initial = Spiky()
    optimizer = replay.make_optimizer(initial, 3e-4)
    schedule = replay.schedule(optimizer, 3e-4)
    for _ in range(14400):
        optimizer.step()
        schedule.step()
    snapshot = {"step": 14400, "model": copy.deepcopy(initial.state_dict()), "optimizer": optimizer.state_dict()}
    rows = torch.arange(128, dtype=torch.float32).reshape(32, 4) / 41
    targets = torch.ones(32, 30, 2) * 4
    batches = [{"step": step, "record_ids": list(map(str, range(32)))} for step in range(14401, 14412)]

    def pack(item, dtype):
        inputs = rows.to(dtype=dtype, copy=True)
        # Only the last step is tagged. Its other tokens retain their original scale.
        if item["step"] == 14410:
            inputs[0, 0] = 14410
        return inputs, targets.to(dtype)

    def trial(name, enabled, invalid=False):
        models, opts, inspected, pre_step = [], [], [], {}

        def factory(dtype):
            model = Spiky().to(dtype=dtype)
            models.append(model)
            return model

        def restore(*args):
            output = original_restore(*args)
            opts.append(output[0])
            return output

        def capture_step(model, *args, **kwargs):
            if models and model is models[0]:
                pre_step.update(copy.deepcopy(model.state_dict()))
            return original_step(model, *args, **kwargs)

        def observe_pair(model, packed, target, *args):
            assert model is models[0] and model.training and torch.is_grad_enabled()
            state = copy.deepcopy(model.state_dict())
            assert all(torch.equal(value, pre_step[key]) for key, value in state.items())
            rng = torch.get_rng_state().clone()
            if inspected:
                assert any(not torch.equal(value, snapshot["model"][key]) for key, value in state.items())
            value = paired(model, packed, target, *args)
            assert torch.equal(torch.get_rng_state(), rng)
            assert all(torch.equal(tensor, state[key]) for key, tensor in model.state_dict().items())
            inspected.append(value)
            return value

        original_restore = replay.restore
        original_step = replay.step
        health_check = (lambda *_: {"status": "PRECISION_PATH_INVALID", "relative_errors": {"native_loss": 1}})
        with patch.multiple(replay, restore=restore, paired=observe_pair, step=capture_step,
                            health=health_check if invalid else health):
            replay.run(factory, pack, snapshot, batches, reference, root / name,
                       torch.device("cpu"), 3e-4, time.monotonic() + 120, precision_enabled=enabled)
        diag = json.loads((root / name / "diag.json").read_bytes())
        records = [json.loads(line) for line in (root / name / "steps.jsonl").read_bytes().splitlines()]
        assert diag["first_nonfinite_step"] == 14410 and diag["reproduction"] == "INCOMPLETE"
        assert diag["divergence_timing"] == "DIVERGED_EARLIER"
        assert diag["incomplete"] == {"reason": "nonfinite", "step": 14410}
        return models[0].state_dict(), opts[0].state_dict(), diag, records, inspected

    before, before_opt, _, off, _ = trial("off", False)
    after, after_opt, diag, on, inspected = trial("on", True)
    assert all(torch.equal(tensor, before[key]) for key, tensor in after.items())
    assert before_opt["param_groups"] == after_opt["param_groups"]
    for i, state in after_opt["state"].items():
        assert all(torch.equal(value, before_opt["state"][i][key]) for key, value in state.items())
    assert [row["loss"] for row in on if row["mode"] == "a"] == [row["loss"] for row in off if row["mode"] == "a"]
    wanted = [*range(14401, 14408), 14410]
    assert diag["precision_steps"] == wanted and len(inspected) == 8
    paired_rows = [row for row in on if row["mode"] == "c"]
    assert all(row["weights"] == "CURRENT_BEFORE_OPTIMIZER" for row in paired_rows)
    assert [row["step"] for row in paired_rows if row["first_nonfinite"]] == [14410]
    final = paired_rows[-1]["same_current_weights_eval"]
    assert final["fp32"]["gradient_norm_before_clip"] == "inf"
    assert isinstance(final["fp64"]["gradient_norm_before_clip"], float)
    _, _, invalid, skipped, inspected = trial("invalid", True, True)
    assert invalid["modes"]["c"]["status"] == "PRECISION_PATH_INVALID" and not inspected
    assert all(row["comparison"] is None for row in skipped if row["mode"] == "c")
    return {"inline_steps": wanted, "first_nonfinite_included": True, "fp32_only_norm_overflow_tested": True,
            "before_optimizer_weights_verified": True, "same_a_loss_parameters_optimizer_bitwise": True,
            "rng_preserved_cpu": True, "invalid_path_no_precision_conclusion": True}


def upload_snapshot(root):
    import base64
    import gzip
    from types import SimpleNamespace
    import a4_action_remote_v7 as base
    import a4_replay_upload_remote_v1 as remote
    import raw_replay_scope_v2 as scope
    from a4_action_wire_v3 import timeouts

    root.mkdir()
    fixed = root / "last_validation_state.pt"
    snapshot = b"locally generated synthetic snapshot"
    fixed.write_bytes(snapshot)
    bundle = b"synthetic module bytes"
    payload = base64.b64encode(gzip.compress(canonical({"example.py": base64.b64encode(bundle).decode()}))).decode()
    limits = {"action_seconds": 120, "gate_overhead_seconds": 60, "return_bytes": 2 << 20, "output_bytes": None}
    cfg = {"entry": "a4_test_bundle", "action": "upload", "plan_sha256": "1" * 64,
           "remote_root": str(root / "a4_test_bundle"), "snapshot_source": str(fixed),
           "package_b64": payload, "files": {"example.py": digest(bundle)}, "limits": limits,
           "timeouts": timeouts(limits), "cutoff": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()}
    original_hash = remote.snapshot_evidence
    inspected = []

    def after_upload(path, deadline):
        assert (root / "a4_test_bundle/example.py").read_bytes() == bundle
        inspected.append(path)
        return original_hash(path, deadline)

    with patch.object(base, "WORK", str(root)), patch.object(scope, "SNAPSHOT", str(fixed)), \
            patch.multiple(remote, SNAPSHOT=str(fixed), snapshot_evidence=after_upload), \
            patch.dict(os.environ, {"SF_A4_MONOTONIC_ORIGIN": str(time.monotonic())}):
        output = io.BytesIO()
        with patch.object(sys, "stdout", SimpleNamespace(buffer=output)):
            assert remote.run(cfg) == 0
        receipt = json.loads(output.getvalue())
        assert receipt["status"] == "UPLOAD_VERIFIED" and inspected == [str(fixed)]
        assert receipt["snapshot_evidence"] == {"path": str(fixed), "size_bytes": len(snapshot),
            "mtime_ns": fixed.stat().st_mtime_ns, "sha256": digest(snapshot)}
        assert snapshot not in output.getvalue() and fixed.read_bytes() == snapshot
        broken = dict(cfg, remote_root=str(root / "a4_test_bundle_bad"), files={"example.py": "0" * 64})
        output = io.BytesIO()
        with patch.object(sys, "stdout", SimpleNamespace(buffer=output)):
            assert remote.run(broken) == 2
        assert json.loads(output.getvalue())["snapshot_evidence"] is None and inspected == [str(fixed)]
    return {"hash_after_verified_upload": True, "snapshot_bytes_not_returned": True,
            "invalid_package_never_hashes_snapshot": True}


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python"
    torch.set_num_threads(1)
    with tempfile.TemporaryDirectory() as tmp:
        delta = equality(Path(tmp))
        errors, count = modes(Path(tmp))
        precision = native_precision()
        attention = mha_attention()
        inline = precision_spikes(Path(tmp))
        stage = preflight(Path(tmp) / "preflight")
        subset = subset_loader(Path(tmp) / "store")
        empty = finish_empty_steps(Path(tmp) / "terminal")
        upload = upload_snapshot(Path(tmp) / "upload")
    evidence = {"status": "PASS", "python": sys.version, "interpreter": sys.executable,
                      "torch": torch.__version__, "cpu_threads": torch.get_num_threads(),
                      "original_and_observed_steps_bitwise": 20, "sample_gradient_max_abs_error": delta,
                      "reference_lr_abs_errors": errors, "mode_rows": count, "native_precision": precision, "mha_and_attention": attention,
                      "all_modes_and_truncation": True, "stage_preflight": stage, "subset_loader": subset, "inline": inline,
                      "empty_steps_terminal": empty, "sample_observer_above_100_bitwise": True,
                      "upload_snapshot": upload}
    if len(sys.argv) == 2:
        with Path(sys.argv[1]).open("xb") as stream:
            stream.write(replay.json_bytes(evidence))
    print(json.dumps(evidence, sort_keys=True))
