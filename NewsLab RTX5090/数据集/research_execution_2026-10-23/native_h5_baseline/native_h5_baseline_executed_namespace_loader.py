#!/usr/bin/env python3
"""Bounded native UniTraj HDF5 writer/DataLoader engineering baseline.

This is not a research sampler and does not train or run a model.  It deliberately
avoids BaseDataset.__init__ during cache creation because the vendored implementation
hard-codes os.cpu_count()//2 writer processes and processes the full dataset summary.
Instead it calls the unmodified native process_data_chunk(), __getitem__(), and
collate_fn() on an exact, resolved scenario manifest.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
RUN_NAME = "native_h5_baseline_2026-10-23"
THREAD_ENV = {
    "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1",
    "CUDA_VISIBLE_DEVICES": "",
}


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def atomic_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(value, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def require_runtime(path: Path) -> Path:
    p = path.resolve()
    if p.name != RUN_NAME:
        raise SystemExit(f"runtime root must end exactly in {RUN_NAME}: {p}")
    home = Path.home().resolve()
    if p == home or home in p.parents or str(p).startswith("/tmp"):
        raise SystemExit(f"runtime root may not be under home or system /tmp: {p}")
    return p


def runtime_env(runtime: Path) -> dict[str, str]:
    env = os.environ.copy()
    env.update(THREAD_ENV)
    private_tmp = runtime / "tmp"
    private_tmp.mkdir(parents=True, exist_ok=True)
    env.update({"TMPDIR": str(private_tmp), "TMP": str(private_tmp), "TEMP": str(private_tmp),
                "XDG_CACHE_HOME": str(runtime / "runtime_cache"), "PYTHONDONTWRITEBYTECODE": "1"})
    (runtime / "runtime_cache").mkdir(parents=True, exist_ok=True)
    return env


def bind_current_process_to_runtime(runtime: Path) -> None:
    os.environ.update(runtime_env(runtime))


def tree_sizes(root: Path) -> tuple[int, int, int, int]:
    logical = allocated = files = max_file = 0
    if not root.exists():
        return logical, allocated, files, max_file
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        st = p.stat()
        files += 1
        logical += st.st_size
        allocated += getattr(st, "st_blocks", 0) * 512
        max_file = max(max_file, getattr(st, "st_blocks", 0) * 512, st.st_size)
    return logical, allocated, files, max_file


def preflight_space(runtime: Path, minimum: int) -> dict:
    usage = shutil.disk_usage(runtime)
    result = {"total": usage.total, "used": usage.used, "free": usage.free, "required_free": minimum}
    if usage.free < minimum:
        raise SystemExit(f"free-space preflight failed: {usage.free} < {minimum}")
    return result


def import_unitraj(vendor_root: Path):
    # The repository's unitraj/datasets/__init__.py eagerly imports every model family,
    # including optional natten-backed FMAE code that is unrelated to dataset processing.
    # Register namespace shells pointing only at the real package directories, then let
    # Python load the real dataset modules and their real dependencies from disk.
    import types
    sys.path.insert(0, str(vendor_root))
    if "unitraj" not in sys.modules:
        pkg = types.ModuleType("unitraj")
        pkg.__path__ = [str(vendor_root / "unitraj")]
        pkg.__package__ = "unitraj"
        sys.modules["unitraj"] = pkg
    if "unitraj.datasets" not in sys.modules:
        pkg = types.ModuleType("unitraj.datasets")
        pkg.__path__ = [str(vendor_root / "unitraj" / "datasets")]
        pkg.__package__ = "unitraj.datasets"
        sys.modules["unitraj.datasets"] = pkg
    from scenarionet.common_utils import read_dataset_summary  # type: ignore
    from unitraj.datasets.autobot_dataset import AutoBotDataset  # type: ignore
    from unitraj.datasets.wayformer_dataset import WayformerDataset  # type: ignore
    return read_dataset_summary, AutoBotDataset, WayformerDataset


def resolve_sources(args) -> None:
    runtime = require_runtime(Path(args.runtime_root))
    runtime.mkdir(parents=True, exist_ok=True)
    bind_current_process_to_runtime(runtime)
    identity = load_json(Path(args.identity_manifest))
    read_dataset_summary, _, _ = import_unitraj(Path(args.vendor_root).resolve())
    selected = []
    for rec in identity["recordings"]:
        source = Path(args.published_root).resolve() / rec["recording_id"]
        _, summary, _ = read_dataset_summary(str(source))
        names = sorted(str(x) for x in summary)
        if len(names) != int(rec["validated_scenario_count"]):
            raise SystemExit(f"summary count mismatch for {rec['recording_id']}: {len(names)}")
        take = int(rec["take_source_scenarios"])
        selected.append({
            "recording_id": rec["recording_id"], "source_dir": str(source),
            "summary_count": len(names), "selected_scenario_ids": names[:take],
        })
    total = sum(len(x["selected_scenario_ids"]) for x in selected)
    if total != int(identity["expected_source_scenarios"]):
        raise SystemExit(f"resolved source count mismatch: {total}")
    resolved = {
        "status": "RESOLVED_ENGINEERING_PILOT_NOT_RESEARCH_SAMPLE",
        "created_unix": time.time(), "source_count": total, "sources": selected,
        "identity_manifest_sha256": sha256_file(Path(args.identity_manifest)),
    }
    out = runtime / "manifests" / "resolved_source_manifest.json"
    atomic_json(out, resolved)
    print(json.dumps({"resolved_manifest": str(out), "source_count": total}, sort_keys=True))


def make_dataset(model_name: str, config: dict, vendor_root: Path, cache_path: Path):
    from omegaconf import OmegaConf
    _, AutoBotDataset, WayformerDataset = import_unitraj(vendor_root)
    cls = AutoBotDataset if model_name == "autobot" else WayformerDataset
    ds = cls.__new__(cls)
    # The vendored BaseDataset mixes mapping and attribute config access.
    ds.config = OmegaConf.create(config)
    ds.is_validation = False
    ds.starting_frame = int(config["starting_frame"])
    ds.cache_path = str(cache_path)
    ds.data_loaded_memory = []
    ds.file_cache = {}
    return ds


def writer_worker(args) -> None:
    runtime = require_runtime(Path(args.runtime_root))
    bind_current_process_to_runtime(runtime)
    config = load_json(Path(args.config))
    spec = load_json(Path(args.source_spec))
    model = config["model_name"]
    work = runtime / "work" / spec["spec_id"]
    cache = runtime / "cache" / model / spec["spec_id"]
    work.mkdir(parents=True, exist_ok=False)
    cache.mkdir(parents=True, exist_ok=False)
    os.chdir(work)
    read_dataset_summary, _, _ = import_unitraj(Path(args.vendor_root).resolve())
    _, _, mapping = read_dataset_summary(spec["source_dir"])
    with (work / "0.pkl").open("wb") as f:
        pickle.dump((spec["source_dir"], mapping, spec["selected_scenario_ids"], spec["spec_id"]), f)
    # Native process_data_chunk reads relative tmp/0.pkl.
    (work / "tmp").mkdir()
    os.replace(work / "0.pkl", work / "tmp" / "0.pkl")
    ds = make_dataset(model, config, Path(args.vendor_root).resolve(), cache)
    result = ds.process_data_chunk(0)
    with (cache / "file_list.pkl").open("wb") as f:
        pickle.dump(result, f)
        f.flush()
        os.fsync(f.fileno())
    atomic_json(cache / "writer_result.json", {
        "recording_id": spec["recording_id"], "spec_id": spec["spec_id"],
        "source_scenarios": len(spec["selected_scenario_ids"]),
        "output_samples": len(result), "h5": str(cache / "0.h5"),
    })


def terminate_process(proc: subprocess.Popen) -> None:
    proc.terminate()
    try:
        proc.wait(timeout=15)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=15)


def run_writer(args) -> None:
    runtime = require_runtime(Path(args.runtime_root))
    runtime.mkdir(parents=True, exist_ok=True)
    bind_current_process_to_runtime(runtime)
    config = load_json(Path(args.config))
    limits = config["benchmark"]
    resolved = load_json(Path(args.resolved_manifest))
    preflight = []
    specs_dir = runtime / "manifests" / "source_specs"
    specs_dir.mkdir(parents=True, exist_ok=True)
    env = runtime_env(runtime)
    chunks = []
    chunk_size = int(limits["source_chunk_scenarios"])
    for source_index, source in enumerate(resolved["sources"]):
        names = source["selected_scenario_ids"]
        for offset in range(0, len(names), chunk_size):
            chunk_index = offset // chunk_size
            chunks.append({
                "recording_id": source["recording_id"], "source_dir": source["source_dir"],
                "selected_scenario_ids": names[offset:offset + chunk_size],
                "spec_id": f"{source_index:02d}_{source['recording_id']}_chunk_{chunk_index:04d}",
            })
    completed_specs = []
    output_sample_count = 0
    for index, spec in enumerate(chunks):
        preflight.append(preflight_space(runtime, int(limits["minimum_free_bytes_before_each_write"])))
        spec_path = specs_dir / f"{index:04d}_{spec['spec_id']}.json"
        atomic_json(spec_path, spec)
        cmd = [sys.executable, str(Path(__file__).resolve()), "writer-worker",
               "--runtime-root", str(runtime), "--vendor-root", args.vendor_root,
               "--config", args.config, "--source-spec", str(spec_path)]
        proc = subprocess.Popen(cmd, env=env)
        started = time.monotonic()
        breach = None
        while proc.poll() is None:
            logical, allocated, _, max_file = tree_sizes(runtime / "cache")
            if max(logical, allocated) > int(limits["total_output_cap_bytes"]):
                breach = "total_output_cap"
            elif max_file > int(limits["single_file_observation_stop_bytes"]):
                breach = "single_file_observation_stop"
            elif time.monotonic() - started > int(limits["per_stage_timeout_seconds"]):
                breach = "stage_timeout"
            if breach:
                terminate_process(proc)
                atomic_json(runtime / "reports" / "writer_incomplete.json", {
                    "status": "INCOMPLETE_RETAINED", "reason": breach,
                    "recording_id": spec["recording_id"], "sizes": tree_sizes(runtime / "cache"),
                })
                raise SystemExit(f"writer stopped: {breach}; partial files retained")
            time.sleep(float(limits["monitor_interval_seconds"]))
        if proc.returncode != 0:
            raise SystemExit(f"writer worker failed for {spec['recording_id']}: {proc.returncode}")
        completed_specs.append(spec)
        result_path = runtime / "cache" / config["model_name"] / spec["spec_id"] / "writer_result.json"
        output_sample_count += int(load_json(result_path)["output_samples"])
        if output_sample_count >= int(limits["max_output_samples"]):
            break
    merged = {}
    for spec in completed_specs:
        p = runtime / "cache" / config["model_name"] / spec["spec_id"] / "file_list.pkl"
        with p.open("rb") as f:
            part = pickle.load(f)
        overlap = set(merged).intersection(part)
        if overlap:
            raise SystemExit(f"duplicate native sample keys: {sorted(overlap)[:3]}")
        merged.update(part)
    ordered = sorted(merged)
    limit = min(int(limits["max_output_samples"]), len(ordered))
    read_manifest = {
        "status": "FIXED_AFTER_NATIVE_WRITE_BEFORE_TIMING",
        "model_name": config["model_name"], "available_output_samples": len(ordered),
        "selected_output_samples": limit, "sample_keys": ordered[:limit],
        "source_manifest_sha256": sha256_file(Path(args.resolved_manifest)),
    }
    with (runtime / "cache" / config["model_name"] / "file_list.pkl").open("wb") as f:
        pickle.dump(merged, f)
    atomic_json(runtime / "manifests" / "fixed_read_manifest.json", read_manifest)
    h5_paths = sorted((runtime / "cache" / config["model_name"]).rglob("*.h5"))
    atomic_json(runtime / "reports" / "writer_complete.json", {
        "status": "COMPLETE", "preflight": preflight, "tree_sizes": tree_sizes(runtime / "cache"),
        "native_layout": h5_layout_summary(h5_paths),
        "source_chunks_completed": len(completed_specs),
        "source_scenarios_completed": sum(len(x["selected_scenario_ids"]) for x in completed_specs),
        "native_output_samples_available": len(merged),
        "writer_workers": 1, "default_writer_workers_not_used": "os.cpu_count()//2",
    })


def proc_io(pid: int) -> dict[str, int]:
    out = {"read_bytes": 0, "rchar": 0}
    try:
        for line in Path(f"/proc/{pid}/io").read_text().splitlines():
            key, value = line.split(":", 1)
            if key in out:
                out[key] = int(value.strip())
    except (FileNotFoundError, PermissionError, ValueError):
        pass
    return out


def proc_rss(pid: int) -> int:
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) * 1024
    except (FileNotFoundError, PermissionError, ValueError):
        pass
    return 0


def proc_major_faults(pid: int) -> int:
    try:
        # /proc/<pid>/stat field 12 is majflt; zero-based index 11.
        return int(Path(f"/proc/{pid}/stat").read_text().split()[11])
    except (FileNotFoundError, PermissionError, ValueError, IndexError):
        return 0


def h5_layout_summary(paths: list[Path]) -> dict:
    import h5py
    counts = {}
    dataset_count = 0
    group_count = 0
    for path in paths:
        with h5py.File(path, "r") as f:
            group_count += len(f)
            for group in f.values():
                for ds in group.values():
                    dataset_count += 1
                    key = json.dumps({
                        "chunks": ds.chunks, "compression": ds.compression,
                        "compression_opts": ds.compression_opts, "shuffle": bool(ds.shuffle),
                        "fletcher32": bool(ds.fletcher32), "dtype": str(ds.dtype),
                    }, sort_keys=True)
                    counts[key] = counts.get(key, 0) + 1
    return {"h5_files": len(paths), "groups": group_count, "datasets": dataset_count,
            "dataset_layout_counts": counts}


def read_once(args) -> None:
    import h5py
    import numpy as np
    import torch
    from torch.utils.data import DataLoader
    runtime = require_runtime(Path(args.runtime_root))
    bind_current_process_to_runtime(runtime)
    config = load_json(Path(args.config))
    manifest = load_json(Path(args.read_manifest))
    model = config["model_name"]
    combined = runtime / "cache" / model / "file_list.pkl"
    with combined.open("rb") as f:
        all_items = pickle.load(f)
    keys = manifest["sample_keys"]
    if any(k not in all_items for k in keys):
        raise SystemExit("fixed read manifest contains unknown sample key")
    ds = make_dataset(model, config, Path(args.vendor_root).resolve(), runtime / "cache" / model)
    ds.data_loaded = {k: all_items[k] for k in keys}
    ds.data_loaded_keys = list(keys)
    loader_cfg = config["loader"]
    t0 = time.perf_counter()
    loader = DataLoader(ds, batch_size=int(loader_cfg["batch_size"]), shuffle=False,
                        num_workers=int(loader_cfg["num_workers"]),
                        prefetch_factor=int(loader_cfg["prefetch_factor"]),
                        pin_memory=bool(loader_cfg["pin_memory"]),
                        persistent_workers=bool(loader_cfg["persistent_workers"]),
                        drop_last=bool(loader_cfg["drop_last"]), collate_fn=ds.collate_fn)
    initialized = time.perf_counter()
    iterator = iter(loader)
    worker_pids = [w.pid for w in getattr(iterator, "_workers", [])]
    pids = [os.getpid()] + worker_pids
    io0 = {p: proc_io(p) for p in pids}
    faults0 = {p: proc_major_faults(p) for p in pids}
    peak_rss = {p: proc_rss(p) for p in pids}
    waits = []
    samples = 0
    first_done = None
    while True:
        before = time.perf_counter()
        try:
            batch = next(iterator)
        except StopIteration:
            break
        after = time.perf_counter()
        waits.append(after - before)
        samples += int(batch["batch_size"])
        if first_done is None:
            first_done = after
        for p in pids:
            peak_rss[p] = max(peak_rss[p], proc_rss(p))
    finished = time.perf_counter()
    io1 = {p: proc_io(p) for p in pids}
    faults1 = {p: proc_major_faults(p) for p in pids}
    ds.close_files()
    report = {
        "status": "COMPLETE", "mode": args.mode, "samples": samples, "batches": len(waits),
        "init_seconds": initialized - t0,
        "first_batch_seconds_from_iterator": None if first_done is None else first_done - initialized,
        "remaining_seconds": None if first_done is None else finished - first_done,
        "all_seconds_from_iterator": finished - initialized,
        "samples_per_second": samples / max(finished - initialized, 1e-12),
        "batch_wait_median_seconds": float(np.median(waits)) if waits else None,
        "batch_wait_p95_seconds": float(np.percentile(waits, 95)) if waits else None,
        "pids": pids,
        "read_bytes_delta_by_pid": {str(p): io1[p]["read_bytes"] - io0[p]["read_bytes"] for p in pids},
        "rchar_delta_by_pid": {str(p): io1[p]["rchar"] - io0[p]["rchar"] for p in pids},
        "major_faults_delta_by_pid": {str(p): faults1[p] - faults0[p] for p in pids},
        "peak_rss_bytes_by_pid": {str(p): peak_rss[p] for p in pids},
        "loader": loader_cfg, "software": {
            "python": sys.version, "torch": torch.__version__, "numpy": np.__version__,
            "h5py": h5py.__version__, "hdf5": h5py.version.hdf5_version,
        },
    }
    atomic_json(Path(args.report), report)


def advise_drop(paths: list[Path]) -> list[dict]:
    results = []
    advice = getattr(os, "POSIX_FADV_DONTNEED", None)
    if advice is None or not hasattr(os, "posix_fadvise"):
        return [{"path": str(p), "status": "UNAVAILABLE"} for p in paths]
    for p in paths:
        fd = os.open(p, os.O_RDONLY)
        try:
            os.posix_fadvise(fd, 0, 0, advice)
            results.append({"path": str(p), "status": "ADVISORY_REQUESTED"})
        finally:
            os.close(fd)
    return results


def benchmark(args) -> None:
    runtime = require_runtime(Path(args.runtime_root))
    bind_current_process_to_runtime(runtime)
    config = load_json(Path(args.config))
    reports = runtime / "reports" / "reads"
    reports.mkdir(parents=True, exist_ok=True)
    model_root = runtime / "cache" / config["model_name"]
    h5s = sorted(model_root.rglob("*.h5"))
    if not h5s:
        raise SystemExit("no dedicated HDF5 files found")
    env = runtime_env(runtime)
    runs = []
    for pair in range(int(config["benchmark"]["pairs"])):
        advisory = advise_drop(h5s)
        for mode in ("cold_request", "repeat"):
            report = reports / f"pair_{pair + 1:02d}_{mode}.json"
            cmd = [sys.executable, str(Path(__file__).resolve()), "read-once",
                   "--runtime-root", str(runtime), "--vendor-root", args.vendor_root,
                   "--config", args.config, "--read-manifest", args.read_manifest,
                   "--mode", mode, "--report", str(report)]
            started = time.monotonic()
            proc = subprocess.run(cmd, env=env, timeout=int(config["benchmark"]["per_stage_timeout_seconds"]))
            if proc.returncode != 0:
                raise SystemExit(f"read run failed: pair={pair + 1} mode={mode} rc={proc.returncode}")
            runs.append({"pair": pair + 1, "mode": mode, "report": str(report),
                         "wall_seconds": time.monotonic() - started,
                         "cache_advice": advisory if mode == "cold_request" else "NONE"})
    atomic_json(runtime / "reports" / "benchmark_complete.json", {
        "status": "COMPLETE", "runs": runs,
        "cold_interpretation": "posix_fadvise is advisory; cold state is not proven",
        "device_io_interpretation": "device-wide counters include other users and are not attributed here",
    })


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="command", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--runtime-root", required=True)
    common.add_argument("--vendor-root", required=True)
    a = sp.add_parser("resolve", parents=[common])
    a.add_argument("--published-root", required=True)
    a.add_argument("--identity-manifest", required=True)
    a.set_defaults(func=resolve_sources)
    a = sp.add_parser("run-writer", parents=[common])
    a.add_argument("--config", required=True); a.add_argument("--resolved-manifest", required=True)
    a.set_defaults(func=run_writer)
    a = sp.add_parser("writer-worker", parents=[common])
    a.add_argument("--config", required=True); a.add_argument("--source-spec", required=True)
    a.set_defaults(func=writer_worker)
    a = sp.add_parser("read-once", parents=[common])
    a.add_argument("--config", required=True); a.add_argument("--read-manifest", required=True)
    a.add_argument("--mode", required=True); a.add_argument("--report", required=True)
    a.set_defaults(func=read_once)
    a = sp.add_parser("benchmark", parents=[common])
    a.add_argument("--config", required=True); a.add_argument("--read-manifest", required=True)
    a.set_defaults(func=benchmark)
    return p


if __name__ == "__main__":
    ns = parser().parse_args()
    ns.func(ns)
