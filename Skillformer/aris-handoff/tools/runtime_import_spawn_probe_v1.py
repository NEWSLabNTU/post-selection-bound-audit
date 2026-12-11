"""Local-only resource probe for real torch/nuPlan/pyogrio imports plus spawn.

This script reads only its own /proc entries and metadata for files already
mapped/imported by the dedicated SkillFormer environment.  It reads no dataset
and performs no CUDA operation.  Run it under an external prlimit --as value.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
import multiprocessing
import os
import stat
import sys
import time
from pathlib import Path


def proc_status():
    wanted = {"VmPeak", "VmSize", "VmHWM", "VmRSS"}
    rows = {}
    for line in Path("/proc/self/status").read_text(encoding="ascii").splitlines():
        key, _, value = line.partition(":")
        if key in wanted:
            rows[key + "_kib"] = int(value.strip().split()[0])
    return rows


def proc_io():
    rows = {}
    for line in Path("/proc/self/io").read_text(encoding="ascii").splitlines():
        key, value = line.split(":", 1)
        if key in {"rchar", "wchar", "read_bytes", "write_bytes"}:
            rows[key] = int(value.strip())
    return rows


def file_inventory():
    prefix = os.path.realpath(sys.prefix) + os.sep
    mapped = set()
    for line in Path("/proc/self/maps").read_text(encoding="utf-8").splitlines():
        fields = line.split(None, 5)
        if len(fields) == 6 and fields[5].startswith("/"):
            mapped.add(fields[5].removesuffix(" (deleted)"))
    imported = {getattr(module, "__file__", None) for module in sys.modules.values()}

    def summarize(paths):
        total, count = 0, 0
        for raw in paths:
            if not raw:
                continue
            path = os.path.realpath(raw)
            if not path.startswith(prefix):
                continue
            try:
                info = os.stat(path)
            except FileNotFoundError:
                continue
            if stat.S_ISREG(info.st_mode):
                total += info.st_size
                count += 1
        return {"files": count, "full_file_size_sum_bytes": total}

    return {"environment_prefix": os.path.realpath(sys.prefix),
            "mapped_environment_files": summarize(mapped),
            "imported_environment_modules": summarize(imported)}


def imports_report():
    before = proc_io()
    import torch
    import nuplan  # noqa: F401 - the package import itself is part of the probe
    import pyogrio
    from formal_nuplan_processor_v3 import _load_dependencies
    _load_dependencies()  # exact heavy dependency path used by the formal processor
    after = proc_io()
    return {"pid": os.getpid(), "python": sys.version.split()[0], "executable": sys.executable,
            "versions": {"torch": torch.__version__,
                         "nuplan-devkit": importlib.metadata.version("nuplan-devkit"),
                         "pyogrio": pyogrio.__version__,
                         "gdal": pyogrio.__gdal_version_string__},
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            "cuda_api_called": False,
            "vm": proc_status(),
            "io_delta": {key: after[key] - before[key] for key in before},
            "file_inventory": file_inventory()}


def spawned(connection, shared_name):
    try:
        from multiprocessing import shared_memory
        shared = shared_memory.SharedMemory(name=shared_name)
        shared.buf[0] = 7
        report = imports_report()
        report["shared_memory_attached"] = True
        shared.close()
        connection.send(("ok", report))
    except BaseException as exc:
        connection.send(("error", type(exc).__name__ + ": " + str(exc)))
    finally:
        connection.close()


def run(output, timeout_seconds):
    from multiprocessing import resource_tracker, shared_memory
    started = time.monotonic()
    parent = imports_report()
    shared = shared_memory.SharedMemory(create=True, size=1)
    tracker_pid = getattr(resource_tracker._resource_tracker, "_pid", None)
    context = multiprocessing.get_context("spawn")
    receive, send = context.Pipe(duplex=False)
    process = context.Process(target=spawned, args=(send, shared.name), daemon=False)
    process.start()
    send.close()
    try:
        if not receive.poll(timeout_seconds):
            process.kill()
            process.join(5)
            raise RuntimeError("spawned import probe timed out")
        status, value = receive.recv()
        process.join(5)
        if process.is_alive():
            process.kill()
            process.join(5)
            raise RuntimeError("spawned import probe did not terminate")
        if status != "ok" or process.exitcode != 0:
            raise RuntimeError("spawned import probe failed: %s; exit=%r" % (value, process.exitcode))
    finally:
        receive.close()
        shared.close()
        shared.unlink()
        process.close()
    report = {"schema": "skillformer_runtime_import_spawn_probe_v1",
              "purpose": "local resource sizing only; no dataset, CUDA, server or installation",
              "parent": parent, "spawn_child": value,
              "resource_tracker_pid_observed": tracker_pid,
              "resource_tracker_started": type(tracker_pid) is int and tracker_pid > 0,
              "elapsed_seconds": round(time.monotonic() - started, 6)}
    with open(output, "x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    parser.add_argument("--timeout-seconds", type=float, default=120.0)
    args = parser.parse_args(argv)
    output = os.path.abspath(args.output)
    if os.path.lexists(output) or not os.path.isdir(os.path.dirname(output)):
        print("output must be a new file under an existing directory", file=sys.stderr)
        return 2
    try:
        report = run(output, args.timeout_seconds)
    except (OSError, RuntimeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"parent_vm_peak_kib": report["parent"]["vm"]["VmPeak_kib"],
                      "spawn_vm_peak_kib": report["spawn_child"]["vm"]["VmPeak_kib"],
                      "resource_tracker_started": report["resource_tracker_started"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
