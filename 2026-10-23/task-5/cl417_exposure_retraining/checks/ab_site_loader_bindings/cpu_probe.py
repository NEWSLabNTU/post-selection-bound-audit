"""Point-named CPU-only probe. It executes only the cache-read methods and data helper functions."""
import ast
import base64
import functools
import hashlib
import io
import json
import os
import pickle
import re
import sys
from pathlib import Path
from types import SimpleNamespace

PACK = Path(__file__).resolve().parent
T5 = PACK.parents[2]
DEP = PACK / "offline_deps/runtime"
REVISED = "cl417_exposure_retraining/entry_rev11_cl612_r3/src/"
DATASET = "cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/"
CANDIDATE = (
    "cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/"
    "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh"
)
INPUT_PINS = {
    "start_241.sh": (CANDIDATE, "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b"),
    "autobot_dataset.py": (DATASET + "autobot_dataset.py", "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41"),
    "base_dataset.py": (DATASET + "base_dataset.py", "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"),
    "common_utils.py": (DATASET + "common_utils.py", "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a"),
    "entry_samples.py": (REVISED + "entry_samples.py", "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd"),
    "entry_determinism.py": (REVISED + "entry_determinism.py", "62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e"),
    "entry_config.py": (REVISED + "entry_config.py", "b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d"),
    "train_entry.py": (REVISED + "train_entry.py", "c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25"),
    "entry_launcher.py": (REVISED + "entry_launcher.py", "efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884"),
    "entry_stop.py": (REVISED + "entry_stop.py", "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9"),
    "job_formal_local.py": ("cl417_exposure_retraining/launch/job_formal_local.py",
                            "a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533"),
}
CACHE_METHODS = {"__init__", "load_data", "get_data_list", "__len__", "_get_file",
                 "__getitem__", "collate_fn", "close_files"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def digest_file(path):
    return sha(Path(path).read_bytes())


def canonical(obj):
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode()


def equal(field, observed, expected):
    print(json.dumps({"field": field, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(f"unexpected {field}")


def write_new(path, data):
    with path.open("xb") as f:
        f.write(data)


def load_sources():
    result = {}
    for name, (relative, want) in INPUT_PINS.items():
        path = T5 / relative
        if path.resolve(strict=True) != path:
            raise ValueError(f"source resolves outside its bound identity: {path}")
        raw = path.read_bytes()
        equal(f"source SHA {name}", sha(raw), want)
        result[name] = raw
    return result


def extract_contract(sources, config):
    start = sources["start_241.sh"]
    encoded = re.search(rb"(?ms)job/job_payload\.json\" <<'B64_EOF'\r?\n(.*?)^B64_EOF", start)
    payload_raw = base64.b64decode(b"".join(encoded[1].split()), validate=True)
    equal("embedded payload SHA", sha(payload_raw), "0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4")
    payload = json.loads(payload_raw)
    values = payload["common"]
    for name in ("autobot_dataset.py", "base_dataset.py", "common_utils.py"):
        equal(f"candidate loader pin {name}", sha(sources[name]), values["bound_source_sha256"]["unitraj/datasets/" + name])
    for name in ("entry_samples.py", "entry_determinism.py", "entry_config.py", "train_entry.py",
                 "entry_launcher.py", "entry_stop.py", "job_formal_local.py"):
        match = re.search(rb"(?m)^([0-9a-f]{64})  " + re.escape(name.encode()) + rb"\r?$", start)
        equal(f"deployed program pin {name}", sha(sources[name]), match[1].decode())
    equal("candidate data settings", [payload["batch"], values["seed"], values["data_order_seed"],
                                     values["use_cache"], values["train_shuffle"], values["drop_last"]],
          [config["batch"], config["seed"], config["seed"], True, False, False])
    print(json.dumps({"formal_workers": values["load_num_workers"], "cpu_probe_workers": config["workers"],
                      "missing_exact_types_sha": values["bound_source_sha256"]["unitraj/datasets/types.py"],
                      "missing_exact_visualization_sha": values["bound_source_sha256"]["unitraj/utils/visualization.py"]}))


def code(source, name):
    return ast.parse(source, filename=name)


def exec_nodes(scope, nodes, name):
    exec(compile(ast.Module(body=nodes, type_ignores=[]), name, "exec"), scope)


def loader_parts(sources, h5py, np, torch):
    scope = dict(os=os, pickle=pickle, h5py=h5py, np=np, torch=torch,
                 Dataset=torch.utils.data.Dataset, lru_cache=functools.lru_cache)
    utils = code(sources["common_utils.py"], "common_utils.py")
    exec_nodes(scope, [n for n in utils.body if isinstance(n, ast.FunctionDef) and n.name == "is_ddp"], "common_utils.py")
    base = next(n for n in code(sources["base_dataset.py"], "base_dataset.py").body
                if isinstance(n, ast.ClassDef) and n.name == "BaseDataset")
    base.body = [n for n in base.body if isinstance(n, ast.FunctionDef) and n.name in CACHE_METHODS]
    equal("original cache methods selected", sorted(n.name for n in base.body), sorted(CACHE_METHODS))
    exec_nodes(scope, [base], "base_dataset.py")
    auto = next(n for n in code(sources["autobot_dataset.py"], "autobot_dataset.py").body
                if isinstance(n, ast.ClassDef) and n.name == "AutoBotDataset")
    exec_nodes(scope, [auto], "autobot_dataset.py")
    entry = code(sources["train_entry.py"], "train_entry.py")
    exec_nodes(scope, [n for n in entry.body if isinstance(n, ast.FunctionDef) and
                       n.name in {"per_device_batch", "build_loader"}], "train_entry.py")
    for name in ("entry_samples.py", "entry_determinism.py"):
        exec_nodes(scope, code(sources[name], name).body, name)
    return SimpleNamespace(**scope)


def create_fixture(root, h5py, np, spec, *, omit_key=False):
    root.mkdir(parents=True)
    rows = [f"lab-synthetic-{index:03}" for index in range(spec["examples"])]
    file = root / "0.h5"
    with h5py.File(file, "x") as h5:
        for index, name in enumerate(rows):
            group = h5.create_group(name)
            for key, (shape, datatype) in spec["schema_sample"].items():
                if omit_key and index == 0 and key == "center_objects_type":
                    continue
                if key == "scenario_id":
                    data = np.asarray(f"synthetic-{index:03}".encode(), dtype=datatype)
                else:
                    fill = index / 128 if key in ("obj_trajs", "center_gt_trajs") else int("mask" in key or key == "center_gt_final_valid_idx")
                    data = np.full(shape, fill, dtype=datatype)
                group.create_dataset(key, data=data)
    listing = {key: {"h5_path": file.as_posix()} for key in rows}
    write_new(root / "file_list.pkl", pickle.dumps(listing, protocol=4))
    return file, rows


def cache_dataset(parts, root, spec, np):
    values = {"train_data_path": ["synthetic/train/probe"], "cache_path": str(root.parent.parent),
              "max_data_num": [spec["examples"]], "starting_frame": [0],
              "use_cache": True, "store_data_in_memory": False}
    np.random.seed(spec["seed"])
    with parts.ShuffleTrace(np) as trace:
        result = parts.AutoBotDataset(config=values, is_validation=False)
    equal("original shuffle trace", parts.verify_shuffle_trace(trace.calls, [spec["examples"]]), [])
    equal("dataset count", len(result), spec["examples"])
    return result


def fixture_manifests(parts, folder, file, keys):
    artifact = digest_file(file)
    root = {"root_id": "lab-synthetic-cache", "artifact_sha256": artifact,
            "h5_dir": file.parent.as_posix(), "h_count": len(keys)}
    basis = folder / "synthetic_basis.json"
    write_new(basis, canonical({"origin": "pure synthetic", "scope": "CPU fixture only",
                               "approval": None, "artifact_sha256": artifact}))
    roots = [dict(root, h5_name="0.h5", file_list_sha256=digest_file(file.parent / "file_list.pkl"),
                  acceptance={"state": "ACCEPTED", "basis": {"path": basis.as_posix(), "sha256": digest_file(basis)}})]
    expected = [dict(root_id=root["root_id"], artifact_sha256=artifact, h5_name="0.h5", record_key=k) for k in keys]
    frozen = folder / "synthetic_membership.jsonl"
    frozen_roots = folder / "synthetic_frozen_roots.json"
    write_new(frozen, parts.manifest_bytes(expected))
    write_new(frozen_roots, canonical({"roots": roots, "scope": "CPU fixture only"}))
    bindings = {"frozen_h_manifest": {"path": frozen.as_posix(), "sha256": digest_file(frozen)},
                "frozen_root_record": {"path": frozen_roots.as_posix(), "sha256": digest_file(frozen_roots)},
                "production_authority": None}
    write_new(folder / "synthetic_bindings.json", canonical(bindings))
    return root, bindings


def first_batch(parts, torch, ds, spec):
    rt = SimpleNamespace(DataLoader=torch.utils.data.DataLoader, Subset=torch.utils.data.Subset)
    values = {"devices": 1, "train_batch_size": spec["batch"], "load_num_workers": spec["workers"],
              "train_shuffle": spec["train_shuffle"], "drop_last": spec["drop_last"]}
    generator = torch.Generator(device="cpu").manual_seed(spec["seed"])
    loader = parts.build_loader(rt, values, parts.IdentityTrackingDataset(ds), None, generator)
    return next(iter(loader))


def check_batch(parts, torch, ds, spec):
    batch = first_batch(parts, torch, ds, spec)
    equal("batch size and bound indices", [batch["batch_size"], batch["cl89_sample_indices"]],
          [spec["batch"], list(range(spec["batch"]))])
    for key, (shape, datatype) in spec["schema_sample"].items():
        tensor = batch["input_dict"][key]
        if key == "scenario_id":
            equal("decoded dataset IDs", tensor, [key.replace("lab-", "") for key in ds.data_loaded_keys])
            continue
        dtype = str(tensor.dtype).removeprefix("torch.")
        device = str(tensor.device) if torch.is_tensor(tensor) else "cpu"
        equal(f"{key} first batch", [list(tensor.shape), dtype, device], [[spec["batch"], *shape], datatype, "cpu"])
    equal("record values match shuffled group identities",
          batch["input_dict"]["obj_trajs"][:, 0, 0, 0].tolist(),
          [int(key.rsplit("-", 1)[-1]) / 128 for key in ds.data_loaded_keys])


def expect_exception(label, action, expected):
    try:
        action()
    except KeyError as exc:
        print(json.dumps({"case": label, "detail": str(exc)}, sort_keys=True), flush=True)
        observed = type(exc).__name__
    else:
        observed = None
    equal(label, observed, expected)


def main():
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    sys.path.insert(0, str(DEP))
    import h5py
    import numpy as np
    import torch
    equal("CPU-only torch build", torch.version.cuda, None)
    print(json.dumps({"python": sys.version, "h5py": h5py.__version__, "hdf5": h5py.version.hdf5_version,
                      "numpy": np.__version__, "torch": torch.__version__, "h5py_install": h5py.__file__}), flush=True)
    spec = json.loads((PACK / "cpu_cases.json").read_bytes())
    sources = load_sources()
    extract_contract(sources, spec)
    parts = loader_parts(sources, h5py, np, torch)
    folder = PACK / "fixtures"
    root_dir = folder / "positive/probe/train"
    file, keys = create_fixture(root_dir, h5py, np, spec)
    root, bindings = fixture_manifests(parts, folder, file, keys)
    ds = cache_dataset(parts, root_dir, spec, np)
    frozen = Path(bindings["frozen_h_manifest"]["path"])
    root_record = Path(bindings["frozen_root_record"]["path"])
    equal("fixture input pins", [digest_file(frozen), digest_file(root_record)],
          [bindings["frozen_h_manifest"]["sha256"], bindings["frozen_root_record"]["sha256"]])
    expected = parts.parse_manifest(frozen.read_bytes())
    roots = json.loads(root_record.read_bytes())["roots"]
    observed = parts.build_manifest(ds, [root])
    equal("original membership judge", parts.check_membership(observed, expected, [root]), [])
    equal("original H5/list/basis binding judge", parts.check_read_binding(ds, [root], roots, digest_file), [])
    check_batch(parts, torch, ds, spec)

    case = spec["negative_cases"]
    old_key = ds.data_loaded_keys[0]
    ds.data_loaded_keys[0] = "not-in-h5"
    ds.data_loaded["not-in-h5"] = ds.data_loaded[old_key]
    expect_exception("unknown_group", lambda: ds[0], case["unknown_group"])
    ds.data_loaded_keys[0] = old_key
    changes = [dict(expected[0], record_key="foreign-member"), *expected[1:]]
    problems = parts.check_membership(observed, changes, [root])
    equal("frozen_member_mismatch",
          "missing_and_extra" if any("missing" in x for x in problems) and any("extra" in x for x in problems) else problems,
          case["frozen_member_mismatch"])
    problems = parts.check_read_binding(ds, [root], [dict(roots[0], artifact_sha256="0" * 64)], digest_file)
    equal("frozen_h5_sha_mismatch", "byte_binding_refused" if any("bytes of " in x for x in problems) else problems,
          case["frozen_h5_sha_mismatch"])
    ds.close_files()
    ds._get_file.cache_clear()

    negative = folder / "missing_key/probe/train"
    create_fixture(negative, h5py, np, spec, omit_key=True)
    ds = cache_dataset(parts, negative, spec, np)
    expect_exception("missing_center_objects_type", lambda: first_batch(parts, torch, ds, spec),
                     case["missing_center_objects_type"])
    ds.close_files()
    ds._get_file.cache_clear()

    output = PACK / "shadow/sources"
    output.mkdir()
    for name, raw in sources.items():
        if name not in {"start_241.sh"}:
            write_new(output / name, raw)
            equal(f"shadow source {name}", digest_file(output / name), INPUT_PINS[name][1])
    print("CPU_CACHE_PROBE_RESULT cases=5 failed=0 scope=cache_methods_membership_and_first_batch")


if __name__ == "__main__":
    main()
