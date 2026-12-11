#!/usr/bin/env python3
"""Unique production entry for scheduler control and registered 81-frame conversion."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import sys
from pathlib import Path
from typing import Any, Iterable

from anchor_81_adapter import build_converted_anchor, load_anchor_rows
from cross_stage_ledger import LedgerConfig, serve
from ledger_client import LedgerClient
from native_h5_ledger_adapter import LedgerBackedWriterSession, tree_allocated_bytes
from reservation_semantics_v1 import reservation_for_logical_limit


THREAD_ENV = {
    "CUDA_VISIBLE_DEVICES": "",
    "OMP_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
    "PYTHONDONTWRITEBYTECODE": "1",
}


def configure_process(runtime_root: Path) -> None:
    os.environ.update(THREAD_ENV)
    runtime_root.mkdir(parents=True, exist_ok=True)
    for key, name in (("TMPDIR", "tmp"), ("TMP", "tmp"), ("TEMP", "tmp"),
                      ("XDG_CACHE_HOME", "cache"), ("MPLCONFIGDIR", "mpl"),
                      ("NUMBA_CACHE_DIR", "numba")):
        value = runtime_root / name
        value.mkdir(exist_ok=True)
        os.environ[key] = str(value)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def _atomic_bytes(path: Path, data: bytes) -> None:
    if path.exists() or path.is_symlink():
        raise RuntimeError(f"refuse overwrite: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name("." + path.name + ".next.tmp")
    if temp.exists() or temp.is_symlink():
        raise RuntimeError(f"recovery residue requires review: {temp}")
    with temp.open("xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.rename(temp, path)


def _write_guarded(session: LedgerBackedWriterSession, path: Path, data: bytes) -> None:
    session.before_chunk(len(data))
    _atomic_bytes(path, data)
    session.checkpoint()


def convert_scenarios(args: argparse.Namespace, raw_config: dict) -> dict:
    if len(args.list) != len(args.list_sha256):
        raise ValueError("--list and --list-sha256 must have the same count")
    rows = []
    list_inputs = []
    identities: set[tuple[str, int]] = set()
    for path, expected in zip(args.list, args.list_sha256):
        part = load_anchor_rows(path, expected)
        list_inputs.append({"path": str(path.resolve()), "sha256": expected, "rows": len(part)})
        for row in part:
            identity = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
            if identity in identities:
                raise ValueError(f"cross-list duplicate registered identity: {identity}")
            identities.add(identity)
            rows.append(row)
    config = LedgerConfig.load(args.config)
    output = Path(args.output).resolve()
    if output != config.project_root and config.project_root not in output.parents:
        raise ValueError("output escapes configured project root")
    if output.exists() and any(output.iterdir()):
        raise RuntimeError("output directory is non-empty; no overwrite/resume is implicit")
    runtime_root = Path(args.runtime_root).resolve()
    expected_runtime = output / ".runtime"
    if runtime_root != expected_runtime:
        raise ValueError(f"runtime root must be the reserved task subdirectory {expected_runtime}")
    configure_process(runtime_root)
    client = LedgerClient(raw_config["endpoint"])
    session = LedgerBackedWriterSession(
        client, args.reservation_token, output,
        config.allocation_quantum_bytes, config.per_artifact_allocation_margin_bytes,
    )
    try:
        # Charge root/runtime creation before conversion starts. Runtime, temp and indices
        # are in the same reservation, not an untracked side channel.
        session.before_chunk(config.per_artifact_allocation_margin_bytes)
        output.mkdir(parents=True, exist_ok=True)
        scenarios = output / "scenarios"
        scenarios.mkdir(exist_ok=False)
        summary = {}
        mapping = {}
        for row in rows:  # exact list order; no target selection or replacement.
            export_name, materialized = build_converted_anchor(row, args.dbroot, args.map_root)
            if export_name in summary:
                raise ValueError(f"duplicate ScenarioNet export identity: {export_name}")
            payload = pickle.dumps(materialized, protocol=pickle.HIGHEST_PROTOCOL)
            _write_guarded(session, scenarios / export_name, payload)
            summary[export_name] = materialized.get("metadata", {})
            mapping[export_name] = "scenarios"
        _write_guarded(session, output / "dataset_summary.pkl",
                       pickle.dumps(summary, protocol=pickle.HIGHEST_PROTOCOL))
        _write_guarded(session, output / "dataset_mapping.pkl",
                       pickle.dumps(mapping, protocol=pickle.HIGHEST_PROTOCOL))
        manifest = {
            "schema": "registered-anchor-81-production-manifest-v1",
            "list_inputs": list_inputs,
            "identity_key": ["recording_id", "actual_anchor_timestamp_us"],
            "identity_count": len(identities),
            "target_filtering": "NONE_IN_CONVERSION_ENTRY_DOWNSTREAM_UNITRAJ_ONLY",
            "frames": 81,
            "anchor_frame_index": 20,
            "velocity": "backward_difference_actual_sdk_timestamps_v3",
            "scenario_description_update_summaries": True,
            "logical_output_files": len(rows) + 2,
        }
        manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
        _write_guarded(session, output / "production_manifest.json", manifest_bytes)
        committed = session.commit()
        return {"status": "COMMITTED", "scenarios": len(rows), "output": str(output), **committed}
    except BaseException as exc:
        try:
            session.hold(f"{type(exc).__name__}: {str(exc)[:1000]}")
        except Exception:
            pass
        raise


def reserve_h5_logical(
    client: Any,
    *,
    task_id: str,
    stage: str,
    component: str,
    output_root: Path,
    logical_limit_bytes: int,
    allocation_quantum_bytes: int,
    artifact_margin_bytes: int,
) -> dict:
    """Reserve H5 capacity while preserving the logical/reserved distinction.

    This is the direct integration point for D's gate-only recovery entry and
    for a future formal H5 runner.  It only performs sizing and reservation;
    it does not claim that a future writer implementation has been validated.
    """
    if stage not in ("wayformer_h5", "autobot_h5"):
        raise ValueError("reserve_h5_logical only accepts H5 stages")
    sizing = reservation_for_logical_limit(
        logical_limit_bytes=logical_limit_bytes,
        allocation_quantum_bytes=allocation_quantum_bytes,
        artifact_margin_bytes=artifact_margin_bytes,
    )
    reserved = client.reserve(
        task_id=task_id,
        stage=stage,
        component=component,
        output_root=str(output_root.resolve()),
        bytes_requested=sizing.reservation_bytes,
    )
    return {**reserved, "sizing": sizing.as_dict()}


def _client_command(args: argparse.Namespace, raw: dict) -> dict:
    client = LedgerClient(raw["endpoint"])
    if args.command == "status":
        return client.status()
    if args.command == "reserve":
        if args.stage in ("wayformer_h5", "autobot_h5"):
            raise ValueError(
                "raw --bytes is forbidden for H5; use reserve-logical --logical-limit-bytes"
            )
        return client.reserve(task_id=args.task_id, stage=args.stage, component=args.component,
                              output_root=str(args.output_root.resolve()), bytes_requested=args.bytes)
    if args.command == "reserve-logical":
        if args.stage not in ("wayformer_h5", "autobot_h5"):
            raise ValueError("reserve-logical is the H5 reservation interface")
        config = LedgerConfig.load(args.config)
        return reserve_h5_logical(
            client,
            task_id=args.task_id,
            stage=args.stage,
            component=args.component,
            output_root=args.output_root,
            logical_limit_bytes=args.logical_limit_bytes,
            allocation_quantum_bytes=config.allocation_quantum_bytes,
            artifact_margin_bytes=config.per_artifact_allocation_margin_bytes,
        )
    if args.command == "extend":
        return client.extend(token=args.token, additional_bytes=args.bytes)
    if args.command == "authorize-write":
        return client.authorize_write(token=args.token, actual_written_bytes=args.actual,
                                      next_write_bytes=args.next)
    if args.command == "commit":
        return client.commit(token=args.token, actual_allocated_bytes=args.actual,
                             artifact_path=str(args.artifact.resolve()), sha256=args.sha256)
    if args.command == "hold":
        return client.hold(token=args.token, actual_written_bytes=args.actual, reason=args.reason)
    if args.command in {"close-held", "close-held-uncreated", "close-held-uncreated-sync-evidence"}:
        worker_pid = getattr(args, "worker_pid", None)
        worker_start_ticks = getattr(args, "worker_start_ticks", None)
        if (worker_pid is None) != (worker_start_ticks is None):
            raise ValueError("--worker-pid and --worker-start-ticks must be supplied together")
        if args.command == "close-held-uncreated" and worker_pid is None:
            raise ValueError("close-held-uncreated requires --worker-pid and --worker-start-ticks")
        payload = {
            "token": args.token,
            "expected_task_id": args.expected_task_id,
            "expected_output_root": str(args.expected_output_root.resolve()),
            "expect_uncreated": args.command != "close-held",
        }
        if worker_pid is not None:
            payload.update(worker_pid=worker_pid, worker_start_ticks=worker_start_ticks)
        if args.command == "close-held-uncreated-sync-evidence":
            payload.update(
                sync_evidence_manifest_path=str(args.sync_evidence_manifest.resolve()),
                sync_evidence_manifest_sha256=args.sync_evidence_manifest_sha256,
            )
        return client.close_held(**payload)
    raise AssertionError(args.command)


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", type=Path, required=True)
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("serve")
    sub.add_parser("status")
    p = sub.add_parser("reserve")
    p.add_argument("--task-id", required=True)
    p.add_argument("--stage", choices=("scenes", "wayformer_h5", "autobot_h5"), required=True)
    p.add_argument("--component", required=True)
    p.add_argument("--output-root", type=Path, required=True)
    p.add_argument("--bytes", type=int, required=True)
    p = sub.add_parser("reserve-logical")
    p.add_argument("--task-id", required=True)
    p.add_argument("--stage", choices=("wayformer_h5", "autobot_h5"), required=True)
    p.add_argument("--component", required=True)
    p.add_argument("--output-root", type=Path, required=True)
    p.add_argument("--logical-limit-bytes", type=int, required=True)
    p = sub.add_parser("extend")
    p.add_argument("--token", required=True); p.add_argument("--bytes", type=int, required=True)
    p = sub.add_parser("authorize-write")
    p.add_argument("--token", required=True); p.add_argument("--actual", type=int, required=True)
    p.add_argument("--next", type=int, required=True)
    p = sub.add_parser("commit")
    p.add_argument("--token", required=True); p.add_argument("--actual", type=int, required=True)
    p.add_argument("--artifact", type=Path, required=True); p.add_argument("--sha256")
    p = sub.add_parser("hold")
    p.add_argument("--token", required=True); p.add_argument("--actual", type=int, required=True)
    p.add_argument("--reason", required=True)
    p = sub.add_parser("close-held")
    p.add_argument("--token", required=True)
    p.add_argument("--expected-task-id", required=True)
    p.add_argument("--expected-output-root", type=Path, required=True)
    p.add_argument("--worker-pid", type=int)
    p.add_argument("--worker-start-ticks", type=int)
    p = sub.add_parser("close-held-uncreated")
    p.add_argument("--token", required=True)
    p.add_argument("--expected-task-id", required=True)
    p.add_argument("--expected-output-root", type=Path, required=True)
    p.add_argument("--worker-pid", type=int, required=True)
    p.add_argument("--worker-start-ticks", type=int, required=True)
    p = sub.add_parser("close-held-uncreated-sync-evidence")
    p.add_argument("--token", required=True)
    p.add_argument("--expected-task-id", required=True)
    p.add_argument("--expected-output-root", type=Path, required=True)
    p.add_argument("--sync-evidence-manifest", type=Path, required=True)
    p.add_argument("--sync-evidence-manifest-sha256", required=True)
    p = sub.add_parser("convert-scenarios")
    p.add_argument("--list", type=Path, action="append", required=True)
    p.add_argument("--list-sha256", action="append", required=True)
    p.add_argument("--reservation-token", required=True)
    p.add_argument("--dbroot", type=Path, required=True)
    p.add_argument("--map-root", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--runtime-root", type=Path, required=True)
    return ap


def main() -> int:
    args = parser().parse_args()
    raw = json.loads(args.config.read_text(encoding="utf-8"))
    if args.command == "serve":
        serve(LedgerConfig.load(args.config))
        return 0
    if args.command == "convert-scenarios":
        result = convert_scenarios(args, raw)
    else:
        result = _client_command(args, raw)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
