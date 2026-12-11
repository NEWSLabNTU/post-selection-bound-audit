"""Separately authorized raw replay worker. No training artifacts are published."""
import hashlib
import io
import os
from pathlib import Path

from formal_training_boundary_v8 import check_budget
from formal_training_run_v5 import observe_gpu
from raw_replay_scope_v2 import FILES, parse_batches, parse_reference, require, validate


def verified(item, cap):
    path = Path(item["path"])
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "replay evidence path differs")
    with path.open("rb") as stream:
        raw = stream.read(cap + 1)
    require(len(raw) <= cap and hashlib.sha256(raw).hexdigest() == item["sha256"], "replay evidence SHA/size differs")
    return raw


def replay_worker(scope, deadline):
    require(scope["authorization_key"] == "calibration_pilot" and scope["auth"]["authorized"] is True
            and scope["auth"]["purpose"] == "A4_calibration_only", "replay worker not authorized")
    request = scope["request"]
    replay = validate(request, Path(request["model_sources"]["utils"]["path"]).parent)
    os.environ.update(OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    import torch
    from formal_data_replay_load_v1 import load_replay
    from formal_native_model_v2 import SceneModel, native_types, pack_inputs
    from formal_s6_replay_diag_v2 import run

    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    check()
    batches = parse_batches(verified(replay["batches"], 2 << 20))
    reference = parse_reference(verified(replay["reference"], 2 << 20))
    snapshot_path = Path(replay["snapshot"]["path"])
    before = snapshot_path.stat()
    saved = replay["snapshot_upload"]["evidence"]
    require(before.st_size == saved["size_bytes"] and before.st_mtime_ns == saved["mtime_ns"],
            "snapshot stat differs from upload receipt")
    snapshot_raw = verified(replay["snapshot"], 128 << 20)
    after = snapshot_path.stat()
    require((before.st_size, before.st_mtime_ns, before.st_ino) == (after.st_size, after.st_mtime_ns, after.st_ino),
            "snapshot changed while reading")
    snapshot = torch.load(io.BytesIO(snapshot_raw), weights_only=True, map_location="cpu")
    require(isinstance(snapshot, dict) and set(snapshot) == {"step", "model", "optimizer"}
            and snapshot["step"] == replay["start_step"], "raw validation snapshot shape or step differs")
    data = load_replay(scope, batches, check)
    check()
    cap = request["limits"]["gpu_memory_cap_mib"]
    require(request["training"]["device"] == "cuda:0" and request["training"]["shared_resource_timing"] is True
            and scope["gpu_startup_observation"]["decision"] == "PASS", "replay GPU authorization differs")
    probe = observe_gpu(cap, "post_load", scope["gpu_evidence_dir"])
    require(probe["decision"] == "PASS", "replay post-load GPU check failed")
    device = torch.device("cuda:0")
    torch.cuda.init()
    torch.cuda.set_per_process_memory_fraction(cap / probe["memory_total_mib"], 0)
    ns, config = native_types(request["model_sources"], codec_only=False)

    def model_factory(dtype):
        return SceneModel(ns, config, "full", "raw_waypoint", None).to(device=device, dtype=dtype)

    def packed_batch(item, dtype):
        rows, targets = zip(*(data[key] for key in item["record_ids"]))
        packed = pack_inputs(rows, device)
        packed = tuple(value.to(dtype) if value.is_floating_point() else value for value in packed)
        return packed, torch.stack([torch.from_numpy(value) for value in targets]).to(device=device, dtype=dtype)

    root = Path(scope["output"])
    check()
    run(model_factory, packed_batch, snapshot, batches, reference, root, device,
        request["training"]["learning_rate"], deadline)
    torch.cuda.synchronize(device)
    check()
    artifacts = {}
    for name, cap in FILES.items():
        raw = (root.parent / name).read_bytes()
        require(len(raw) <= cap, "replay diagnostic file exceeds cap")
        artifacts[name] = hashlib.sha256(raw).hexdigest()
    return {"status": "REPLAY_COMPLETE", "replay_sha256": artifacts}
