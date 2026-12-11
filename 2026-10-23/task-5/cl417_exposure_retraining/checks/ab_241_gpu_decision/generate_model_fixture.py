"""Generate a local unsigned AutoBot-shaped fixture without loading the model or dataset."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "ab_shared_gpu_bindings"
CPU = HERE.parent / "ab_241_native_cpu_retest_r2"
DEPS = HERE.parent / "ab_site_loader_bindings" / "offline_deps/runtime"
OUT = HERE / "unsigned_model_fixture"
PINS = {
    CPU / "input_241_cpu_effective.json": "266b3d00bec33c39d01be34d3dcb1fb458fd3507d8af3e875bccb9d614b6d9c1",
    HERE / "records/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
    HERE / "records/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
    SHARED / "recovered/unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
    SHARED / "recovered/unitraj/configs/method/autobot.yaml": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82",
    HERE.parents[2] / "cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py":
        "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
}


def sha(path):
    amp = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            amp.update(chunk)
    return amp.hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode() + b"\n"


def write_new(path, data):
    with path.open("xb") as stream:
        stream.write(data)


def check(field, observed, expected):
    print(json.dumps({"field": field, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(field)


def records(np, index, history, future, agents, roads, points):
    angle_features = history + 12
    agent_values = np.zeros((agents, history, history + 18), dtype="float32")
    agent_values[:2, :, 0] = np.arange(-history + 1, 1, dtype="float32") * .125
    agent_values[1, :, 1] = 3 + index / 256
    agent_values[:2, :, 6] = 1
    agent_values[0, :, 9:11] = 1
    agent_values[:2, :, 11:11 + history] = np.eye(history, dtype="float32")
    agent_values[:2, :, 11 + history] = np.arange(-history + 1, 1, dtype="float32") * .1
    agent_values[:2, :, angle_features + 1] = 1
    agent_values[:2, :, angle_features + 2] = 1.25
    past_mask = np.zeros((agents, history), dtype=bool)
    past_mask[:2] = True
    map_values = np.zeros((roads, points, 29), dtype="float32")
    map_values[0, :, 0] = np.arange(points, dtype="float32") * 2
    map_values[0, :, 3] = 1
    map_values[0, :, 6] = np.maximum(0, map_values[0, :, 0] - 2)
    map_values[0, :, 10] = 1
    map_mask = np.zeros((roads, points), dtype=bool)
    map_mask[0] = True
    target = np.zeros((future, 4), dtype="float32")
    target[:, 0] = np.arange(1, future + 1, dtype="float32") * .125
    target[:, 1] = np.arange(1, future + 1, dtype="float32") * (index / 65536)
    target[:, 2] = 1.25
    target[:, 3] = index / 6553.6
    return {
        "obj_trajs": agent_values, "obj_trajs_mask": past_mask,
        "track_index_to_predict": np.asarray(0, dtype="int64"),
        "map_polylines": map_values, "map_polylines_mask": map_mask,
        "center_gt_trajs": target, "center_gt_trajs_mask": np.ones(future, dtype=bool),
        "center_gt_final_valid_idx": np.asarray(future - 1, dtype="float32"),
        "center_objects_type": np.asarray(1, dtype="int64"),
        "scenario_id": np.asarray(f"ab-synthetic-{index:04d}", dtype="S24"),
        "dataset_name": np.asarray("cl417-ab-pure-synthetic", dtype="S32"),
    }


def gen():
    for path, expected in PINS.items():
        check(path.name + " source pin", sha(path), expected)
    sys.path.insert(0, str(DEPS))
    import h5py
    import numpy as np
    print(json.dumps({"writer_versions": {"h5py": h5py.__version__, "numpy": np.__version__},
                      "h5py_source": h5py.__file__, "numpy_source": np.__file__}), flush=True)
    effective = json.loads((CPU / "input_241_cpu_effective.json").read_bytes())
    fixture = effective["fixture"]
    check("accepted fixture count, batch, workers, seed", [fixture[k] for k in ("examples", "batch", "workers", "seed")],
          [512, 128, 4, 20261007])
    OUT.mkdir()
    h5 = OUT / "0.h5"
    keys = [f"cl417-ab-synthetic-{index:04d}" for index in range(fixture["examples"])]
    shape = (21, 60, 15, 256, 20)
    first = records(np, 0, *shape)
    schema = {key: [list(value.shape), str(value.dtype)] for key, value in first.items()}
    with h5py.File(h5, "x") as handle:
        for index, name in enumerate(keys):
            group = handle.create_group(name)
            for key, array in records(np, index, *shape).items():
                group.create_dataset(key, data=array, compression="gzip" if array.ndim > 1 else None,
                                     compression_opts=1 if array.ndim > 1 else None)
    with h5py.File(h5, "r") as handle:
        check("ordered H5 records", list(handle.keys()) == keys, True)
        for index, key in enumerate(keys):
            group = handle[key]
            check_schema = {name: [list(ds.shape), str(ds.dtype)] for name, ds in group.items()}
            if check_schema != schema:
                raise ValueError(f"schema mismatch for synthetic record {key}")
            for name, expected in records(np, index, *shape).items():
                if not np.array_equal(group[name][()], expected):
                    raise ValueError(f"unexpected synthetic bytes: {key}/{name}")
    check("pure H5 serialization records", len(keys), 512)
    path_free_index = OUT / "record_keys.json"
    write_new(path_free_index, canonical(keys))
    h5_sha = sha(h5)
    members = OUT / "unsigned_membership.jsonl"
    root_id = "cl417-ab-pure-synthetic"
    write_new(members, b"".join(canonical({"root_id": root_id, "artifact_sha256": h5_sha,
                                           "h5_name": h5.name, "record_key": key}) for key in keys))
    record = {"scope": "unsigned local H5 serialization only", "root_id": root_id, "schema_per_sample": schema,
              "source_pins": {path.name: pin for path, pin in PINS.items()},
              "examples": len(keys), "batch": fixture["batch"], "workers": fixture["workers"],
              "loader_seed": fixture["seed"], "train_shuffle": fixture["train_shuffle"], "drop_last": fixture["drop_last"],
              "artifacts": {path.name: {"bytes": path.stat().st_size, "sha256": sha(path)}
                            for path in (h5, path_free_index, members)}}
    write_new(OUT / "fixture_manifest.json", canonical(record))
    print(json.dumps(record, sort_keys=True), flush=True)


if __name__ == "__main__":
    gen()
