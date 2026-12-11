nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -euo pipefail
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
base=/home/thsxw/cl417_exposure
code=$base/cl770_b7_code_20261129_01
run=$base/cl770_b7_run_20261129_01
fixture=$base/cl770_b7_synthetic_20261129_01
for p in "$code" "$run" "$fixture"; do test ! -e "$p" && test ! -L "$p"; done
test "$(realpath -e "$base")" = "$base"
umask 077
mkdir -- "$code"
cat > "$code/b7_flow.py" <<'CL770_BOUND_PY'
"""Run the synthetic rehearsal in independently sealed child processes."""
import json
import os
from pathlib import Path
import subprocess
import sys

from sealed_eval import SealedRun, digest, public_status, python_stage, require, write_once


HERE = Path(__file__).resolve().parent
GATE = Path("/home/thsxw/cl131/cl149_gate")
FORMAL = Path("/home/thsxw/cl131/formal_s20261007")
BASE = Path("/home/thsxw/cl417_exposure")
FIXTURE = BASE / "cl770_b7_synthetic_20261129_01"
RUN = BASE / "cl770_b7_run_20261129_01"


def read_json(path):
    return json.loads(path.read_bytes())


def publish(stage, state, counts=None):
    print(json.dumps(public_status(stage, state, counts), sort_keys=True), flush=True)


def run_child(sealed, stage, *args):
    return sealed.start(python_stage(stage, *args))


def skipped(sealed, stage):
    sealed.skip(stage)
    publish(stage, "not_run")


def collect_negative(sealed):
    base = sealed.root / "edge_f3"
    base.mkdir(mode=0o700)
    command = (sys.executable, "-B", "-m", "b7_stages", "edge", str(FIXTURE), str(base), "--arm", "mx")
    with (base / "stdout.txt").open("xb") as out, (base / "stderr.txt").open("xb") as err:
        result = subprocess.run(command, cwd=base, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                close_fds=True, start_new_session=True, umask=0o077)
    stderr = (base / "stderr.txt").read_text(errors="replace")
    actual_stop = result.returncode != 0 and ("ScoringStopped" in stderr)
    write_once(base / "control.json", {"status": "pass" if actual_stop else "fail", "rc": result.returncode,
                                      "stdout_sha256": digest(base / "stdout.txt"), "stderr_sha256": digest(base / "stderr.txt")})
    require(actual_stop, "synthetic ineligible F3 did not stop via the original gate")


def main():
    os.umask(0o077)
    sealed = SealedRun(RUN)
    files = [HERE / filename for filename in ("b7_flow.py", "b7_prepare.py", "b7_stages.py",
                                               "sealed_eval.py", "d5.py", "metrics.py")]
    sealed.bind(files + [FORMAL / "code/cl131/scoring.py", GATE / "cl149_gate.py"])
    base, rc = run_child(sealed, "prepare", "b7_prepare", FIXTURE)
    if rc:
        publish("prepare", "fail")
        return 2
    bind = read_json(FIXTURE / "binding.json")
    publish("prepare", "pass", {"windows": bind["arm_windows"], "actions": bind["arm_actions"],
                                 "invalid_windows": bind["synthetic_invalid_windows"],
                                 "missing_days": bind["edge_fixture_missing_days"]})
    collect_negative(sealed)
    gates = {}
    for arm in ("mx", "my"):
        name = arm + "_f3"
        base = RUN / name
        _, rc = run_child(sealed, name, "b7_stages", "f3", FIXTURE, base, "--arm", arm)
        if rc:
            publish(name, "fail")
            return 2
        result = read_json(base / "control.json")
        gates[arm] = result["passed"]
        publish(name, "pass" if gates[arm] else "fail", {"truth_windows": result["truth_windows"]})
    for arm in ("mx", "my"):
        name = arm + "_score"
        if not gates[arm]:
            skipped(sealed, name)
            continue
        base = RUN / name / "score"
        _, rc = run_child(sealed, name, "cl131.scoring", "--ledger", FIXTURE / arm,
                          "--cache", FIXTURE / "cache", "--h5", FIXTURE / "truth_synthetic.h5",
                          "--scorer-dir", GATE, "--out", base)
        if rc:
            publish(name, "fail")
            return 2
        result = read_json(base / "SUMMARY.json")
        publish(name, "pass", {"windows": result["windows"], "invalid_windows": result["windows"] - result["scorable"]})
    for arm in ("mx", "my"):
        name = arm + "_reconcile"
        if not gates[arm]:
            skipped(sealed, name)
            continue
        base = RUN / name
        _, rc = run_child(sealed, name, "b7_stages", "reconcile", FIXTURE, base,
                          "--arm", arm, "--source", RUN / (arm + "_score") / "score")
        if rc:
            publish(name, "fail")
            return 2
        publish(name, "pass", {"windows": read_json(base / "reconciliation.json")["windows"]})
    if all(gates.values()):
        name = "trigger"
        _, rc = run_child(sealed, name, "b7_stages", name, FIXTURE, RUN / name, "--source", RUN)
        if rc or not (RUN / name / "receipt.json").is_file():
            publish(name, "fail")
            return 2
        publish(name, "pass")
    else:
        skipped(sealed, "trigger")
    name = "p6"
    _, rc = run_child(sealed, name, "b7_stages", name, FIXTURE, RUN / name)
    if rc:
        publish(name, "fail")
        return 2
    publish(name, "pass", {"checked": read_json(RUN / name / "p6.json")["checked"]})
    return 0 if all(gates.values()) else 3


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, OSError, KeyError):
        print('{"status":"integrity_stop"}', flush=True)
        sys.exit(2)
CL770_BOUND_PY
printf '%s  %s\n' 2dcdbfda68571967633f9f4f84bcd34d96ce4795cee23de7c27381759006fac0 "$code/b7_flow.py" | sha256sum -c -
cat > "$code/b7_prepare.py" <<'CL770_BOUND_PY'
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
CL770_BOUND_PY
printf '%s  %s\n' 296943977bd8be7cc79ddad063cacbbb128d8177e0841f069a22fbc48618a530 "$code/b7_prepare.py" | sha256sum -c -
cat > "$code/b7_stages.py" <<'CL770_BOUND_PY'
"""Bound synthetic-only F3, reconciliation, trigger and P6 stages."""
import argparse
import json
import os
from pathlib import Path
import sys

import numpy as np

from b7_prepare import CACHE, MATCHED, MATCHED_SHA, PINS, SOURCE, WINDOW_LIST, WINDOW_LIST_SHA, rows
import d5
import metrics
from sealed_eval import digest, require, write_once


FORMAL = Path("/home/thsxw/cl131/formal_s20261007")
GATE = Path("/home/thsxw/cl131/cl149_gate")
EXPECT = {"mx": "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d",
          "my": "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3"}
PIN_GATE = "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8"
PIN_FORMAL = {
    FORMAL / "cache_v2/HEADER.json": "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002",
    FORMAL / "cache_v2/WINDOWS.jsonl": "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57",
    FORMAL / "ledger/HEADER.json": "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e",
    FORMAL / "ledger/LEDGER.jsonl": "c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d",
    FORMAL / "ckpt/epoch=100-b32f9d9371c094e85.ckpt": "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645",
    FORMAL.parent / "formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt": "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381",
    SOURCE.parent.parent / "unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/RUN_LINEAGE.jsonl":
        "cc2e129ec9ad6c64a9bdf68257daf576dcb1df8ae13bb9895830c4e1de8ebc0d",
    SOURCE.parent.parent / "unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1/RUN_LINEAGE.jsonl":
        "d63b374ceb764e56be5a14b15376e039fd85a33a460c10870fda35d4dbe47a0c",
}


def metadata(root):
    from cl131 import cache_build

    cache = root / "cache"
    _, index = cache_build.cache_index(cache)
    return {wid: cache_build.load_window(cache, dict(row, npz_file=None))[0] for wid, row in index.items()}


def f3(root, arm, out, edge=False):
    from cl131.scoring import H5Truth
    import cl149_gate

    require(digest(Path(cl149_gate.__file__)) == PIN_GATE, "F3 module bound digest differs")
    scorer, _ = cl149_gate.load_ego_scorer(str(GATE), str(GATE / "eligibility_v1_0_1.py"))
    scene_key = "authority_edge_synthetic.json" if edge else "authority_synthetic.json"
    fixture = json.loads((root / scene_key).read_bytes())
    scene_root = root / ("scenes_edge" if edge else "scenes")
    cache = root / ("cache_edge" if edge else "cache")
    require(all(Path(row["path"]).parent == scene_root and Path(row["path"]).resolve(strict=True).parent == scene_root
                for row in fixture), "F3 received path outside synthetic scene root")
    manifest = {(row["recording_id"], row["actual_anchor_timestamp_us"]): row for row in fixture}
    require(len(manifest) == 2915, "duplicate synthetic F3 authority")
    assembly = cl149_gate.assemble(cl149_gate.read_window_list(str(WINDOW_LIST), WINDOW_LIST_SHA),
                                  cl149_gate.read_matched(str(MATCHED), MATCHED_SHA),
                                  manifest, str(scene_root), str(cache), str(root / arm))
    truth_name = "truth_edge_synthetic.h5" if edge else "truth_synthetic.h5"
    truth = H5Truth("synthetic", str(root / truth_name), str(cache), cl149_gate.PURPOSE)
    try:
        result, n = cl149_gate.run_gate(scorer, assembly, truth)
    finally:
        truth.f.close()
    gate = result["minimum_usability_gate"]
    serial = json.loads(json.dumps(cl149_gate.jsonable(result), default=cl149_gate._json_default))
    write_once(out / "f3.json", serial)
    write_once(out / "control.json", {"passed": gate["passed"], "truth_windows": n})


def reconcile(root, arm, out, score):
    cache, ledger = root / "cache", root / arm
    header = json.loads((ledger / "HEADER.json").read_bytes())
    src = SOURCE / arm / "ledger"
    require(header["split"] == "synthetic" and header["source_header_sha256"] == PINS[arm][0]
            and header["model"]["checkpoint_sha256"] == EXPECT[arm] and header["model"]["epoch_completed"] == 100
            and header["batch_size"] == 128 and digest(src / "HEADER.json") == PINS[arm][0]
            and digest(ledger / "LEDGER.jsonl") == PINS[arm][1], "arm ledger provenance differs")
    index = {row["window_id"]: row for row in rows(cache / "WINDOWS.jsonl")}
    ledger_rows = rows(ledger / "LEDGER.jsonl")
    require(len(ledger_rows) == len(index) == 2915 and
            all(index[row["window_id"]]["npz_sha256"] == row["cache_npz_sha256"] for row in ledger_rows),
            "same-arm cache/action ancestry differs")
    summary = json.loads((score / "SUMMARY.json").read_bytes())
    require(summary["split"] == "synthetic" and summary["windows"] == 2915 and summary["scorable"] > 0,
            "score summary not bound to synthetic")
    datasets = metrics.same_arm_extract(score / "windows.csv", score / "actions.csv", metadata(root))
    require(sum(row["J"] is not None for row in datasets.values()) == summary["scorable"], "slice completeness differs")
    write_once(out / "window_metrics.json", datasets)
    binding = {str(path): digest(path) for path in (ledger / "HEADER.json", ledger / "LEDGER.jsonl", cache / "WINDOWS.jsonl",
                score / "SUMMARY.json", score / "windows.csv", score / "actions.csv", out / "window_metrics.json")}
    write_once(out / "reconciliation.json", {"arm": arm, "checkpoint_sha256": EXPECT[arm], "split": "synthetic",
                                            "basis_sha256": binding, "windows": len(datasets)})


def trigger(root, out, run):
    lst = [json.loads((run / f"{arm}_reconcile/window_metrics.json").read_bytes()) for arm in ("mx", "my")]
    metadata_by_id = metadata(root)
    roster = {}
    for wid, row in metadata_by_id.items():
        number = int(wid.split("|", 1)[0].rsplit("_veh-", 1)[1])
        block = "X" if number in {12, 16, 17, 26, 38} else "Y" if number in {35, 47} else "other"
        roster[row["vehicle_day"]] = block
    require([sum(value == block for value in roster.values()) for block in d5.BLOCKS] == [16, 10, 14],
            "synthetic support roster differs")
    contrasts, coverage = {}, {}
    for metric in ("J", "H", "Hdel"):
        tables, coverage[metric] = d5.daily_tables(*lst, roster, metric)
        contrasts[metric] = {name: d5.band(tables, coefficients) for name, coefficients in d5.CONTRASTS.items()}
    decision = d5.decide((True, True), True, contrasts["J"]["e"])
    write_once(out / "sealed_contrasts.json", {"contrasts": contrasts, "coverage": coverage})
    write_once(out / "receipt.json", {"decision": decision, "numpy": np.__version__, "rng": "PCG64(20261120)",
                                    "variance": "numpy.var(x, axis=-1, dtype=numpy.float64, ddof=1)",
                                    "zero_se": "exact", "inputs": [digest(run / f"{arm}_reconcile/window_metrics.json")
                                                                   for arm in ("mx", "my")],
                                    "implementations": [digest(Path(d5.__file__)), digest(Path(__file__))]})


def p6(out):
    checks = {}
    for path, want in PIN_FORMAL.items():
        require(path.resolve(strict=True) == path and digest(path) == want, "P6 original identity differs")
        checks[str(path)] = {"sha256": want, "bytes": path.stat().st_size}
    for arm, want in PINS.items():
        path = SOURCE / arm / "ledger"
        require((digest(path / "HEADER.json"), digest(path / "LEDGER.jsonl")) == want, "source ledger changed")
    write_once(out / "p6.json", {"paths": checks, "checked": len(checks), "status": "pass"})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("f3", "edge", "reconcile", "trigger", "p6"))
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--arm", choices=("mx", "my"))
    parser.add_argument("--source", type=Path)
    a = parser.parse_args()
    if a.stage in ("f3", "edge"):
        f3(a.root, a.arm, a.out, a.stage == "edge")
    elif a.stage == "reconcile":
        reconcile(a.root, a.arm, a.out, a.source)
    elif a.stage == "trigger":
        trigger(a.root, a.out, a.source)
    else:
        p6(a.out)


if __name__ == "__main__":
    main()
CL770_BOUND_PY
printf '%s  %s\n' 73260c41c18020b7cdde20bd2c1725f0f249ef4a523831f683dd49223e429197 "$code/b7_stages.py" | sha256sum -c -
cat > "$code/sealed_eval.py" <<'CL770_BOUND_PY'
"""Process isolation and sealed output for the CL770 synthetic evaluation."""
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


STAGE_ORDER = ("prepare", "mx_f3", "my_f3", "mx_score", "my_score",
               "mx_reconcile", "my_reconcile", "trigger", "p6")
PUBLIC_STATES = {"pass", "fail", "not_run", "integrity_stop", "precision_undetermined"}
PUBLIC_COUNT_KEYS = {"windows", "actions", "recordings", "days", "truth_windows",
                     "files", "checked", "invalid_windows", "missing_days"}
NAME = re.compile(r"[a-z][a-z0-9_-]+\Z")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def write_once(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def public_status(stage, status, counts=None):
    counts = {} if counts is None else counts
    require(stage in STAGE_ORDER and status in PUBLIC_STATES, "invalid public status")
    require(set(counts) <= PUBLIC_COUNT_KEYS and all(type(count) is int and count >= 0 for count in counts.values()),
            "restricted fields in public output")
    return {"stage": stage, "status": status, "counts": counts}


@dataclass(frozen=True)
class Stage:
    name: str
    command: tuple


class SealedRun:
    def __init__(self, root):
        root = Path(root)
        parent = root.parent.resolve(strict=True)
        require(os.name == "posix" and root.is_absolute() and parent == root.parent and NAME.fullmatch(root.name),
                "sealed root must have a canonical trusted parent")
        root.mkdir(mode=0o700)
        require(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid()
                and stat.S_IMODE(root.stat().st_mode) == 0o700, "sealed root privacy check failed")
        self.root = root
        self.next_stage = 0

    def bind(self, paths):
        """Resolve this input manifest before handing any numerical data to a child."""
        import numpy as np

        values = {str(path): digest(path) for path in paths}
        write_once(self.root / "binding.json", {"split": "synthetic", "numpy": np.__version__, "sha256": values})

    def start(self, stage, environment=None):
        require(self.next_stage < len(STAGE_ORDER) and stage.name == STAGE_ORDER[self.next_stage], "stage order differs")
        base = self.root / stage.name
        base.mkdir(mode=0o700)
        try:
            with (base / "stdout.txt").open("xb") as out, (base / "stderr.txt").open("xb") as err:
                with subprocess.Popen(stage.command, cwd=base, env=environment, stdin=subprocess.DEVNULL,
                                      stdout=out, stderr=err, close_fds=True, start_new_session=True, umask=0o077) as child:
                    rc = child.wait()
                out.flush()
                err.flush()
                os.fsync(out.fileno())
                os.fsync(err.fileno())
            write_once(base / "process.json", {"stage": stage.name, "pid": child.pid, "rc": rc,
                                             "stdout_sha256": digest(base / "stdout.txt"),
                                             "stderr_sha256": digest(base / "stderr.txt")})
        except OSError as error:
            raise RuntimeError("sealed stage I/O failure") from error
        self.next_stage += 1
        return base, rc

    def skip(self, stage):
        require(stage == STAGE_ORDER[self.next_stage], "skip order differs")
        base = self.root / stage
        base.mkdir(mode=0o700)
        write_once(base / "skipped.json", {"stage": stage, "status": "not_run"})
        self.next_stage += 1


def python_stage(name, module, *args):
    return Stage(name, (sys.executable, "-B", "-m", module, *map(str, args)))
CL770_BOUND_PY
printf '%s  %s\n' badee49ee22b8eccfd588d57183b38dee5b3dbf88306c6365d6cfeadc40f53de "$code/sealed_eval.py" | sha256sum -c -
cat > "$code/d5.py" <<'CL770_BOUND_PY'
"""CL417 D5 arithmetic. Callers must keep inputs and returned values sealed."""
from collections import defaultdict
import math

import numpy as np


REDRAWS = 9999
SEED = 20261120
DELTA_MM = 3.1852250056378315
CONTRASTS = {"e_X": (1.0, 0.0, 0.0), "e_Y": (0.0, 1.0, 0.0),
             "e": (0.5, 0.5, 0.0), "delta": (0.5, -0.5, 0.0),
             "c": (0.0, 0.0, 1.0), "c_minus_delta": (-0.5, 0.5, 1.0)}
BLOCKS = ("X", "Y", "other")


def band(tables, coefficients):
    """Tables are signed X, Y and other vehicle-day values."""
    if len(tables) != 3 or len(coefficients) != 3:
        raise ValueError("expected three support tables and three coefficients")
    arrays = [np.array([table[key] for key in sorted(table, key=lambda key: key.encode("utf-8"))],
                       dtype=np.float64) for table in tables]
    if not all(np.isfinite(values).all() for values in arrays) or not all(map(math.isfinite, coefficients)):
        raise ValueError("nonfinite input")
    used = [(array, coefficient) for array, coefficient in zip(arrays, coefficients) if coefficient]
    if not used:
        raise ValueError("zero contrast")
    result = dict(point=None, lower=None, upper=None, usable=False, reason=None, discarded=0)
    if any(not len(array) for array, _ in used):
        return dict(result, reason="empty_support")
    point = np.float64(0)
    for array, coefficient in used:
        point += coefficient * np.mean(array, dtype=np.float64)
    result["point"] = float(point)
    if any(len(array) < 5 for array, _ in used):
        return dict(result, reason="insufficient_days")
    variance = np.float64(0)
    for array, coefficient in used:
        variance += coefficient**2 * np.var(array, axis=-1, dtype=np.float64, ddof=1) / len(array)
    se = np.sqrt(variance)
    if not np.isfinite(point) or not np.isfinite(se):
        raise ValueError("nonfinite observed contrast")
    if se == 0:
        return dict(result, reason="observed_se_zero")
    rng = np.random.Generator(np.random.PCG64(SEED))
    points = np.zeros(REDRAWS, dtype=np.float64)
    variances = np.zeros(REDRAWS, dtype=np.float64)
    for array, coefficient in zip(arrays, coefficients):
        size = len(array)
        if not size:
            continue
        ids = rng.integers(0, size, size=(REDRAWS, size))
        if coefficient:
            resample = np.ascontiguousarray(array[ids], dtype=np.float64)
            points += coefficient * np.mean(resample, axis=-1, dtype=np.float64)
            variances += coefficient**2 * np.var(resample, axis=-1, dtype=np.float64, ddof=1) / size
    standard_errors = np.sqrt(variances)
    ok = np.isfinite(standard_errors) & (standard_errors != 0)
    discarded = REDRAWS - int(np.count_nonzero(ok))
    result["discarded"] = discarded
    if discarded * 100 > REDRAWS:
        return dict(result, reason="degenerate_redraws")
    t = (points[ok] - point) / standard_errors[ok]
    if not np.isfinite(t).all():
        raise ValueError("nonfinite retained studentized values")
    qlow, qhigh = np.quantile(t, (0.025, 0.975), method="linear")
    lower, upper = point - qhigh * se, point - qlow * se
    if not np.isfinite(lower) or not np.isfinite(upper) or lower > upper:
        raise ValueError("invalid studentized endpoints")
    return dict(result, lower=float(lower), upper=float(upper), usable=True)


def daily_tables(left, right, roster, metric):
    """Pair only the common valid windows, then weight recordings and days equally."""
    recordings = defaultdict(list)
    recording_days = {}
    for window in sorted(left.keys() & right.keys(), key=lambda key: key.encode("utf-8")):
        x, y = left[window], right[window]
        key = (x["recording"], x["vehicle_day"])
        if (y["recording"], y["vehicle_day"]) != key or key[1] not in roster:
            raise ValueError("paired window identity changed")
        if key[0] in recording_days and recording_days[key[0]] != key[1]:
            raise ValueError("recording mapped to multiple days")
        recording_days[key[0]] = key[1]
        if x[metric] is not None and y[metric] is not None:
            delta = np.float64(x[metric]) - np.float64(y[metric])
            if not np.isfinite(delta):
                raise ValueError("nonfinite paired difference")
            recordings[key].append(delta)
    days = defaultdict(list)
    for (_, day), values in sorted(recordings.items()):
        days[day].append(np.mean(values, dtype=np.float64))
    signed = {block: {} for block in BLOCKS}
    counts = {block: dict(windows=0, recordings=0, valid_days=0,
                          assigned_days=sum(source == block for source in roster.values())) for block in BLOCKS}
    for day, values in days.items():
        block = roster[day]
        mean = np.mean(values, dtype=np.float64)
        signed[block][day] = float(-mean if block == "Y" else mean)
        counts[block]["valid_days"] += 1
        counts[block]["recordings"] += len(values)
    for (_, day), values in recordings.items():
        counts[roster[day]]["windows"] += len(values)
    return tuple(signed[block] for block in BLOCKS), counts


def decide(f3_pass, scoring_ready, interval, *, integrity_ok=True, sealed=True):
    """Return the registered T3 branch for storage inside the sealed receipt."""
    base = dict(append=False, half_width=None, comparison=None)
    if not integrity_ok or not sealed:
        return dict(base, branch="integrity_stop")
    if not all(f3_pass):
        return dict(base, branch="f3_not_eligible")
    if not scoring_ready:
        return dict(base, branch="scoring_not_ready")
    if not interval["usable"]:
        return dict(base, branch="precision_undetermined")
    width = (interval["upper"] - interval["lower"]) / 2
    if not math.isfinite(width) or width < 0:
        raise ValueError("invalid half-width")
    comparison = ">" if width > DELTA_MM else ("=" if width == DELTA_MM else "<")
    return dict(base, branch="append" if width > DELTA_MM else "precision_met",
                append=width > DELTA_MM, half_width=width, comparison=comparison)
CL770_BOUND_PY
printf '%s  %s\n' acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268 "$code/d5.py" | sha256sum -c -
cat > "$code/metrics.py" <<'CL770_BOUND_PY'
"""CL770 window extraction and exact support checks. Operate inside the seal."""
import csv
import itertools
import math


K = 14
S0, DEL, REP = 0, 1, 2
TOL = 1e-9
T6_TOL = 1e-6


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def finite(raw):
    value = float(raw)
    require(math.isfinite(value), "nonfinite metric")
    return value


def equal(left, right):
    return abs(left - right) <= TOL


def t6_equal(left, right):
    return abs(left - right) <= T6_TOL


def extract_window(window, actions, meta):
    wid = window["window_id"]
    day, recording = meta["vehicle_day"], meta["recording_id"]
    require((window["vehicle_day"], window["recording_id"]) == (day, recording), "window identity differs")
    count = int(window["N_w"])
    require(count == int(meta["N_w"]) and count >= 0, "window N_w differs")
    values = {"vehicle_day": day, "recording": recording, "J": None, "H": None, "Hdel": None}
    require(window["scorable"] in {"True", "False"}, "invalid scorable flag")
    if window["scorable"] == "False":
        require(not actions, "actions present for unscorable window")
        return values
    require(actions and int(actions[0]["a_type"]) == S0, "first action is not S0")
    baseline = finite(window["J_S0_mm"])
    require(equal(baseline, finite(actions[0]["J_top1_mm"])) and equal(finite(actions[0]["D_mm"]), 0.0), "S0 differs")
    slots = meta["slot_ids"]
    candidates = list(map(str, meta["cand_ids"]))
    require(len(candidates) == int(window["L_w"]) == max(count - K, 0) and len(set(candidates)) == len(candidates),
            "candidate support differs")
    occupied = min(count, K)
    expected = [(DEL, slot, "") for slot in range(1, occupied + 1)]
    expected.extend((REP, slot, candidate) for slot in range(1, occupied + 1) for candidate in candidates)
    require(len(actions) == len(expected) + 1, "action count differs")
    removals = {}
    exchanges = []
    for action, key in zip(actions[1:], expected):
        kind, slot, candidate = key
        require((int(action["a_type"]), int(action["o_slot"]), action["i_id"]) == key and
                action["window_id"] == wid and action["o_id"] == str(slots[slot]), "action identity differs")
        observed = finite(action["D_mm"])
        require(t6_equal(observed, baseline - finite(action["J_top1_mm"])) and
                t6_equal(observed, finite(action["R_geom_mm"]) + finite(action["R_switch_mm"])), "T6 identity differs")
        if kind == DEL:
            require(equal(observed, finite(action["G_del_mm"])), "deletion identity differs")
            removals[slot] = observed
        else:
            require(equal(finite(action["G_del_mm"]), removals[slot]) and
                    t6_equal(observed, removals[slot] + finite(action["G_fill_mm"])) and
                    t6_equal(finite(action["T6_residual_mm"]), 0.0), "replacement T6 identity differs")
            exchanges.append(observed)
    h = max([0.0, *exchanges])
    hdel = max([0.0, *removals.values()]) if count > K else 0.0
    require(equal(h, finite(window["H_w_mm"])) and t6_equal(finite(window["T6_max_abs_mm"]), 0.0), "window summary differs")
    if count <= K:
        require(h == hdel == 0, "structural zero differs")
    return dict(values, J=baseline, H=h, Hdel=hdel)


def same_arm_extract(windows_path, actions_path, metadata):
    """Return only the sealed per-window quantities after validating window/action keys."""
    values = {}
    prior = None
    with windows_path.open(encoding="utf-8", newline="") as windows, actions_path.open(encoding="utf-8", newline="") as actions:
        groups = itertools.groupby(csv.DictReader(actions), key=lambda row: row["window_id"])
        action_wid, block = next(groups, (None, ()))
        for window in csv.DictReader(windows):
            wid = window["window_id"]
            require(prior is None or prior.encode("utf-8") < wid.encode("utf-8"), "window order or uniqueness differs")
            prior = wid
            selected = []
            if wid == action_wid:
                selected = list(block)
                action_wid, block = next(groups, (None, ()))
            values[wid] = extract_window(window, selected, metadata[wid])
        require(action_wid is None and set(values) == set(metadata), "unmatched window/action coverage")
    return values


def compare_reference(observed, reference, eligible):
    """Reference J/H/Hdel per window from the previously registered CL173 ordering."""
    require(observed.keys() == reference.keys(), "reference window coverage differs")
    report = {name: {"equal_count": 0, "max_abs_diff_mm": 0.0} for name in ("J", "H", "Hdel")}
    for wid, actual in observed.items():
        expected = reference[wid]
        if not eligible[wid]:
            require(actual["H"] == actual["Hdel"] == expected["H"] == expected["Hdel"] == 0.0,
                    "reference structural zero differs")
        for name, stat in report.items():
            delta = abs(finite(actual[name]) - finite(expected[name]))
            stat["equal_count"] += int(delta <= TOL)
            stat["max_abs_diff_mm"] = max(stat["max_abs_diff_mm"], delta)
    return report
CL770_BOUND_PY
printf '%s  %s\n' 98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4 "$code/metrics.py" | sha256sum -c -
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONPATH="$code:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES= PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$code" XDG_CACHE_HOME="$code" MPLCONFIGDIR="$code/mpl"
cd "$code"
nohup setsid bash -c 'nice -n 19 "$1" -B -m b7_flow; rc=$?; printf "%s\n" "$rc" > "$2/exit.rc"; exit "$rc"' cl770 "$py" "$code" < /dev/null > "$code/public.log" 2> "$code/supervisor.stderr" &
pid=$!
printf "%s\n" "$pid" > "$code/worker.pid"
printf "CL770_B7_LAUNCH %s %s %s\n" "$code" "$pid" "$(date -Iseconds)"
