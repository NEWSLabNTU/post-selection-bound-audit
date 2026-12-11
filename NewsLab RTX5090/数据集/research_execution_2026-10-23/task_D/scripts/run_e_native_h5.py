#!/usr/bin/env python3
"""Run one native UniTraj H5 cost-pilot writer through Task C's ledger."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import resource
import sys
import types
from pathlib import Path


def atomic_bytes(path: Path, data: bytes) -> None:
    if path.exists() or path.is_symlink():
        raise RuntimeError(f"refuse overwrite: {path}")
    temp = path.with_name("." + path.name + ".next.tmp")
    with temp.open("xb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.rename(temp, path)


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def import_unitraj(root: Path):
    sys.path.insert(0, str(root))
    for name, path in (("unitraj", root / "unitraj"), ("unitraj.datasets", root / "unitraj" / "datasets")):
        if name not in sys.modules:
            module = types.ModuleType(name); module.__path__ = [str(path)]; module.__package__ = name
            sys.modules[name] = module
    import unitraj.datasets.base_dataset as base_module
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    return base_module, AutoBotDataset, WayformerDataset


def make_dataset(cls, config: dict, cache: Path):
    from omegaconf import OmegaConf
    ds = cls.__new__(cls)
    ds.config = OmegaConf.create(config)
    ds.is_validation = False
    ds.starting_frame = int(config["starting_frame"])
    ds.cache_path = str(cache)
    ds.data_loaded_memory = []
    ds.file_cache = {}
    return ds


def sizes(root: Path) -> dict:
    logical = allocated = files = 0
    if root.exists():
        for path in root.rglob("*"):
            if path.is_file():
                st = path.stat(); files += 1; logical += st.st_size; allocated += st.st_blocks * 512
    return {"logical_bytes": logical, "allocated_file_bytes": allocated, "files": files}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--model", choices=("autobot", "wayformer"), required=True)
    p.add_argument("--config", type=Path, required=True)
    p.add_argument("--selection", type=Path, required=True)
    p.add_argument("--selection-sha256", required=True)
    p.add_argument("--scenario-root", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--unitraj-root", type=Path, required=True)
    p.add_argument("--ledger-config", type=Path, required=True)
    p.add_argument("--reservation-token", required=True)
    p.add_argument("--authorized-next-bytes", type=int, required=True)
    args = p.parse_args()

    if file_hash(args.selection) != args.selection_sha256.lower():
        raise RuntimeError("Task E selection hash mismatch")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    if config["model_name"] != args.model:
        raise RuntimeError("model/config mismatch")
    selection = json.loads(args.selection.read_text(encoding="utf-8"))["rows"]
    if len(selection) != 32:
        raise RuntimeError("Task E requires exactly 32 anchors")
    expected_targets = sum(int(row[f"{args.model}_predicted_targets"]) for row in selection)
    if expected_targets != 334:
        raise RuntimeError(f"expected registered target total 334, got {expected_targets}")
    if args.output.exists():
        raise RuntimeError(f"output already exists: {args.output}")

    from ledger_client import LedgerClient
    from native_h5_ledger_adapter import LedgerBackedWriterSession, tree_allocated_bytes
    raw_ledger = json.loads(args.ledger_config.read_text(encoding="utf-8"))
    client = LedgerClient(raw_ledger["endpoint"])
    session = LedgerBackedWriterSession(
        client, args.reservation_token, args.output,
        int(raw_ledger["allocation_quantum_bytes"]),
        int(raw_ledger["per_artifact_allocation_margin_bytes"]),
    )
    try:
        session.before_chunk(args.authorized_next_bytes)
        args.output.mkdir(parents=True, exist_ok=False)
        work = args.output / ".work"
        (work / "tmp").mkdir(parents=True)
        summary = pickle.loads((args.scenario_root / "dataset_summary.pkl").read_bytes())
        mapping = pickle.loads((args.scenario_root / "dataset_mapping.pkl").read_bytes())
        ordered_names = [f"sd_nuplan_v1.1_{row['start_token']}.pkl" for row in selection]
        if any(name not in summary or name not in mapping for name in ordered_names):
            missing = [name for name in ordered_names if name not in summary or name not in mapping]
            raise RuntimeError(f"Task E converted scenario missing: {missing[:3]}")
        desired = {row["start_token"]: row["task_e_scenario_id"] for row in selection}
        base_module, AutoBotDataset, WayformerDataset = import_unitraj(args.unitraj_root)
        original_read = base_module.read_scenario

        def bound_read(data_path, bound_mapping, file_name):
            scenario = original_read(data_path, bound_mapping, file_name)
            source_id = str(scenario["metadata"]["scenario_id"])
            if source_id not in desired:
                raise RuntimeError(f"unbound source scenario id: {source_id}")
            target = desired[source_id]
            scenario["metadata"]["scenario_id"] = target
            return scenario

        base_module.read_scenario = bound_read
        chunk = (str(args.scenario_root), mapping, ordered_names, f"task_E_{args.model}")
        atomic_bytes(work / "tmp" / "0.pkl", pickle.dumps(chunk, protocol=pickle.HIGHEST_PROTOCOL))
        before = sizes(args.output)
        old_cwd = Path.cwd()
        os.chdir(work)
        try:
            cls = AutoBotDataset if args.model == "autobot" else WayformerDataset
            dataset = make_dataset(cls, config, args.output)
            result = dataset.process_data_chunk(0)
        finally:
            os.chdir(old_cwd)
        after_h5 = sizes(args.output)
        if len(result) != expected_targets:
            raise RuntimeError(f"native {args.model} targets differ: actual={len(result)} expected={expected_targets}")
        actual_ids = {}
        import h5py
        with h5py.File(args.output / "0.h5", "r") as h5:
            for group in h5.values():
                value = group["scenario_id"][()]
                if isinstance(value, bytes): value = value.decode()
                elif getattr(value, "shape", None) == (1,):
                    value = value[0].decode() if isinstance(value[0], bytes) else str(value[0])
                actual_ids[str(value)] = actual_ids.get(str(value), 0) + 1
        predicted = {row["task_e_scenario_id"]: int(row[f"{args.model}_predicted_targets"]) for row in selection}
        if actual_ids != predicted:
            raise RuntimeError("native H5 per-anchor counts differ from Task A predictions")
        atomic_bytes(args.output / "file_list.pkl", pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))
        report = {
            "schema": "task-d-task-e-native-h5-result-v0.1",
            "status": "COMPLETE_PENDING_LEDGER_COMMIT",
            "model": args.model,
            "anchors": len(selection),
            "target_groups": len(result),
            "predicted_targets": expected_targets,
            "per_anchor_counts_exact": True,
            "selection_sha256": args.selection_sha256.lower(),
            "snapshots": {"before_writer": before, "after_h5": after_h5},
            "peak_rss_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss) * 1024,
        }
        atomic_bytes(args.output / "writer_result.json", (json.dumps(report, indent=2, sort_keys=True) + "\n").encode())
        session.checkpoint()
        committed = session.commit()
        print(json.dumps({**report, "status": "COMMITTED", "final": sizes(args.output), **committed}, sort_keys=True))
    except BaseException as exc:
        try:
            session.hold(f"{type(exc).__name__}: {str(exc)[:1000]}")
        except Exception:
            pass
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
