nvidia-smi --query-gpu=index,pci.bus_id,uuid,utilization.gpu,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 600s nice -n 19 env CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'CL770_A4'
from datetime import datetime, timedelta, timezone
from itertools import zip_longest
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import pickle
import subprocess

import numpy as np

ROOT = Path("/home/thsxw/cl417_exposure")
URI = Path("/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch")
SOURCES = {
    "M_X": ("mx_r3", "cl417-mx-s20261007-v3", "a93dde243a8a4fddbdc3ff9f5bb9387b",
            "2d2390111e51a1c156f5025b61071c89cef3748d1fa55e7c54b6b66e8adea9cd",
            "db89a81c1150a1dcfba4894dd2e9089b0312ca3a5faeae90fda3b9ad1bc1edb9", 529498),
    "M_Y": ("my_r3", "cl417-my-s20261007-v3", "7c6db4d36cb24edea677b09ab14d1b18",
            "13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b",
            "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9", 526206),
}
CODE_SHA = "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
GPU_UUID = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
TAIPEI = timezone(timedelta(hours=8))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pinned(path, digest, limit):
    require(path.resolve(strict=True) == path, f"noncanonical path: {path.name}")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit and hashlib.sha256(data).hexdigest() == digest,
            f"input digest or byte bound: {path.name}")
    return data


def numpy_state_sha():
    name, keys, pos, has_gauss, cached = np.random.get_state()
    state = repr((name, int(pos), int(has_gauss), float(cached).hex())).encode()
    return hashlib.sha256(state + keys.tobytes()).hexdigest()


def identity_row(root, key, source):
    return {"root_id": root["root_id"], "artifact_sha256": root["artifact_sha256"],
            "h5_name": PurePosixPath(source["h5_path"]).name, "record_key": key}


def row_bytes(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode() + b"\n"


def expected_dataset(values, frozen_roots, trace, initial_state):
    # Source: bound base_dataset.py 46–53, 98–108 and 520–533. All
    # identities start from enrolled file lists in root/dict insertion order.
    np.random.seed(values["data_order_seed"])
    require(numpy_state_sha() == initial_state, "initial NumPy state differs from measured shuffle trace")
    output = {}
    for i, root in enumerate(values["train_roots"]):
        path = Path(root["h5_dir"]) / "file_list.pkl"
        frozen = frozen_roots[root["root_id"]]
        require(frozen["artifact_sha256"] == root["artifact_sha256"], f"root identity differs at {i}")
        raw = pinned(path, frozen["file_list_sha256"], 64 * 1024**2)
        table = pickle.loads(raw)
        require(isinstance(table, dict), f"invalid list type at root {i}")
        items = list(table.items())
        before = numpy_state_sha()
        np.random.shuffle(items)
        measured = trace[i]
        require((len(items), before, numpy_state_sha()) ==
                (measured["length"], measured["state_before"], measured["state_after"]),
                f"shuffle trace differs at root {i}")
        chosen = items[:root["max_data_num"]]
        require(len(chosen) == root["h_count"], f"size differs at root {i}")
        for key, source in chosen:
            require(key not in output and PurePosixPath(source["h5_path"]).name == "0.h5",
                    f"duplicate key or wrong H5 identity at root {i}")
            output[key] = identity_row(root, key, source)
    return output


def check_batches(raw_rows, count, batch_size, epochs):
    batches = math.ceil(count / batch_size)
    digest = hashlib.sha256()
    steps = samples = 0
    ranges = [list(range(offset, min(offset + batch_size, count))) for offset in range(0, count, batch_size)]
    for step, raw in enumerate(raw_rows):
        require(step < batches * epochs and raw.endswith(b"\n"), "extra or partial exposure row")
        row = json.loads(raw)
        epoch, batch = divmod(step, batches)
        actual = row["indices"]
        require((row["epoch"], row["batch_idx"], row["rank"], row["global_step"]) == (epoch + 1, batch, 0, step),
                f"exposure placement differs at line {step + 1}")
        require(actual == ranges[batch], f"exposure sample order differs at line {step + 1}")
        steps += 1
        samples += len(actual)
        digest.update(raw)
    require(steps == batches * epochs and samples == count * epochs, "exposure coverage incomplete")
    return steps, samples, digest.hexdigest()


def inspect(arm, item):
    arm_rel, identity, native, record_sha, membership_sha, count = item
    run = ROOT / arm_rel / "runtime" / identity / "runs" / native
    record = json.loads(pinned(run / "run_record.json", record_sha, 1024 * 1024))
    values = record["values"]
    require(record["run_identity"] == identity and record["packages"]["numpy"] == np.__version__,
            f"{arm}: runtime/config identity differs")
    require((values["devices"], values["train_batch_size"], values["train_shuffle"], values["drop_last"],
             values["max_epochs"], values["accumulate_grad_batches"], values["use_cache"]) ==
            ([0], 128, False, False, 100, 1, True), f"{arm}: registered loader contract differs")
    require(values["data_order_seed"] == 20261007 and values["seed"] == 20261007, f"{arm}: unexpected seed")
    require(record["source_sha256"]["unitraj/datasets/base_dataset.py"] == CODE_SHA,
            f"{arm}: source record changed")
    frozen = values["frozen_h_manifest"]
    require(frozen["sha256"] == membership_sha, f"{arm}: frozen manifest binding differs")
    membership_data = pinned(Path(frozen["path"]), membership_sha, 256 * 1024**2)
    membership = {row_bytes(json.loads(line)) for line in membership_data.splitlines()}
    require(len(membership) == count, f"{arm}: membership count differs")
    del membership_data
    frozen_root_record = values["frozen_root_record"]
    details = json.loads(pinned(Path(frozen_root_record["path"]), frozen_root_record["sha256"], 4 * 1024**2))
    frozen_roots = {row["root_id"]: row for row in details["roots"]}
    with (run / "run_events.jsonl").open("rb") as stream:
        trace, = [row for line in stream if (row := json.loads(line)).get("kind") == "shuffle_trace"]
    require(not trace["problems"] and len(trace["calls"]) == len(values["train_roots"]),
            f"{arm}: unexpected measured shuffle trace")
    expected = expected_dataset(values, frozen_roots, trace["calls"], trace["numpy_state_before_build"])
    require(len(expected) == count, f"{arm}: expected sample count differs")
    expected_sha = hashlib.sha256()
    observed_sha = hashlib.sha256()
    with (run / "sample_manifest.jsonl").open("rb") as stream:
        for i, (item, raw) in enumerate(zip_longest(expected.values(), stream), 1):
            require(item is not None and raw is not None and raw.endswith(b"\n"),
                    f"{arm}: observed sample manifest length differs at index {i}")
            expected_row = row_bytes(item)
            require(expected_row in membership, f"{arm}: outside frozen manifest at index {i}")
            require(row_bytes(json.loads(raw)) == expected_row, f"{arm}: dataset order differs at index {i}")
            expected_sha.update(expected_row)
            observed_sha.update(raw)
    del expected, membership
    with (run / "exposure_rank0.jsonl").open("rb") as stream:
        steps, samples, exposure_sha = check_batches(stream, count, 128, 100)
    print("A4_RESULT " + json.dumps({"arm": arm, "native_run_id": native, "step_rows": steps,
          "sample_occurrences": samples, "observed_manifest_sha256": observed_sha.hexdigest(),
          "expected_manifest_sha256": expected_sha.hexdigest(), "frozen_manifest_sha256": membership_sha,
          "exposure_sha256": exposure_sha, "epochs": 100, "samples_per_epoch": count,
          "numpy_version": np.__version__, "at": datetime.now(TAIPEI).isoformat(timespec="seconds")}, sort_keys=True),
          flush=True)


pinned(URI / "unitraj/datasets/base_dataset.py", CODE_SHA, 512 * 1024)
for arm_name, arm_source in SOURCES.items():
    inspect(arm_name, arm_source)
apps = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid",
                               "--format=csv,noheader,nounits"], text=True)
owners = {"own": 0, "other": 0, "unknown": 0}
for line in apps.splitlines():
    gpu, pid = [x.strip() for x in line.split(",", 1)]
    if gpu != GPU_UUID:
        continue
    try:
        uid = (Path("/proc") / str(int(pid))).stat().st_uid
    except OSError:
        owners["unknown"] += 1
    else:
        owners["own" if uid == os.getuid() else "other"] += 1
print("GPU1_AT_A4_END " + json.dumps(owners, sort_keys=True), flush=True)
CL770_A4
