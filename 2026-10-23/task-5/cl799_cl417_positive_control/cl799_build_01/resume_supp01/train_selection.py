"""Enumerate CL799's complete eligible training set with the bound r4 predicate."""

from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import sys
import tempfile

import numpy as np


INDEX = Path("/mnt/disk1/thsxw/cl417_exposure/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz")
INDEX_SHA = "ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
COUNT_SHA = "3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466"
LIVE_ROOT = Path("/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01")
GROUPS = ("X", "Y")
H5_FIELDS = ("center_objects_id", "scenario_id", "track_index_to_predict", "obj_trajs_mask", "center_gt_trajs_mask")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def compact(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def out(label, value):
    print(label, compact(value).decode("utf-8"), flush=True)


def write_file(path, data):
    require(not path.exists() and not path.is_symlink(), f"output already present: {path}")
    # The worker holds an exclusive lock. Interrupted partial files are retained.
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + ".partial.", delete=False) as stream:
        pending = Path(stream.name)
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    pending.rename(path)


def reference_count(path):
    raw = path.read_bytes()
    require(sha(raw) == COUNT_SHA, "#3242 stdout SHA differs")
    lines = raw.decode("utf-8").splitlines()
    rows = [json.loads(line.split(" ", 1)[1]) for line in lines if line.startswith("C_COVERAGE ")]
    require(len(rows) == 2 and {r["block"] for r in rows} == set(GROUPS) and
            lines[-1].startswith("RESULT COUNT_ONLY_PASS "), "#3242 completion or group shape differs")
    fields = ("eligible_vehicle_days", "eligible_recordings", "eligible_windows")
    return {r["block"]: {key: r[key] for key in fields} for r in rows}


def tally(rows):
    require(len({w["window_id"] for w in rows}) == len(rows), "duplicate eligible recording/anchor")
    counts = {}
    for block in GROUPS:
        subset = [row for row in rows if row["block"] == block]
        counts[block] = dict(eligible_vehicle_days=len({r["vehicle_day"] for r in subset}),
                             eligible_recordings=len({r["recording_id"] for r in subset}),
                             eligible_windows=len(subset))
    require(sum(r["eligible_windows"] for r in counts.values()) == len(rows), "unregistered positive-control block")
    return counts


def compare_count(rows, reference):
    observed = tally(rows)
    out("COVERAGE", dict(observed=observed, expected=reference))
    require(observed == reference, "coverage differs from #3242")
    return observed


def missing_window_control(rows, reference):
    try:
        compare_count(rows[1:], reference)
    except ValueError as error:
        require(str(error) == "coverage differs from #3242", "unexpected P1 refusal")
        out("P1_NEGATIVE", dict(observed=str(error), expected="coverage differs from #3242", removed=1))
    else:
        raise ValueError("P1 accepted a missing window")


def select_scope(base, roots, manifest_pins, removed, raw):
    scope = defaultdict(list)
    recording_roots = {}
    ambiguous_days = defaultdict(set)
    included_days = defaultdict(set)
    numbers = {"X": set(base["ENROLL"][0]), "Y": set(base["ENROLL"][1])}
    all_rows = 0
    for root, group, scenario, recording, day in csv.reader(io.StringIO(gzip.decompress(raw).decode("utf-8")), delimiter="\t"):
        all_rows += 1
        vehicle = int(recording.rsplit("_veh-", 1)[1])
        for block, other in (("X", "Y"), ("Y", "X")):
            if vehicle not in numbers[block]:
                continue
            require(recording in removed[block], "enrolled block recording retained in own exclusion arm")
            if recording in removed[other]:
                ambiguous_days[block].add(day)
                continue
            require(recording not in recording_roots or recording_roots[recording] == root,
                    "recording split between enrolled roots")
            recording_roots[recording] = root
            included_days[block].add(day)
            scope[root].append((group, scenario, recording, day, block))
    require(all_rows == 705832 and set(scope) <= set(roots) == set(manifest_pins), "bound training index inventory differs")
    for block in GROUPS:
        require(not (ambiguous_days[block] & included_days[block]), f"{block}: partial joint-removal vehicle-day")
    out("SCOPE", dict(bound_rows=all_rows, candidate_roots=len(scope), reused_r4_windows=0,
                      excluded_joint_vehicle_days={block: len(ambiguous_days[block]) for block in GROUPS}))
    return scope


def count_one_root(base, entry_root, items, pin):
    import h5py

    root_id = entry_root["root_id"]
    home = base["BASE"]
    manifest = json.loads(base["read_pinned"](Path(pin["path"]), pin["sha256"], home))
    batch = pin["batch_id"]
    require(manifest["batch_id"] == batch and batch.startswith("train-"), "training batch manifest identity")
    entries = {}
    for row in manifest["scenes"]:
        key = (str(row["scenario_id"]), row["recording_id"])
        require(key not in entries or entries[key] == row, "conflicting training scene identity")
        entries[key] = row
    by_recording = defaultdict(list)
    for group, scenario, recording, day, block in items:
        by_recording[scenario, recording, day, block].append(group)
    require(len({group for group, *_ in items}) == len(items), "duplicate training provenance group")

    counts = {block: Counter() for block in GROUPS}
    accepted = []
    text_scalar = base["text_scalar"]
    h5_path = base["train_root"](entry_root)
    with h5py.File(h5_path, "r") as h5:
        for (scenario, recording, day, block), groups in by_recording.items():
            entry = entries[scenario, recording]
            scene_path = Path(entry["path"])
            relative = scene_path.relative_to(home)
            require(relative.parts[0] in {"data", "runtime"} and batch in relative.parts and
                    scene_path.parent.name == "scenarios" and scene_path.name == f"sd_nuplan_v1.1_{scenario}.pkl",
                    "scene not in its pinned training batch")
            scene = base["decode"](base["read_pinned"](scene_path, entry["sha256"], home))
            ego = str(scene["metadata"]["sdc_id"])
            centers = [group for group in groups if text_scalar(h5[group]["center_objects_id"]) == ego]
            if not centers:
                counts[block]["no_ego_target"] += 1
                continue
            require(len(centers) == 1, "multiple enrolled ego targets for a single training anchor")
            group_id = centers[0]
            group = h5[group_id]
            require(text_scalar(group["scenario_id"]) == scenario, "training H5 scenario binding differs")
            target = int(text_scalar(group["track_index_to_predict"]))
            masks = group["obj_trajs_mask"]
            require(masks.ndim == 2 and 0 <= target < masks.shape[0], "ego index outside training H5 history")
            anchor = int(entry["actual_anchor_timestamp_us"])
            outcome = base["valid_window"](scene, (np.asarray(masks[target]),
                                                 np.asarray(group["center_gt_trajs_mask"][()])), anchor)
            counts[block][outcome] += 1
            if outcome == "qualified":
                accepted.append(dict(window_id=f"{recording}|{anchor}|ego", block=block, vehicle_day=day,
                                     recording_id=recording, actual_anchor_timestamp_us=anchor, scenario_id=scenario,
                                     sdc_id=ego, root_id=root_id, record_key=group_id, h5_name=h5_path.name,
                                     artifact_sha256=entry_root["artifact_sha256"], scene_sha256=entry["sha256"],
                                     scene_path=str(scene_path), scene_manifest_sha256=pin["sha256"]))
    require(sum(sum(c.values()) for c in counts.values()) == len(by_recording), f"{root_id}: candidate coverage")
    tally(accepted)
    return dict(windows=accepted, candidate_windows=len(by_recording), status=counts, opened_h5_fields=H5_FIELDS)


def read_root_result(path, binding):
    stored = json.loads(path.read_bytes())
    require(stored["binding"] == binding and stored["sha256"] == sha(compact(stored["result"])),
            f"completed root receipt bytes differ: {path.name}")
    return stored["result"]


def main(root):
    require(root == LIVE_ROOT and root.resolve(strict=True) == root and root.stat().st_uid == os.getuid(),
            "CL799 output root is not the reserved canonical root")
    pins = json.loads((root / "input_pins.json").read_bytes())
    for name, digest in pins.items():
        path = root / name
        require(path.parent == root and path.resolve(strict=True) == path and sha(path.read_bytes()) == digest,
                f"deployed binding differs: {name}")
    base = runpy.run_path(str(root / "r4_source.py"))
    plan = json.loads((root / "r4_selection.json").read_bytes())
    removed = {block: set(plan["removed"][block]) for block in GROUPS}
    manifest_pins = plan["manifest_pins"]
    roots = base["selected_roots"](manifest_pins)
    reference = reference_count(root / "3242_stdout.txt")
    scope = select_scope(base, roots, manifest_pins, removed, base["read_pinned"](INDEX, INDEX_SHA, INDEX.parent))

    stage = root / "qualified_by_root"
    stage.mkdir(exist_ok=True)
    output = []
    for root_id in sorted(scope):
        require(root_id.startswith("train-") and Path(root_id).name == root_id, f"unregistered root ID: {root_id}")
        dest = stage / f"{root_id}.json"
        binding = dict(inputs=pins, train_index=INDEX_SHA, root_id=root_id,
                       root_input=roots[root_id]["artifact_sha256"], manifest=manifest_pins[root_id]["sha256"],
                       candidates=sha(compact(scope[root_id])))
        if dest.exists():
            record = read_root_result(dest, binding)
            provenance = "this_job_completed_root"
        else:
            record = count_one_root(base, roots[root_id], scope[root_id], manifest_pins[root_id])
            write_file(dest, compact(dict(binding=binding, result=record, sha256=sha(compact(record)))) + b"\n")
            provenance = "live_full_root"
        output.extend(record["windows"])
        out("TRAIN_ROOT_COMPLETE", dict(root_id=root_id, source=provenance, coverage=record["status"],
                                        candidate_windows=record["candidate_windows"], receipt_sha256=sha(dest.read_bytes())))
    output.sort(key=lambda item: item["window_id"].encode("utf-8"))
    observed = compare_count(output, reference)
    missing_window_control(output, reference)
    sample_list = b"".join(compact(w) + b"\n" for w in output)
    fields = ("window_id", "block", "vehicle_day", "recording_id", "actual_anchor_timestamp_us")
    with io.StringIO(newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)
        list_csv = file.getvalue().encode("utf-8")
    records = {"WINDOWS.jsonl": sample_list, "windows.csv": list_csv}
    for name, data in records.items():
        path = root / name
        if path.exists():
            require(sha(path.read_bytes()) == sha(data), f"completed output differs: {name}")
        else:
            write_file(path, data)
    result = dict(status="P1_PASS", coverage=observed, count_receipt_sha256=COUNT_SHA, roots=len(scope),
                  input_h5_fields=H5_FIELDS, sha256={name: sha(data) for name, data in records.items()})
    write_file(root / "selection.pass.json", compact(result) + b"\n")
    out("RESULT", result)


def selftest(r4_path):
    base = runpy.run_path(str(r4_path))
    scene = {"tracks": {"ego": {"state": {"valid": np.ones(51, dtype=bool)}}},
             "metadata": {"sdc_id": "ego", "ts": np.arange(51) / 10}}
    future = np.ones(30, dtype=bool)
    history = np.ones(21, dtype=bool)
    valid = base["valid_window"](scene, (history, future), 40000000)
    future[2] = False
    invalid = base["valid_window"](scene, (history, future), 40000000)
    out("R4_MASK_CASES", dict(observed=[valid, invalid], expected=["qualified", "mask_disagrees"]))
    require([valid, invalid] == ["qualified", "mask_disagrees"], "bound mask eligibility differs")
    rows = [dict(window_id=f"w{i}", vehicle_day=f"d{i}", recording_id=f"r{i}", block=block)
            for i, block in enumerate(("X", "Y"))]
    sample_reference = {block: dict(eligible_vehicle_days=1, eligible_recordings=1, eligible_windows=1) for block in GROUPS}
    compare_count(rows, sample_reference)
    missing_window_control(rows, sample_reference)
    print("SELECTION_SELFTEST_PASS", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        selftest(Path(sys.argv[2]).resolve(strict=True))
    else:
        main(Path(sys.argv[1]))
