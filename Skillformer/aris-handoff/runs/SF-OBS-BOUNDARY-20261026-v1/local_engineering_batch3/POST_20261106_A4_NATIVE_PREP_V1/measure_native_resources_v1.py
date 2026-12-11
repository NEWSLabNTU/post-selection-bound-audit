"""Measure the reviewed native arms once, using only generated tensors."""
import argparse
import hashlib
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[4]
PRODUCER_UPLOAD = (
    HERE.parent / "POST_20261106_SHARED_GPU_V1" / "CODEC1_BUNDLE_V6_TASK_V4_EXECUTION_V1"
    / "UPLOAD_PLAN_V4_BUNDLE_V6_FINAL_V1.json"
)
UPLOAD_SHA = "b1c9c25a4e6ba19a593dd723f1b02394e5eb71ecd6db83247f290342a9b10056"
HEADS = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D"}
BATCH = 32
UPDATES = 19200
V0_BATCHES = 20 * math.ceil(78437 / BATCH)


def checked_bytes(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {path.name}")
    return raw


def utc():
    return datetime.now(timezone.utc).isoformat()


def sources():
    files = json.loads(checked_bytes(PRODUCER_UPLOAD, UPLOAD_SHA))["payload"]["files"]
    tools = WORKSPACE / "aris-handoff" / "tools"
    for name in ("formal_native_model_v2.py", "formal_data_boundary_v3.py"):
        checked_bytes(tools / name, files[name]["sha256"])
    sys.path.insert(0, str(tools))
    paths = {}
    for kind in ("codec", "fourier", "state", "utils"):
        item = files[f"model_{kind}.py"]
        relative = PureWindowsPath(item["path"]).relative_to(PureWindowsPath(r"D:\Codex\Skillformer"))
        paths[kind] = dict(item, path=str(WORKSPACE.joinpath(*relative.parts)))
    from formal_native_model_v2 import SceneModel, native_types, pack_inputs

    ns, config = native_types(paths)
    return SceneModel, ns, config, pack_inputs


def model_for(model_type, ns, config, head):
    codec = None if head == "raw_waypoint" else ns["TrajectoryVAE"]()
    return model_type(ns, config, "full", head, codec)


def accounting(model):
    parameters = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return {
        "total_parameters": parameters,
        "trainable_parameters": trainable,
        "state_dict_tensor_bytes": sum(t.numel() * t.element_size() for t in model.state_dict().values()),
        "fp32_parameter_bytes": 4 * parameters,
        "fp32_gradient_bytes": 4 * trainable,
        "adamw_fp32_moment_bytes": 8 * trainable,
    }


def measure_arm(torch, model, pack_inputs, device, result):
    import numpy as np

    rng = np.random.default_rng(1001)
    rows = [{
        "agents": rng.standard_normal((20, 20, 9), dtype=np.float32),
        "matrix": rng.standard_normal((60, 20, 32), dtype=np.float32),
        "agent_valid_mask": np.ones((20, 20), dtype=bool),
        "map_valid_mask": np.ones((60, 20), dtype=bool),
    } for _ in range(BATCH)]
    target = torch.from_numpy(rng.standard_normal((BATCH, 30, 2), dtype=np.float32))
    model.to(device)
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=3e-4, weight_decay=1e-4, eps=1e-4)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=3e-4, total_steps=UPDATES)
    for step in range(1, 8):
        start = time.perf_counter()
        model.train()
        packed = pack_inputs(rows, device)
        optimizer.zero_grad(set_to_none=True)
        loss = model.loss(packed, target.to(device))
        if not bool(torch.isfinite(loss)):
            raise ValueError("nonfinite synthetic loss")
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0, error_if_nonfinite=True)
        optimizer.step()
        scheduler.step()
        loss.item()
        torch.cuda.synchronize(device)
        result["train_steps"].append({"step": step, "warmup": step <= 2,
                                      "seconds": time.perf_counter() - start})
        del packed, loss
    model.eval()
    with torch.no_grad():
        for step in range(1, 8):
            start = time.perf_counter()
            prediction, _ = model.predict(pack_inputs(rows, device))
            (prediction - target.to(device)).norm(dim=-1).mean(dim=-1).sum().item()
            torch.cuda.synchronize(device)
            result["validation_steps"].append({"step": step, "warmup": step <= 2,
                                               "seconds": time.perf_counter() - start})
            del prediction, _


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analytic", action="store_true", help="count parameters on CPU only")
    args = parser.parse_args()
    import torch

    result = {"schema": "skillformer_a4_native_synthetic_resources_v1", "started_at_utc": utc(),
              "torch": str(torch.__version__), "cuda_build": torch.version.cuda,
              "mode": "CPU_ACCOUNTING" if args.analytic else "SYNTHETIC_LOCAL_GPU",
              "batch_size": BATCH, "arms": {}, "status": "INCOMPLETE"}
    evidence = HERE / "test-evidence"
    evidence.mkdir(exist_ok=True)
    name = "CPU_ACCOUNTING_V1.json" if args.analytic else "RTX4050_ONE_SHOT_V1.json"
    with (evidence / name).open("x", encoding="utf-8") as stream:
        started = time.perf_counter()
        try:
            model_type, ns, config, pack_inputs = sources()
            if not args.analytic:
                device = torch.device("cuda:0")
                properties = torch.cuda.get_device_properties(device)
                result["device"] = properties.name
                result["device_total_bytes"] = properties.total_memory
                if "RTX 4050" not in properties.name:
                    raise ValueError("only the explicitly approved local RTX 4050 may be measured")
            for stage, head in HEADS.items():
                torch.random.default_generator.manual_seed(1001)
                model = model_for(model_type, ns, config, head)
                arm = result["arms"][stage] = accounting(model)
                if not args.analytic:
                    torch.cuda.manual_seed(1001)
                    torch.cuda.synchronize(device)
                    torch.cuda.reset_peak_memory_stats(device)
                    arm.update(train_steps=[], validation_steps=[])
                    try:
                        measure_arm(torch, model, pack_inputs, device, arm)
                    finally:
                        arm["max_memory_allocated"] = torch.cuda.max_memory_allocated(device)
                        arm["max_memory_reserved"] = torch.cuda.max_memory_reserved(device)
                    train = [row["seconds"] for row in arm["train_steps"] if not row["warmup"]]
                    val = [row["seconds"] for row in arm["validation_steps"] if not row["warmup"]]
                    arm["steady_training_seconds_per_step"] = sum(train) / len(train)
                    arm["steady_validation_seconds_per_step"] = sum(val) / len(val)
                    arm["projected_loop_seconds"] = (UPDATES * arm["steady_training_seconds_per_step"]
                                                     + V0_BATCHES * arm["steady_validation_seconds_per_step"])
                    del model
                    torch.cuda.empty_cache()
            result["status"] = "PASS"
        except (RuntimeError, ValueError, OSError, KeyError, ImportError) as exc:
            result.update(status="FAILED", error=f"{type(exc).__name__}: {exc}")
        finally:
            result.update(finished_at_utc=utc(), elapsed_seconds=time.perf_counter() - started)
            json.dump(result, stream, indent=2, allow_nan=False)
            stream.write("\n")
    print(json.dumps(result, allow_nan=False))
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
