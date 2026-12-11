"""Explicit synthetic model, scorer, truth and assembly for local workflow tests.

These replace the unavailable live AutoBot/CL100/scene providers. The original
CL131 invariant/ledger/scoring, CL149 run_gate, CL169 and CL173 code still runs.
No callable in this module opens a path outside its supplied synthetic files.
"""
from collections import defaultdict
import importlib
import math
from pathlib import Path

import numpy as np

from amendment01 import same_arm as S


class SyntheticAdapter:
    """An order-invariant model depending on the target and valid neighbours."""
    def forward(self, obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask, track_index):
        obj = np.asarray(obj_trajs, dtype=np.float64)
        mask = np.asarray(obj_trajs_mask, dtype=bool)
        if not np.all(np.asarray(track_index) == 0):
            raise ValueError("synthetic target index changed")
        base = obj[:, 0, -1, 0] + np.sum(obj[:, 1:, -1, 0] * mask[:, 1:, -1], axis=1)
        trajectory = np.zeros((len(base), 6, 60, 5), dtype=np.float32)
        for mode in range(6):
            trajectory[:, mode, :, 0] = (base + mode * .0005)[:, None]
        probabilities = np.full((len(base), 6), .05, dtype=np.float32)
        probabilities[:, 2] = .75
        return trajectory, probabilities


class SyntheticScorer:
    """Metric algebra and an explicitly synthetic F3 comparison environment."""
    @staticmethod
    def multimodal_metrics(traj, probabilities, gt, mask):
        trajectories, target = np.asarray(traj, dtype=np.float64), np.asarray(gt, dtype=np.float64)
        valid = np.asarray(mask, dtype=bool)[:30]
        if not valid.any():
            raise ValueError("no synthetic scoring frames")
        values = [1000 * math.fsum(np.linalg.norm(trajectories[m, :30, :2][valid] - target[:30, :2][valid], axis=1)) /
                  int(valid.sum()) for m in range(6)]
        top = int(np.argmax(probabilities))
        return dict(top1_mode=top, top1_ade=values[top], min_ade=min(values), per_mode_ade=values)

    @staticmethod
    def aggregate(rows, field):
        recordings = defaultdict(list)
        for row in rows:
            recordings[(row["vehicle_id"], row["date"], row["recording_id"])].append(float(row[field]))
        days = defaultdict(list)
        for (vehicle, date, _), values in recordings.items():
            days[(vehicle, date)].append(math.fsum(values) / len(values))
        means = [math.fsum(values) / len(values) for values in days.values()]
        return dict(total=math.fsum(means) / len(means), n_days=len(days), n_recordings=len(recordings), n_windows=len(rows))

    @classmethod
    def score(cls, rows, h5_records, authority, model_outputs):
        differences = {"top1_vs_cv": [], "minade6_vs_k6": []}
        for row in rows:
            key = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]), str(row["model_timestamps_sha256"]))
            record, output = h5_records[key], model_outputs[key]
            metrics = cls.multimodal_metrics(output["trajectories"], output["probabilities"],
                                             record["center_gt_trajs"], record["center_gt_trajs_mask"])
            # These constant synthetic reference predictions are environment fixtures,
            # not a reimplementation or acceptance claim about the live CL100 gate.
            target = np.asarray(record["center_gt_trajs"], dtype=np.float64)
            valid = np.asarray(record["center_gt_trajs_mask"], dtype=bool)[:30]
            cv = float(1000 * np.linalg.norm(np.array([.10, 0.]) - target[:30, :2][valid], axis=1).mean())
            k6 = float(1000 * np.linalg.norm(np.array([.09, 0.]) - target[:30, :2][valid], axis=1).mean())
            differences["top1_vs_cv"].append(metrics["top1_ade"] - cv)
            differences["minade6_vs_k6"].append(metrics["min_ade"] - k6)
        comparisons = {}
        for name, values in differences.items():
            data = np.asarray(values, dtype=np.float64)
            mean = float(np.mean(data))
            upper = mean + 1.96 * float(np.std(data, ddof=1)) / math.sqrt(len(data)) if len(data) > 1 else mean
            comparisons[name] = dict(computable=bool(len(data)), mean_mm=mean, upper_mm=upper,
                                     n_windows=len(data))
        passed = all(row["computable"] and row["mean_mm"] < 0 and row["upper_mm"] < 0 for row in comparisons.values())
        return dict(minimum_usability_gate=dict(passed=passed, comparisons=comparisons),
                    provider="explicit-synthetic-scorer-not-live-CL100", windows=len(rows))


SCORER = SyntheticScorer()


class SyntheticTruth:
    def __init__(self, candidate, files, purpose):
        if purpose not in {"scoring", "minimum_usability_gate"}:
            raise ValueError("synthetic truth purpose is not registered")
        self.gate = dict(split="synthetic", purpose=purpose, unlocked=False)
        self.targets = S.load(files["truth"])
        self.reads, self.closed = [], False
        if self.targets["candidate"] != candidate:
            # The fixture binds identity below the data values as well as in requests.
            raise ValueError("synthetic target candidate differs")

    def get(self, window):
        if self.closed:
            raise ValueError("synthetic source already closed")
        row = self.targets["windows"][window]
        self.reads.append(window)
        return np.asarray(row["gt"], dtype=np.float64), np.asarray(row["mask"], dtype=bool)

    def close(self):
        self.closed = True


def truth(candidate, files, purpose):
    return SyntheticTruth(candidate, files, purpose)


def label_free(runtime, candidate, files):
    """Recompute synthetic predictions and native invariant checks without truth."""
    identity = S.ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})
    S.bind_identity(identity, S.load(Path(files["ledger"]) / "HEADER.json"))
    if S.digest(files["checkpoint"]) != candidate["checkpoint_sha256"]:
        raise ValueError("synthetic checkpoint differs")
    metadata = S.load(files["metadata"])
    rows = runtime.ledger._ledger_rows(str(files["ledger"]))
    if set(rows) != set(metadata) or len(rows) != candidate["expected_windows"]:
        raise ValueError("synthetic ledger coverage differs")
    invariants = importlib.import_module("cl131.invariants")
    adapter = SyntheticAdapter()
    measurements = []
    all_arrays = []
    for wid, meta in metadata.items():
        with np.load(Path(files["cache"]) / meta["synthetic_arrays"], allow_pickle=False) as store:
            arrays = {name: store[name] for name in store.files}
        predicted, side = runtime.ledger.run_window(adapter, meta, arrays, 128)
        saved, saved_side = runtime.ledger.load_shard(str(files["ledger"]), rows[wid])
        equal = all(np.array_equal(predicted[name], saved[name]) for name in predicted)
        if not equal or side != saved_side:
            raise ValueError("stored synthetic action outputs differ from the label-free model")
        t3 = invariants.t3_invalid_slots(adapter, arrays)
        t5 = invariants.t5_determinism(adapter, arrays)
        permutation = invariants.permutation(adapter, arrays)
        for result in (t3,):
            if result.get("applicable", True) and not result.get("within_T5_tol"):
                raise ValueError("synthetic invalid-slot invariant failed")
        if not t5["within_T5_tol"] or not t5["within_batch_rows_identical"]:
            raise ValueError("synthetic determinism invariant failed")
        if permutation.get("applicable", True) and not permutation.get("all_within_T5_tol"):
            raise ValueError("synthetic permutation invariant failed")
        measurements.append(dict(window_id=wid, native_checks=side["checks"], outputs_equal=equal,
                                 invalid_slots=t3, determinism=t5, permutation=permutation))
        all_arrays.append(arrays)
    batch = invariants.batch_flip(adapter, all_arrays[0], all_arrays[1:4])
    if not batch["all_within_T5_tol"]:
        raise ValueError("synthetic batch-composition invariant failed")
    return dict(candidate=candidate, epoch=100,
                checks={key: "pass" for key in ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")},
                measurements=dict(windows=measurements, batch_flip=batch),
                environment="synthetic-model; original-CL131-invariant-and-ledger-code")


def f3(runtime, candidate, files):
    """Invoke the pinned native CL149 truth-join entry on generated mappings."""
    gate_path = runtime.root / "cl149_seed2_usability_gate/cl149_gate.py"
    if S.digest(gate_path) != "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8":
        raise ValueError("native F3 source differs")
    gate = S.load_source("cl770_synthetic_native_gate", gate_path)
    metadata = S.load(files["metadata"])
    ledger = runtime.ledger._ledger_rows(str(files["ledger"]))
    assembly = dict(eval_list=[], hist={}, authority={}, model_outputs={})
    for wid, meta in metadata.items():
        recording, anchor = wid.split("|")[:2]
        row = dict(recording_id=recording, actual_anchor_timestamp_us=int(anchor),
                   model_timestamps_sha256=meta["model_timestamps_sha256"],
                   vehicle_id=meta["vehicle"], date=meta["date"])
        key = gate.identity(row)
        assembly["eval_list"].append(row)
        assembly["hist"][key] = dict(history_xy=np.zeros((21, 2)), history_valid=np.ones(21, dtype=bool))
        assembly["authority"][key] = dict(synthetic=True)
        assembly["model_outputs"][key] = gate.s0_output(str(files["ledger"]), ledger[wid])
    source = truth(candidate, files, "minimum_usability_gate")
    try:
        result, count = gate.run_gate(SCORER, assembly, source)
    finally:
        source.close()
    result["native_run_gate_sha256"] = S.digest(gate_path)
    result["truth_windows_read"] = count
    result["synthetic_provider_sha256"] = S.digest(__file__)
    return result
