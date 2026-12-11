# -*- coding: utf-8 -*-
"""Server-side engineering benchmark on 241 (test only; never a registered run). Derived from
server_diag_sanity_v2.py (sanity round 3 harness) with three changes:
- the run count is the spec's own (1 or 2), not fixed at 2;
- the main process starts a sampler thread that, every 10 s, records for each run: steps.jsonl and
  diagnostics.jsonl line counts, the number of validation rows, the run-one processes' states (R running, D waiting
  for I/O, S sleeping) and their read_bytes from /proc/<pid>/io, GPU0 used memory and utilization (nvidia-smi is
  the PATH shim pinned to GPU0), and the load average. Samples go to BENCH_SAMPLES.jsonl in the task root;
- the report adds per-run phase timings derived from the samples: data-load seconds (admission to the first step
  row), mean seconds per update between validations, and mean seconds per validation.
Everything else (stage v17 scheduler, gate, run v15, trainer v6, recorder, real D0/V0) is the sanity chain as-is.
usage: python -I -B server_bench241_v1.py main <spec> <spec_sha256> <deadline_seconds>
       python -I -B server_bench241_v1.py run-one <stage args...>
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SANITY_UPDATES = int(os.environ.get("BENCH_UPDATES", "200"))  # mode `steps`: 1,920 (a validation every 96 updates)
SANITY_DIAGNOSTIC = {"diag_every": 50, "anomaly_norm": 100.0, "anomaly_gap": 10, "snapshot_every": 100}


def patch():
    import a4_remote_stage_v17 as stage
    import formal_diag_calibration_run_v1 as diag
    diag.UPDATES = SANITY_UPDATES
    diag.DIAGNOSTIC = dict(SANITY_DIAGNOSTIC)
    filled = {}
    for name, value in stage.REVIEWED.items():
        actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        if value.startswith("@"):
            filled[name] = actual
        else:
            if value != actual:
                raise ValueError("uploaded closure differs from the stage's literal pin: " + name)
            filled[name] = value
    stage.REVIEWED = filled
    stage.__file__ = str(Path(__file__).resolve())  # the scheduler starts children through this harness

    def check_batch(spec):
        stage.load_closure(spec)
        runs = spec["runs"]
        if len(runs) not in (1, 2) or spec.get("max_parallel") != 3:
            raise ValueError("benchmark batch shape differs")
        caps = set()
        for index in range(len(runs)):
            scope, _ = stage.run_scope(spec, index)
            caps.add(scope["request"]["limits"]["gpu_memory_cap_mib"])
        if len(caps) != 1:
            raise ValueError("benchmark runs must share one cap")
        return caps.pop()
    stage.check_batch = check_batch
    return stage


def lines(path):
    try:
        with open(path, "rb") as stream:
            return stream.read().count(b"\n")
    except OSError:
        return None


def validations(path):
    try:
        return sum(1 for x in Path(path).read_bytes().splitlines() if b'"kind": "validation"' in x
                   or b'"kind":"validation"' in x)
    except OSError:
        return None


def run_one_procs(run_id):
    found = []
    for name in os.listdir("/proc"):
        if not name.isdigit():
            continue
        try:
            cmd = Path("/proc/%s/cmdline" % name).read_bytes().replace(b"\0", b" ")
            if b"skillformer_obs_boundary_v1" not in cmd or (b"run-one" not in cmd and b"multiprocessing" not in cmd):
                continue  # our own run-one processes and their helpers only
            stat = Path("/proc/%s/stat" % name).read_text().rsplit(")", 1)[1].split()
            io = dict(line.split(": ") for line in Path("/proc/%s/io" % name).read_text().splitlines())
            found.append({"pid": int(name), "state": stat[0], "read_bytes": int(io.get("read_bytes", 0)),
                          "kind": "run-one" if b"run-one" in cmd else "helper"})
        except (OSError, ValueError, IndexError):
            continue
    return found


def sampler(spec, out, stop):
    runs = [(e["run_id"], Path(e["output_dir"])) for e in spec["runs"]]
    with open(out, "a", encoding="utf-8") as stream:
        while not stop.is_set():
            row = {"t": time.time(), "load": open("/proc/loadavg").read().split()[:3], "runs": {}}
            try:
                gpu = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,utilization.gpu",
                                      "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=10)
                row["gpu0"] = gpu.stdout.strip()
            except (OSError, subprocess.SubprocessError):
                row["gpu0"] = None
            for run_id, training in runs:
                diag = training / "diagnostics"
                row["runs"][run_id] = {"steps": lines(diag / "steps.jsonl"), "diag": lines(diag / "diagnostics.jsonl"),
                                       "validations": validations(diag / "diagnostics.jsonl")}
            row["procs"] = run_one_procs(None)
            stream.write(json.dumps(row) + "\n")
            stream.flush()
            stop.wait(10)


def phases(samples, run_id):
    """Load seconds (first sample with any step rows minus first sample with a run-one process), seconds per update
    over spans without a new validation, seconds per validation over spans where validations advanced."""
    first_proc = next((s["t"] for s in samples if s["procs"]), None)
    first_step = next((s["t"] for s in samples if (s["runs"][run_id]["steps"] or 0) > 0), None)
    step_rates, val_spans = [], []
    for a, b in zip(samples, samples[1:]):
        ra, rb = a["runs"][run_id], b["runs"][run_id]
        if None in (ra["steps"], rb["steps"], ra["validations"], rb["validations"]):
            continue
        dt, ds, dv = b["t"] - a["t"], rb["steps"] - ra["steps"], rb["validations"] - ra["validations"]
        if dv == 0 and ds > 0:
            step_rates.append((dt, ds))
        if dv > 0:
            val_spans.append((dt, dv))
    per_update = sum(dt for dt, _ in step_rates) / sum(ds for _, ds in step_rates) if step_rates else None
    return {"load_seconds": (first_step - first_proc) if first_proc and first_step else None,
            "seconds_per_update_steps_only": per_update,
            "spans_with_validation": len(val_spans),
            "note": "steps.jsonl is flushed every 50 rows, so per-update rates are averaged over flush spans"}


def main(argv):
    if argv[0] == "run-one":
        stage = patch()
        return stage.main(argv)
    _, spec_path, spec_sha, seconds = argv
    stage = patch()
    spec = json.loads(Path(spec_path).read_bytes())
    samples_path = Path(spec["batch_output_dir"]).parent / "BENCH_SAMPLES.jsonl"
    stop = threading.Event()
    thread = threading.Thread(target=sampler, args=(spec, samples_path, stop), daemon=True)
    thread.start()
    started = time.monotonic()
    code = stage.main(["batch", "--spec", spec_path, "--spec-sha256", spec_sha,
                       "--supervised-deadline", str(time.monotonic() + float(seconds))])
    stop.set()
    thread.join(15)
    import a4_detached_supervisor_v14 as sup
    from formal_s6_diag_record_v1 import diagnostic_gates
    batch = Path(spec["batch_output_dir"])
    result = json.loads((batch / "batch_result.json").read_bytes()) if (batch / "batch_result.json").exists() else None
    samples = [json.loads(x) for x in samples_path.read_text().splitlines() if x.strip()]
    report = {"schema": "skillformer_bench241_v1", "scheduler_exit": code, "seconds": round(time.monotonic() - started, 1),
              "batch_result": result, "runs": {}, "samples": len(samples)}
    for entry in spec["runs"]:
        run_root = Path(entry["output_dir"]).parent
        row = {"phases": phases(samples, entry["run_id"])}
        try:
            row["class"] = sup.classify_run(run_root, (result or {}).get("runs", {}).get(entry["run_id"], {}).get("status"),
                                            spec["run_heads"][entry["run_id"]])
        except Exception as exc:  # report, do not hide
            row["classify_error"] = "%s: %s" % (type(exc).__name__, str(exc)[:500])
        provenance = run_root / "training" / "provenance.json"
        if provenance.exists():
            value = json.loads(provenance.read_bytes())
            res = value["result"]
            diag_rows = [json.loads(x) for x in (run_root / "training/diagnostics/diagnostics.jsonl").read_text().splitlines()]
            step0 = diag_rows[0]["V0_ADE"]
            row.update(peak_allocated_mib=value.get("peak_allocated_bytes", 0) // (1 << 20),
                       peak_reserved_mib=value.get("peak_reserved_bytes", 0) // (1 << 20),
                       training_seconds=res["training_seconds"], total_worker_seconds=value["total_worker_seconds"],
                       seconds_per_update=res["training_seconds"] / res["actual_updates"],
                       best_V0_ADE=res["best_V0_ADE"], step0_V0=step0, rescaled=res["gradient_norm_rescaled_count"],
                       gate=diagnostic_gates(step0, res["validations"], res["actual_updates"], SANITY_UPDATES,
                                             res["gradient_norm_rescaled_count"], 0, True))
        failure = run_root / "training/prefix/failure_record.json"
        if failure.exists():
            record = json.loads(failure.read_bytes())
            row["failure"] = {k: record.get(k) for k in ("phase", "error", "last_completed_update")}
        for log in sorted(run_root.glob("child_a*_stderr.bin")):
            row.setdefault("child_stderr_tail", {})[log.name] = log.read_bytes()[-2000:].decode("utf-8", "replace")
        report["runs"][entry["run_id"]] = row
    out = Path(spec["batch_output_dir"]).parent / "BENCH_REPORT.json"
    out.write_text(json.dumps(report, indent=1, sort_keys=True, default=str), encoding="utf-8")
    print(json.dumps(report, sort_keys=True, default=str)[:200000])
    return 0 if code == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
