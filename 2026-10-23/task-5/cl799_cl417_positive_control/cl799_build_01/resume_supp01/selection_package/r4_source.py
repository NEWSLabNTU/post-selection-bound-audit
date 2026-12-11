"""Count registered train-only ego windows on 243. No model/cache/ledger output."""
import base64
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import datetime, timedelta, timezone
import gzip
import hashlib
import io
import json
from pathlib import Path
import pickle
import sys

import numpy as np


BASE = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
TRAIN_H5 = BASE / "data/h5_trainorder"
ENROLL = (12, 16, 17, 26, 38), (35, 47)
ALLOWED_NUMPY = {"ndarray", "dtype", "_reconstruct", "scalar", "_frombuffer"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read_pinned(path, expected, parent):
    require(path.is_absolute() and parent in path.parents and path.resolve(strict=True) == path,
            "unbound training path")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == expected, "training source digest differs")
    return raw


class Reader(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "builtins" and name in {"list", "dict", "tuple", "str", "float", "int", "bool", "bytes", "set",
                                              "frozenset", "complex"}:
            return super().find_class(module, name)
        if module == "collections" and name in {"defaultdict", "OrderedDict"}:
            return super().find_class(module, name)
        if module in {"numpy", "numpy.core.multiarray", "numpy._core.multiarray", "numpy.core.numeric",
                      "numpy._core.numeric"} and name in ALLOWED_NUMPY:
            return super().find_class(module, name)
        raise ValueError(f"unexpected training pickle class {module}.{name}")


def decode(raw):
    return Reader(io.BytesIO(raw)).load()


def text_scalar(dataset):
    value = np.asarray(dataset[()]).reshape(())
    scalar = value.item()
    return scalar.decode("utf-8") if isinstance(scalar, bytes) else str(scalar)


def valid_window(scene, ego_masks, anchor):
    sdc = str(scene["metadata"]["sdc_id"])
    track = scene["tracks"][sdc]
    state_valid = np.asarray(track["state"]["valid"]).reshape(-1)
    timestamps = np.asarray(scene["metadata"]["ts"], dtype=np.float64).reshape(-1)
    if len(state_valid) < 51 or len(timestamps) < 51 or not np.isfinite(timestamps[:51]).all():
        return "short_or_nonfinite"
    values = np.rint((timestamps[:51] - timestamps[20]) * 1e6)
    require(np.max(np.abs(values)) < 1e9, "unregistered timestamp units")
    stamps = values.astype(np.int64) + anchor
    if stamps[20] != anchor or not (np.diff(stamps) > 0).all():
        return "anchor_times"
    past, future = ego_masks
    if past.shape != (21,) or future.ndim != 1 or len(future) < 30:
        return "mask_shape"
    if not np.array_equal(past.astype(bool), state_valid[:21].astype(bool)) or not np.array_equal(
            future[:30].astype(bool), state_valid[21:51].astype(bool)):
        return "mask_disagrees"
    if not state_valid[:21].all():
        return "invalid_history"
    if not state_valid[21:51].all():
        return "invalid_future"
    return "qualified"


def train_root(root):
    path = Path(root["h5_dir"]) / "0.h5"
    require(path.parent.parent == TRAIN_H5 and path.parent.name == root["root_id"]
            and path.resolve(strict=True) == path and root["acceptance_state"] == "COMMITTED",
            "training H5 root is outside the formal training set")
    return path


def selected_roots(inputs):
    digest = "384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363"
    job = json.loads(read_pinned(BASE / "code/task_CL107_formal_v3/job_payload.json", digest, BASE))
    frozen = json.loads(read_pinned(BASE / "code/task_CL107_formal_v3/frozen/frozen_roots.json",
                                    "8eeb9cdb413f206086e7b5a681dd414cc342c02ffc466cc01e44a1aab8beb668", BASE))
    job_roots = job["roots"]
    if isinstance(job_roots, dict):
        job_roots = job_roots.values()
    by_id = {root["root_id"]: root for root in job_roots}
    enrolled = {root["root_id"]: root for root in frozen["roots"]}
    require(by_id.keys() == enrolled.keys() == inputs.keys(), "formal root set differs")
    for root_id, root in by_id.items():
        require(root["artifact_sha256"] == enrolled[root_id]["artifact_sha256"]
                and root["file_list_sha256"] == enrolled[root_id]["file_list_sha256"],
                "formal training H5 or index identity changed")
    return by_id


def count_root(root_id, root, items, pin, prior=None):
    import h5py

    manifest = json.loads(read_pinned(Path(pin["path"]), pin["sha256"], BASE))
    batch = pin["batch_id"]
    require(manifest["batch_id"] == batch and batch.startswith("train-"), "training batch identity differs")
    ids = {}
    for row in manifest["scenes"]:
        key = (str(row["scenario_id"]), row["recording_id"])
        require(key not in ids or ids[key] == row, "conflicting training scene identity")
        ids[key] = row
    by_record = defaultdict(list)
    for group, scenario, recording, day, block in items:
        by_record[scenario, recording, day, block].append(group)
    require(len({group for group, *_ in items}) == len(items), "duplicate training provenance group")
    if prior is not None:
        require(prior["candidate_windows"] == len(by_record), "saved completed root coverage changed")
        for block in ("X", "Y"):
            require(sum(prior["status"].get(block, {}).values()) == sum(key[-1] == block for key in by_record),
                    "saved completed root block coverage changed")
    status, eligible = defaultdict(Counter), defaultdict(dict)
    found_recordings = set()
    with h5py.File(train_root(root), "r") as h5:
        for (scenario, recording, day, block), groups in by_record.items():
            if prior is not None and (recording in found_recordings or not prior["status"].get(block, {}).get("qualified", 0)):
                continue
            entry = ids[scenario, recording]
            path = Path(entry["path"])
            relative = path.relative_to(BASE)
            require(relative.parts[0] in {"data", "runtime"} and batch in relative.parts
                    and path.parent.name == "scenarios" and path.name == f"sd_nuplan_v1.1_{scenario}.pkl",
                    "scene not in the pinned training batch")
            scene = decode(read_pinned(path, entry["sha256"], BASE))
            ego = str(scene["metadata"]["sdc_id"])
            center_rows = [h5[group] for group in groups if text_scalar(h5[group]["center_objects_id"]) == ego]
            if not center_rows:
                status[block]["no_ego_target"] += 1
                continue
            require(len(center_rows) == 1, "multiple enrolled ego targets for a single training anchor")
            group = center_rows[0]
            require(text_scalar(group["scenario_id"]) == scenario, "training H5 scenario binding differs")
            target = int(text_scalar(group["track_index_to_predict"]))
            masks = group["obj_trajs_mask"]
            require(0 <= target < masks.shape[0] and masks.ndim == 2, "ego index outside training H5 history")
            anchor = int(entry["actual_anchor_timestamp_us"])
            outcome = valid_window(scene, (np.asarray(masks[target]), np.asarray(group["center_gt_trajs_mask"][()])), anchor)
            status[block][outcome] += 1
            if outcome == "qualified":
                key = (recording, anchor)
                require(key not in eligible[block], "duplicate eligible training anchor in one root")
                eligible[block][key] = day
                found_recordings.add(recording)
    if prior is not None:
        for block in ("X", "Y"):
            prior_status = Counter(prior["status"].get(block, {}))
            require(len(eligible[block]) <= prior_status["qualified"] and
                    bool(eligible[block]) == bool(prior_status["qualified"]), "saved root has inconsistent eligibility witnesses")
            status[block] = prior_status
    return root_id, len(by_record), status, eligible


def main(plan):
    manifest_pins = plan["manifest_pins"]
    roots = selected_roots(manifest_pins)
    previous = plan.get("previous", {})
    removed = {block: set(recs) for block, recs in plan["removed"].items()}
    index_sha = "ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
    parent = Path("/mnt/disk1/thsxw/cl417_exposure/p1")
    index = read_pinned(parent / "SAMPLE_PROVENANCE_INDEX.tsv.gz", index_sha, parent)
    scope = defaultdict(list)
    all_rows = 0
    candidate_recs = defaultdict(set)
    candidate_days = defaultdict(set)
    shared_days = defaultdict(set)
    recording_roots = {}
    numbers = {"X": set(ENROLL[0]), "Y": set(ENROLL[1])}
    for row in csv.reader(io.StringIO(gzip.decompress(index).decode("utf-8")), delimiter="\t"):
        root, group, scenario, recording, day = row
        all_rows += 1
        vehicle = int(recording.rsplit("_veh-", 1)[1])
        for block, other in (("X", "Y"), ("Y", "X")):
            if vehicle not in numbers[block]:
                continue
            require(recording in removed[block], "registered block recording retained in own exclusion arm")
            if recording in removed[other]:
                shared_days[block].add(day)
                continue
            require(recording not in recording_roots or recording_roots[recording] == root,
                    "recording split between enrolled roots")
            recording_roots[recording] = root
            scope[root].append((group, scenario, recording, day, block))
            candidate_recs[block].add(recording)
            candidate_days[block].add(day)
    require(all_rows == 705832 and set(previous) <= set(scope) <= set(roots), "formal training index completeness")
    print("TRAIN_PLAN " + json.dumps({"registered_candidate_roots": len(scope), "reusing_completed_roots": len(previous),
                                    "need_full_root_count": len(scope) - len(previous)}, sort_keys=True), flush=True)
    status = defaultdict(Counter)
    recs, days, windows = defaultdict(set), defaultdict(set), defaultdict(set)
    failed = []
    with ThreadPoolExecutor(max_workers=1) as pool:
        ordered = sorted(scope.items(), key=lambda item: (item[0] not in previous, len(item[1])))
        jobs = {pool.submit(count_root, root_id, roots[root_id], items, manifest_pins[root_id], previous.get(root_id)): root_id
                for root_id, items in ordered}
        for job in as_completed(jobs):
            try:
                root_id, root_windows, root_status, root_eligible = job.result()
            except (KeyError, ValueError, OSError) as error:
                failed.append(jobs[job])
                print("TRAIN_ROOT_FAILED", jobs[job], type(error).__name__, str(error), flush=True)
                continue
            for block in ("X", "Y"):
                status[block].update(root_status[block])
                for key, day in root_eligible[block].items():
                    require(key not in windows[block], "duplicate eligible training anchor")
                    windows[block].add(key)
                    recs[block].add(key[0])
                    days[block].add(day)
            print("TRAIN_ROOT_DONE " + json.dumps({"root_id": root_id, "candidate_windows": root_windows,
                  "source": "bound_prior_counts_with_fresh_recording_witnesses" if root_id in previous else "live_full",
                  "eligible_recordings": {block: len({rec for rec, _ in root_eligible[block]}) for block in ("X", "Y")},
                  "eligible_day_hashes": {block: sorted({hashlib.sha256(day.encode()).hexdigest()
                                                        for day in root_eligible[block].values()}) for block in ("X", "Y")},
                  "status": root_status}, sort_keys=True), flush=True)
    require(not failed, "one or more training roots failed")
    for block in ("X", "Y"):
        count = status[block]["qualified"]
        scale = count / 2915
        result = {"block": block, "eligible_vehicle_days": len(days[block]), "eligible_recordings": len(recs[block]),
                  "eligible_windows": count, "candidate_days": len(candidate_days[block]),
                  "candidate_recordings": len(candidate_recs[block]), "days_excluded_by_other_arm": len(shared_days[block]),
                  "statuses": status[block], "estimated_actions_per_arm": round(scale * 1688922),
                  "dual_arm_estimated_disk_bytes": round(2 * scale * 12452154388),
                  "dual_arm_estimated_gpu_minutes_historical": round(2 * scale * (35 + 47 / 60), 2)}
        print("C_COVERAGE " + json.dumps(result, sort_keys=True), flush=True)
    print("RESULT COUNT_ONLY_PASS", datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"), flush=True)


if __name__ == "__main__":
    main(json.loads(base64.b64decode(sys.argv[1], validate=True)))
