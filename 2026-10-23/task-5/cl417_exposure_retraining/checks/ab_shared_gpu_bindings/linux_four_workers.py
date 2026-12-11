"""Verify Linux cache import and four-worker iteration, never import the training module."""
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "ab_site_loader_bindings"
OLD_CPU_SHA = "14f05dd7730e410d5b1356b2331c73090b9649bef950649cfc530300f8ad4c2f"


def main():
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    assert sys.platform == "linux"
    sys.path.insert(0, str(ROOT / "linux_deps/runtime"))
    import h5py
    import numpy as np
    import torch
    path = OLD / "cpu_probe.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != OLD_CPU_SHA:
        raise ValueError("original CPU harness has changed")
    module_spec = importlib.util.spec_from_file_location("pinned_cache_probe", path)
    helper = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(helper)
    helper.equal("Linux PyTorch CUDA edition", torch.version.cuda, None)
    limits = json.loads((ROOT / "linux_four_cases.json").read_bytes())
    spec = json.loads((OLD / "cpu_cases.json").read_bytes())
    spec.update(examples=limits["examples"], batch=limits["batch_size"], workers=limits["worker_count"])
    sources = helper.load_sources()
    helper.extract_contract(sources, spec)
    parts = helper.loader_parts(sources, h5py, np, torch)
    pending = [name for name in limits["full_stack_required"] if importlib.util.find_spec(name) is None]
    print(json.dumps({"linux": sys.version, "torch": torch.__version__, "h5py": h5py.__version__,
                      "numpy": np.__version__, "full_import_dependencies_pending": pending}), flush=True)
    out = ROOT / "linux_case/fixtures"
    root = out / "positive/probe/train"
    file, keys = helper.create_fixture(root, h5py, np, spec)
    manifest_root, bindings = helper.fixture_manifests(parts, out, file, keys)
    dataset = helper.cache_dataset(parts, root, spec, np)
    virtual = (out / "in_memory_old_prefix").as_posix()
    actual = root.as_posix()
    for rec in dataset.data_loaded.values():
        rec["h5_path"] = virtual + "/0.h5"
    mapping = {"from_prefix": virtual, "to_prefix": actual}
    negative = SimpleNamespace(data_loaded={k: dict(v) for k, v in dataset.data_loaded.items()},
                               data_loaded_keys=list(dataset.data_loaded_keys))
    negative.data_loaded[negative.data_loaded_keys[0]]["h5_path"] = actual + "/0.h5"
    bad = parts.map_h5_paths(negative, [manifest_root], mapping)
    helper.equal("negative POSIX prefix disposition", any("not under the old prefix" in h for h in bad["problems"]), True)
    mapped = parts.map_h5_paths(dataset, [manifest_root], mapping)
    helper.equal("positive POSIX mapping", [mapped["problems"], mapped["old_prefix_left"], mapped["mapped_per_root"]],
                 [[], 0, {"lab-synthetic-cache": spec["examples"]}])
    observed = parts.build_manifest(dataset, [manifest_root])
    members = parts.parse_manifest(Path(bindings["frozen_h_manifest"]["path"]).read_bytes())
    frozen = json.loads(Path(bindings["frozen_root_record"]["path"]).read_bytes())["roots"]
    helper.equal("Linux original membership and SHA checks",
                 [parts.check_membership(observed, members, [manifest_root]),
                  parts.check_read_binding(dataset, [manifest_root], frozen, helper.digest_file)], [[], []])

    rt = SimpleNamespace(DataLoader=torch.utils.data.DataLoader, Subset=torch.utils.data.Subset)
    opts = {"devices": 1, "train_batch_size": spec["batch"], "load_num_workers": spec["workers"],
            "train_shuffle": spec["train_shuffle"], "drop_last": spec["drop_last"]}
    loader = parts.build_loader(rt, opts, parts.IdentityTrackingDataset(dataset), None,
                                torch.Generator(device="cpu").manual_seed(spec["seed"]))
    iterator = iter(loader)
    workers = iterator._workers
    count = limits["worker_count"]
    try:
        pids = [proc.pid for proc in workers if proc.is_alive()]
        helper.equal("distinct live worker count", len(set(pids)), count)
        scheduling = [iterator._task_info[idx][0] for idx in range(limits["expected_batches"])]
        helper.equal("four workers assigned distinct batches", scheduling, list(range(count)))
        seen = []
        for batch in iterator:
            indices = batch["cl89_sample_indices"]
            seen.extend(indices)
            helper.equal("CPU batch size and placement", [batch["batch_size"], str(batch["input_dict"]["obj_trajs"].device)],
                         [spec["batch"], "cpu"])
            helper.equal("H5 values in dataset index order", batch["input_dict"]["obj_trajs"][:, 0, 0, 0].tolist(),
                         [int(dataset.data_loaded_keys[i].rsplit("-", 1)[-1]) / 128 for i in indices])
        helper.equal("exposure coverage", seen, list(range(spec["examples"])))
    finally:
        iterator._shutdown_workers()
        dataset.close_files()
        dataset._get_file.cache_clear()
    helper.equal("this probe's workers exited", [worker.is_alive() for worker in workers], [False] * count)
    print(json.dumps({"worker_pids": pids, "full_import_dependencies_pending": pending}), flush=True)
    print("LINUX_CACHE_RESULT workers=4 batches=4 records=512 exited=4 full_import=unverified", flush=True)


if __name__ == "__main__":
    main()
