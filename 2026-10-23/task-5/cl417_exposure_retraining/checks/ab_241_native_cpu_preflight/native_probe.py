"""Run only source-bound imports and the synthetic cached-dataset CPU path."""
import importlib
import importlib.machinery
import importlib.metadata
import importlib.util
import json
import os
import pickle
import site
import socket
import sys
import sysconfig
import traceback
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parent


def emit(name, **values):
    print(json.dumps({"stage": name, **values}, sort_keys=True, default=str), flush=True)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def helpers():
    site_code = local_module("entry_site")
    site_code.os = os
    import hashlib
    site_code.hashlib = hashlib
    env_code = local_module("entry_environment")
    env_code.os = os
    route = local_module("entry_route")
    route.os, route.sys, route.importlib = os, sys, importlib
    route.entry_env, route.sha256_file = env_code, site_code.sha256_file
    route.entry_lr_adapter = local_module("entry_lr_adapter")
    samples = local_module("entry_samples")
    determinism = local_module("entry_determinism")
    fixture = local_module("fixture_recipe")
    fixture.hashlib, fixture.json, fixture.pickle, fixture.Path = hashlib, json, pickle, Path
    return site_code, route, samples, determinism, fixture


def require_local_write(path):
    if not isinstance(path, (str, bytes, os.PathLike)):
        return
    real = Path(os.fsdecode(path)).resolve()
    if real != Path("/dev/null") and real != ROOT and ROOT not in real.parents:
        raise PermissionError(f"CPU probe rejected external write: {real}")


def audit(event, args):
    if event == "open":
        path, mode, flags = args
        if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND):
            require_local_write(path)
    elif event in {"os.mkdir", "os.remove", "os.rmdir", "os.chmod", "os.chown", "os.truncate", "os.utime"}:
        require_local_write(args[0])
    elif event in {"os.rename", "os.link", "os.symlink"}:
        require_local_write(args[0])
        require_local_write(args[1])
    elif event == "socket.__new__" and args[1] != socket.AF_UNIX:
        raise PermissionError("CPU probe permits local AF_UNIX sockets only")
    elif event in {"socket.bind", "socket.connect"}:
        require_local_write(args[1])


def report_module(name, distribution, sha):
    try:
        module = importlib.import_module(name)
        path = getattr(module, "__file__", None)
        version = getattr(module, "__version__", None)
        metadata_version = None
        if distribution is not None:
            try:
                metadata_version = importlib.metadata.version(distribution)
            except importlib.metadata.PackageNotFoundError:
                pass
        emit("import", module=name, ok=True, path=path, real_path=os.path.realpath(path) if path else None,
             sha256=sha(path) if path else None, version=version, metadata_version=metadata_version,
             mapping=getattr(module, "MAPPING", None))
        return True
    except Exception as exc:
        emit("import", module=name, ok=False, error=repr(exc))
        traceback.print_exc()
        return False


def check_sources(values, route):
    bound_root = Path(values["unitraj_root"])
    require(bound_root == bound_root.resolve(strict=True), "canonical UniTraj root")
    files = {}
    for relative, expected in sorted(values["bound_source_sha256"].items()):
        path = bound_root / relative
        require(bound_root in path.resolve(strict=True).parents, f"external source: {relative}")
        actual = route.sha256_file(path)
        require(actual == expected, f"mismatched source: {relative}")
        files[relative] = actual
    route.check_route_sources(values)
    emit("bound_sources", root=bound_root, files=files)


def runtime(values, route):
    try:
        result = route.load_runtime(values)
        route.check_bound_sources(values)
        emit("candidate_runtime", ok=True, route=result.route_record)
        return result, True
    except Exception as exc:
        emit("candidate_runtime", ok=False, error=repr(exc))
        traceback.print_exc()
    # Keep the independent real dataset check available when unrelated model or callback imports fail.
    route.install_route_packages(values["unitraj_root"])
    real_dataset = importlib.import_module("unitraj.datasets.autobot_dataset").AutoBotDataset
    loaded = route.check_route_modules(values["unitraj_root"], values["bound_source_sha256"])
    emit("dataset_only_route", dataset=real_dataset.__module__, sources=loaded)
    torch = importlib.import_module("torch")
    return SimpleNamespace(
        torch=torch, np=importlib.import_module("numpy"), DataLoader=torch.utils.data.DataLoader,
        Subset=torch.utils.data.Subset, OmegaConf=importlib.import_module("omegaconf").OmegaConf,
        build_dataset=lambda cfg: real_dataset(config=cfg, is_validation=False),
    ), False


def exercise_workers(rt, route, samples, determinism, fixture, spec):
    h5py = importlib.import_module("h5py")
    np, torch = rt.np, rt.torch
    require(not torch.cuda.is_initialized(), "unexpected initialized CUDA before dataset")
    out = ROOT / "fixtures"
    cache = out / "positive" / "probe" / "train"
    h5, keys = fixture.create_fixture(cache, h5py, np, spec)
    root, bindings = fixture.fixture_manifests(samples, out, h5, keys)
    frozen_path = Path(bindings["frozen_h_manifest"]["path"])
    roots_path = Path(bindings["frozen_root_record"]["path"])
    for binding in bindings.values():
        if binding:
            require(fixture.digest_file(binding["path"]) == binding["sha256"], "synthetic manifest integrity")
    members = samples.parse_manifest(frozen_path.read_bytes())
    frozen = json.loads(roots_path.read_bytes())["roots"]
    cfg = rt.OmegaConf.create({
        "method": {"model_name": "autobot"}, "train_data_path": ["synthetic/train/probe"],
        "cache_path": str(cache.parent.parent), "max_data_num": [spec["examples"]], "starting_frame": [0],
        "use_cache": True, "store_data_in_memory": False,
    })
    np.random.seed(spec["seed"])
    with determinism.ShuffleTrace(np) as trace:
        dataset = rt.build_dataset(cfg)
    fixture.equal("real cache shuffle trace", determinism.verify_shuffle_trace(trace.calls, [spec["examples"]]), [])
    fixture.equal("real dataset size", len(dataset), spec["examples"])
    emit("shuffle_trace", calls=trace.calls)
    old = (out / "in_memory_old_prefix").as_posix()
    for row in dataset.data_loaded.values():
        row["h5_path"] = old + "/0.h5"
    mapped = samples.map_h5_paths(dataset, [root], {"from_prefix": old, "to_prefix": cache.as_posix()})
    fixture.equal("positive POSIX mapping", [mapped["problems"], mapped["old_prefix_left"], mapped["mapped_per_root"]],
                  [[], 0, {"lab-synthetic-cache": spec["examples"]}])
    manifest = samples.build_manifest(dataset, [root])
    fixture.equal("real loader membership and read binding",
                  [samples.check_membership(manifest, members, [root]),
                   samples.check_read_binding(dataset, [root], frozen, fixture.digest_file)], [[], []])
    emit("synthetic_frozen", h5_sha256=fixture.digest_file(h5),
         file_list_sha256=fixture.digest_file(cache / "file_list.pkl"), bindings=bindings)
    options = {"devices": 1, "train_batch_size": spec["batch"], "load_num_workers": spec["workers"],
               "train_shuffle": spec["train_shuffle"], "drop_last": spec["drop_last"]}
    loader = route.build_loader(rt, options, samples.IdentityTrackingDataset(dataset), None,
                                torch.Generator(device="cpu").manual_seed(spec["seed"]))
    iterator = iter(loader)
    workers = iterator._workers
    coverage = []
    try:
        pids = [worker.pid for worker in workers if worker.is_alive()]
        fixture.equal("distinct live workers", len(set(pids)), 4)
        allocation = [iterator._task_info[idx][0] for idx in range(4)]
        fixture.equal("each live worker assigned one of the first four batches", allocation, list(range(4)))
        for number, batch in enumerate(iterator):
            indices = batch["cl89_sample_indices"]
            coverage.extend(indices)
            trajectories = batch["input_dict"]["obj_trajs"]
            fixture.equal("first batch size and placement", [batch["batch_size"], str(trajectories.device)],
                          [spec["batch"], "cpu"])
            expected = [int(dataset.data_loaded_keys[idx].rsplit("-", 1)[-1]) / 128 for idx in indices]
            require(trajectories[:, 0, 0, 0].tolist() == expected, "H5 content and returned identities")
            emit("batch", index=number, worker=allocation[number], count=len(indices), exact_h5_values=True,
                 start=indices[0], end=indices[-1])
        require(coverage == list(range(spec["examples"])), "ordered coverage")
    finally:
        iterator._shutdown_workers()
        dataset.close_files()
        dataset._get_file.cache_clear()
        emit("worker_exit", processes=[{"pid": w.pid, "alive": w.is_alive(), "exit_code": w.exitcode} for w in workers])
    require(all(not w.is_alive() and w.exitcode == 0 for w in workers), "worker exit")
    require(not torch.cuda.is_initialized(), "unexpected initialized CUDA after dataset")
    emit("four_worker_result", ok=True, cuda_initialized=False, rows=len(coverage), batches=len(coverage) // spec["batch"])


def main():
    require(os.getuid() == 1000090 and os.getenv("CUDA_VISIBLE_DEVICES") == "", "account and CUDA visibility")
    require(sys.flags.no_site and sys.dont_write_bytecode, "pre-site start and read-only bytecode")
    require(Path.cwd() == ROOT, "probe directory")
    sys.addaudithook(audit)
    status = (ROOT / "input.json").read_bytes()
    config = json.loads(status)
    values, spec = config["contract"], config["fixture"]
    disk = os.statvfs(ROOT)
    emit("native_process", exe=sys.executable, version=sys.version, pid=os.getpid(), uid=os.getuid(),
         namespaces={ns: os.readlink("/proc/self/ns/" + ns) for ns in ("pid", "mnt", "net", "user")},
         cgroup=Path("/proc/self/cgroup").read_text().strip(),
         home_mount=[line for line in Path("/proc/self/mountinfo").read_text().splitlines() if line.split()[4] == "/home"],
         net_routes=Path("/proc/net/route").read_text().splitlines()[1:],
         available_bytes=disk.f_frsize * disk.f_bavail)
    site_code, route, samples, determinism, fixture = helpers()
    require(sysconfig.get_path("purelib") == values["site_pth_bindings"]["purelib"], "interpreter purelib")
    emit("site_precheck", **site_code.check_pth(values["site_pth_bindings"]))
    # Enable the interpreter's real, normal site processing only after the exact site files are checked.
    site.main()
    emit("site_postcheck", path=sys.path, user_site=site.ENABLE_USER_SITE,
         loaded_hooks=[name for name in sys.modules if name.startswith(("__editable__", "_cuda_bindings"))])
    import_status = []
    for name, dist in (
        ("numpy", "numpy"), ("torch", "torch"), ("pytorch_lightning", "pytorch-lightning"),
        ("lightning_fabric", "lightning-fabric"), ("h5py", "h5py"), ("omegaconf", "omegaconf"),
        ("scipy", "scipy"), ("tqdm", "tqdm"),
        ("__editable___metadrive_simulator_0_4_3_finder", None), ("metadrive", "metadrive-simulator"),
        ("metadrive.scenario.scenario_description", "metadrive-simulator"),
        ("__editable___scenarionet_0_0_1_finder", None), ("scenarionet", "scenarionet"),
        ("scenarionet.common_utils", "scenarionet"),
    ):
        import_status.append(report_module(name, dist, site_code.sha256_file))
    check_sources(values, route)
    rt, full = runtime(values, route)
    exercise_workers(rt, route, samples, determinism, fixture, spec)
    return 0 if full and all(import_status) else 3


if __name__ == "__main__":
    sys.exit(main())
