"""Replay the pinned CPU batch generator and export the observed diagnostic series."""
import csv
import hashlib
import importlib
import json
import math
import os
import sys
from pathlib import Path, PureWindowsPath

OUT = Path(__file__).resolve().parent
HERE = OUT.parent
ROOT = HERE.parents[4]
PLAN = HERE / "DETACHED_PIDFD_EXECUTION_V1/LAUNCH/PLAN_FINAL_V1.json"
ACCEPTANCE = HERE / "DIAG_READBACK_EXECUTION_V1/ACCEPTANCE_V1.json"
PROVENANCE = (HERE.parent / "POST_20261106_SHARED_GPU_V1/A4_ACTIONS"
              / "a4_codec1_task_20261106_v4/ATTEMPT1/RETURNED/provenance.json")
PLAN_SHA = "dc1b9a452ecc807231360fb575d09facc6a0d8512330a10e2d86d9db3c505dc9"
START, STOP, SIZE = 14401, 14676, 32


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("ascii")


def pinned(path, sha):
    raw = path.read_bytes()
    if digest(raw) != sha:
        raise ValueError("SHA differs for " + path.name)
    return raw


def local(path):
    windows = PureWindowsPath(path)
    if windows.drive.lower() != "d:" or windows.parts[1:3] != ("Codex", "Skillformer"):
        raise ValueError("path is not a workspace file: " + path)
    result = ROOT.joinpath(*windows.parts[3:]).resolve()
    if not result.is_relative_to(ROOT):
        raise ValueError("workspace escape")
    return result


def save(name, raw):
    path = OUT / name
    with path.open("xb") as out:
        out.write(raw)
    return {"path": str(path), "sha256": digest(raw), "bytes": len(raw)}


def main():
    os.environ.update(CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    import torch

    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    launch = json.loads(pinned(PLAN, PLAN_SHA))
    payload = launch["payload"]
    request_pin = payload["files"]["training_request.json"]
    request = json.loads(pinned(local(request_pin["path"]), request_pin["sha256"]))
    spec = request["training"]
    assert request["diagnostic_observation"] is True and spec["seed"] == 1001
    assert spec["head"] == "raw_waypoint" and spec["q"] == "full"

    acceptance = json.loads(ACCEPTANCE.read_bytes())
    assert acceptance["target_outcome"] == "FAILED" and acceptance["reconcile_eligible"]
    progress_pin = acceptance["artifacts"]["progress/progress.jsonl"]
    failure_pin = acceptance["artifacts"]["progress/nonfinite.json"]
    failure = json.loads(pinned(local(failure_pin["path"]), failure_pin["sha256"]))
    assert failure["phase"] == "gradient_norm" and failure["step"] == STOP
    expected = failure["record_ids"]
    assert len(expected) == SIZE
    provenance_sha = request["codec"]["provenance_sha256"]
    provenance = json.loads(pinned(PROVENANCE, provenance_sha))
    assert provenance["data_sha256"]["D0"] == {
        kind: artifact["sha256"] for kind, artifact in request["data_artifacts"]["D0"].items()}
    record_ids = provenance["record_ids"]["D0"]
    assert len(record_ids) == 60830 and len(set(record_ids)) == len(record_ids)

    bundle = payload["bundle"]["files"]
    modules = ("formal_data_boundary_v3", "formal_native_model_v2", "formal_s6_train_v2", "formal_s6_train_v3")
    checked_modules = {}
    for name in modules:
        entry = bundle[name + ".py"]
        path = local(entry["path"])
        pinned(path, entry["sha256"])
        checked_modules[name] = path
        sys.path.insert(0, str(path.parent))
    source = importlib.import_module("formal_s6_train_v3")
    for name, path in checked_modules.items():
        assert Path(sys.modules[name].__file__).resolve() == path
    native = sys.modules["formal_native_model_v2"]
    model_sources = {}
    for key, ref in request["model_sources"].items():
        entry = bundle["model_" + key + ".py"]
        assert entry["sha256"] == ref["sha256"]
        model_sources[key] = dict(path=str(local(entry["path"])), sha256=entry["sha256"])

    device = torch.device("cpu")
    ns, config = native.native_types(model_sources, codec_only=False)
    source.paired_seed(spec["seed"], device)
    seed_rng = digest(torch.get_rng_state().numpy().tobytes())
    model = source.SceneModel(ns, config, spec["q"], spec["head"], None).to(device)
    model_rng = digest(torch.get_rng_state().numpy().tobytes())
    optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                  lr=spec["learning_rate"], weight_decay=1e-4, eps=1e-4)
    scheduler = torch.optim.lr_scheduler.OneCycleLR(
        optimizer, max_lr=spec["learning_rate"], total_steps=spec["updates"])
    before_flops = torch.get_rng_state().clone()
    # One synthetic record suffices for the RNG restoration check. No real
    # arrays, weights or validation-state checkpoints are loaded.
    fake = {"agents": torch.zeros(1, 20, 9), "matrix": torch.zeros(0, 20, 32),
            "agent_valid_mask": torch.ones(1, 20, dtype=torch.bool),
            "map_valid_mask": torch.zeros(0, 20, dtype=torch.bool)}
    source.measure_flops(model, source.pack_inputs([fake], device), torch.zeros(1, 30, 2), lambda: None)
    assert torch.equal(before_flops, torch.get_rng_state())
    assert not torch.cuda.is_initialized()
    batch_rng = digest(torch.get_rng_state().numpy().tobytes())
    sequence = source.batches(len(record_ids), SIZE)
    replay = []
    for step in range(1, STOP + 1):
        indices = next(sequence)
        if step >= START:
            replay.append({"step": step, "d0_indices": indices, "record_ids": [record_ids[i] for i in indices]})
    assert len(replay) == STOP - START + 1
    actual = replay[-1]["record_ids"]
    comparison = {"step": STOP, "matched": actual == expected, "compared": SIZE,
                  "observed_order_sha256": digest(encoded(expected)), "replayed_order_sha256": digest(encoded(actual))}
    if actual != expected:
        comparison["mismatched_positions_zero_based"] = [i for i, (a, b) in enumerate(zip(actual, expected)) if a != b]
        print(json.dumps(save("REPLAY_MISMATCH_V1.json", encoded(comparison))))
        return 4

    progress = [json.loads(line) for line in pinned(local(progress_pin["path"]), progress_pin["sha256"]).splitlines()]
    expected_events = [(i, "update") for i in range(100, STOP, 100)]
    expected_events += [(i, "validation") for i in range(spec["updates"] // 20, STOP, spec["updates"] // 20)]
    expected_events.sort(key=lambda row: row[0])  # Updates precede validations at a shared step.
    expected_events.append((STOP, "nonfinite_gradient_norm"))
    assert [(row["step"], row["event"]) for row in progress] == expected_events
    assert progress[-1]["loss"] == failure["loss"]
    assert progress[-1]["gradient_norm_before_clip"] == failure["gradient_norm_before_clip"]
    fields = ("step", "event", "loss", "gradient_norm_before_clip", "learning_rate", "V0_ADE")
    series = OUT / "RAW_DIVERGENCE_PROGRESS_V1.csv"
    with series.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(progress)
    first = {}
    for threshold in (10, 100, 10000):
        above = [row for row in progress if row["gradient_norm_before_clip"] is not None
                 and float(row["gradient_norm_before_clip"]) > threshold]
        finite = [row for row in above if math.isfinite(float(row["gradient_norm_before_clip"]))]
        first[str(threshold)] = {"first_observed": above[0] if above else None,
                                 "first_finite_observed": finite[0] if finite else None}
    batches = save("D0_BATCH_REPLAY_14401_14676_V1.jsonl", b"".join(encoded(row) for row in replay))
    summary = {"status": "PASS", "python": sys.version.split()[0], "torch": torch.__version__,
               "provenance_sha256": provenance_sha, "training_request_sha256": request_pin["sha256"],
               "progress_sha256": progress_pin["sha256"], "nonfinite_sha256": failure_pin["sha256"],
               "d0_records": len(record_ids), "batch_size": SIZE, "step_range": [START, STOP],
               "batch_count": len(replay), "final_batch": comparison, "seed_cpu_rng_sha256": seed_rng,
               "model_cpu_rng_sha256": model_rng, "batch_cpu_rng_sha256": batch_rng,
               "measure_flops_cpu_rng_restored": True, "synthetic_flops_records": 1,
               "progress_rows": len(progress), "progress_event_counts": {
                   event: sum(row["event"] == event for row in progress) for event in set(row["event"] for row in progress)},
               "last_progress_event": progress[-1], "first_threshold_crossings_observed": first,
               "batches": batches, "series": {"path": str(series), "sha256": digest(series.read_bytes()),
                                               "bytes": series.stat().st_size}}
    print(json.dumps(save("REPLAY_SUMMARY_V1.json", encoded(summary))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
