"""Prepare isolated synthetic ledger copies and H5 truth using cache group names."""
import argparse
import csv
import gzip
import json
import os
from pathlib import Path
import pickle
import re

import h5py
import numpy as np

from sealed_eval import digest, require, write_once


SOURCE = Path("/home/thsxw/cl417_exposure/cl770_eval_20261129_01")
CACHE = Path("/home/thsxw/cl131/formal_s20261007/cache_v2")
PINS = {
    "mx": ("5dbe60ce03801f8e344f5aa74719afb7789e165e002627a37935759d1bfd512a",
           "eeed2e4c478ab8a7371d7f19f695090e10b975f5f28e3269f81397a63065a3ea"),
    "my": ("df6713b98f7a949e119ca9d79c133ee6186d6f0ea29a81a9bb8554032e37a1f1",
           "629e05551c989c7147f20c7b2f96d54102c5e558da066b41c69063e40687ae1b"),
}
INDEX_SHA = "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57"
MATCHED = Path("/home/thsxw/cl131/cl149_gate/development_v2_matched_recordings.csv")
MATCHED_SHA = "fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d"
WINDOW_LIST = Path("/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz")
WINDOW_LIST_SHA = "b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28"
NAME = re.compile(r"[A-Za-z0-9_.-]+\Z")


def rows(path):
    with path.open("rb") as stream:
        return [json.loads(line) for line in stream]


def tracked_file(root, relative, suffix):
    rel = Path(relative)
    require(rel.parent in (Path("."), Path("w")) and rel.suffix == suffix, "unexpected relative path")
    path = root / rel
    require(path.is_file() and path.resolve(strict=True) == path, "unexpected canonical file location")
    return path


def copy_ledger(original, target, pins):
    header_path = tracked_file(original, "HEADER.json", ".json")
    index_path = tracked_file(original, "LEDGER.jsonl", ".jsonl")
    require((digest(header_path), digest(index_path)) == pins, "terminal ledger binding mismatch")
    header = json.loads(header_path.read_bytes())
    require(header["split"] == "dev" and "source_header_sha256" not in header, "unexpected source ledger header")
    target.mkdir(mode=0o700)
    (target / "w").mkdir(mode=0o700)
    write_once(target / "HEADER.json", dict(header, split="synthetic", source_header_sha256=pins[0]))
    os.link(index_path, target / index_path.name)
    counts = [0, 0]
    ids = set()
    ledger = rows(index_path)
    for row in ledger:
        shard = tracked_file(original, row["file"], ".npz")
        require(row["window_id"] not in ids, "duplicate ledger window")
        ids.add(row["window_id"])
        copy = target / row["file"]
        os.link(shard, copy)
        require(copy.samefile(shard) and digest(copy) == row["sha256"], "copied shard identity or SHA differs")
        counts[0] += 1
        counts[1] += row["n_actions"]
    require(counts == [2915, 1688922] and digest(target / index_path.name) == pins[1], "synthetic ledger coverage mismatch")
    return ids, counts


def cache_meta(path, ids):
    require(digest(path / "WINDOWS.jsonl") == INDEX_SHA, "cache index differs")
    meta = {}
    for row in rows(path / "WINDOWS.jsonl"):
        wid = row["window_id"]
        if wid not in ids:
            continue
        rel = Path(row["meta_file"])
        require(not rel.is_absolute() and ".." not in rel.parts, "cache meta path leaves cache")
        entry = path / rel
        require(entry.resolve(strict=True) == entry and digest(entry) == row["meta_sha256"], "cache meta digest or path")
        item = json.loads(entry.read_bytes())
        require(item["window_id"] == wid and item["status"] == "cached" and wid not in meta
                and NAME.fullmatch(item["h5_group"]), "cache metadata inconsistent")
        meta[wid] = item
    require(meta.keys() == ids and len({item["h5_group"] for item in meta.values()}) == len(ids), "cache H5 group bijection")
    return meta


def s0_top1(path):
    with np.load(path, allow_pickle=False) as array:
        at = np.flatnonzero(array["a_type"] == 0)
        require(len(at) == 1, "synthetic fixture source has wrong S0 count")
        j = int(at[0])
        return array["traj"][j, int(array["top1"][j]), :60, :2]


def project_row(staged, scenes, i, wid, meta, row, mask, bad_type=False):
    sdc = str(meta["sdc_id"])
    valid = np.ones(81, dtype=np.bool_)
    valid[21:] = mask
    synthetic = {"metadata": {"sdc_id": sdc, "ts": np.arange(81, dtype=np.float64) / 10},
                 "tracks": {sdc: {"type": "PEDESTRIAN" if bad_type else "VEHICLE", "state": {"valid": valid}}}}
    scene_path = scenes / f"fixture_{i:04d}.pkl"
    with scene_path.open("xb") as stream:
        pickle.dump(synthetic, stream, protocol=4)
    scene_sha = digest(scene_path)
    fixture = {"recording_id": meta["recording_id"], "actual_anchor_timestamp_us": int(wid.split("|")[1]),
               "scenario_id": str(meta["scenario_id"]), "path": str(scene_path), "sha256": scene_sha}
    meta_path, array_path = (Path(row[key]) for key in ("meta_file", "npz_file"))
    for rel in (meta_path, array_path):
        require(not rel.is_absolute() and ".." not in rel.parts, "projection path is outside fixture")
        (staged / rel).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    write_once(staged / meta_path, dict(meta, scene_sha256=scene_sha))
    source_array = CACHE / array_path
    require(source_array.resolve(strict=True) == source_array and source_array.is_file(), "cache array alias")
    os.link(source_array, staged / array_path)
    return fixture, dict(row, meta_sha256=digest(staged / meta_path))


def write_inputs(out, metadata, matched_entries):
    t = np.arange(1, 61, dtype=np.float32) / 10
    invalid = missing_days = 0
    days = sorted({m["vehicle_day"] for wid, m in metadata.items()
                   if int(wid.split("|", 1)[0].rsplit("_veh-", 1)[1]) not in {12, 16, 17, 26, 35, 38, 47}})
    require(days, "no synthetic missing-support fixture day")
    missing_day = days[-1]
    projections = {}
    for variant in ("primary", "edge"):
        suffix = "" if variant == "primary" else "_edge"
        staged, scenes = out / ("cache" + suffix), out / ("scenes" + suffix)
        staged.mkdir(mode=0o700)
        scenes.mkdir(mode=0o700)
        os.link(CACHE / "HEADER.json", staged / "HEADER.json")
        projections[variant] = (staged, scenes, [], [], out / f"authority{suffix}_synthetic.json")
    indices = {arm: {row["window_id"]: row for row in rows(out / arm / "LEDGER.jsonl")} for arm in PINS}
    bad_scene = False
    with h5py.File(out / "truth_synthetic.h5", "x") as h5, h5py.File(out / "truth_edge_synthetic.h5", "x") as edge:
        h5.attrs["split"] = "synthetic"
        edge.attrs["split"] = "synthetic"
        all_rows = {row["window_id"]: row for row in rows(CACHE / "WINDOWS.jsonl")}
        for i, (_, meta) in enumerate(sorted(metadata.items())):
            wid = meta["window_id"]
            row = all_rows[wid]
            g = h5.create_group(meta["h5_group"])
            ng = edge.create_group(meta["h5_group"])
            xy = np.stack(((1.5 + i % 7 * 0.3) * t, np.sin(t * (0.4 + i % 5 * 0.1)) * (i % 3 + 0.5)), axis=-1)
            if meta["recording_id"] in matched_entries:
                # Known-positive rehearsal data from two existing predictions, not from source truth.
                predictions = [s0_top1(out / arm / indices[arm][wid]["file"]) for arm in PINS]
                xy = np.asarray((predictions[0] + predictions[1]) / 2, dtype=np.float32)
            trajectory = np.zeros((60, 4), dtype=np.float32)
            trajectory[:, :2] = xy
            mask = np.ones(60, dtype=bool)
            if i % 97 == 0 and meta["recording_id"] not in matched_entries:
                mask[14] = False
                invalid += 1
            edge_mask = mask.copy()
            if meta["vehicle_day"] == missing_day:
                edge_mask[14] = False
                missing_days = 1
            g.create_dataset("center_gt_trajs", data=trajectory)
            g.create_dataset("center_gt_trajs_mask", data=mask)
            ng.create_dataset("center_gt_trajs", data=trajectory)
            ng.create_dataset("center_gt_trajs_mask", data=edge_mask)
            invalid_type = not bad_scene and meta["recording_id"] in matched_entries
            bad_scene |= invalid_type
            for variant, use_mask, bad in (("primary", mask, False), ("edge", edge_mask, invalid_type)):
                staged, scenes, fixtures, stage_index, _ = projections[variant]
                fixture, stage_row = project_row(staged, scenes, i, wid, meta, row, use_mask, bad)
                fixtures.append(fixture)
                stage_index.append(stage_row)
    for staged, _, fixtures, stage_index, authority_scenarios in projections.values():
        with (staged / "WINDOWS.jsonl").open("x", encoding="utf-8") as stream:
            for row in stage_index:
                stream.write(json.dumps(row, sort_keys=True) + "\n")
        write_once(authority_scenarios, fixtures)
    require(missing_days == 1 and bad_scene, "missing synthetic eligibility edge fixtures")
    return invalid, missing_days


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    out = args.out
    require(out.is_absolute() and out.parent.resolve(strict=True) == out.parent
            and out.parent == SOURCE.parent and out.name == "cl770_b7_synthetic_20261129_01",
            "unexpected B7 staging location")
    os.umask(0o077)
    out.mkdir(mode=0o700)
    mx, counts = copy_ledger(SOURCE / "mx/ledger", out / "mx", PINS["mx"])
    my, _ = copy_ledger(SOURCE / "my/ledger", out / "my", PINS["my"])
    require(mx == my, "ledger windows differ between arms")
    metadata = cache_meta(CACHE, mx)
    require(digest(MATCHED) == MATCHED_SHA and digest(WINDOW_LIST) == WINDOW_LIST_SHA,
            "F3 list SHA mismatch")
    with MATCHED.open(encoding="utf-8", newline="") as stream:
        matched = {row["recording_id"] for row in csv.DictReader(stream)}
    with gzip.open(WINDOW_LIST, "rt", encoding="utf-8") as stream:
        require(sum(1 for _ in csv.DictReader(stream)) == 2915, "full list count mismatch")
    invalid, missing_days = write_inputs(out, metadata, matched)
    require(invalid > 0, "incomplete truth fixture missing")
    write_once(out / "binding.json", {"arm_windows": counts[0], "arm_actions": counts[1],
                                     "source_header_sha256": {arm: pins[0] for arm, pins in PINS.items()},
                                     "numpy": np.__version__, "synthetic_h5_sha256": digest(out / "truth_synthetic.h5"),
                                     "synthetic_invalid_windows": invalid, "edge_fixture_missing_days": missing_days})
    print(json.dumps({"status": "pass", "windows": counts[0], "actions": counts[1],
                      "invalid_windows": invalid, "missing_days": missing_days}))


if __name__ == "__main__":
    main()
