# -*- coding: utf-8 -*-
"""Server-side sanity mini-batch for the diagnostic batch chain (test only; never a registered run). v2: 2 runs.

It runs the real chain on real D0/V0: stage v17 scheduler, diagnostic gate v1, run v15, trainer v6, native v4 and
recorder v1, with the authentic loaders and the accepted codec-1. Only this harness changes anything, and only in
its own processes:
- `formal_diag_calibration_run_v1.UPDATES` = SANITY_UPDATES (horizon 200, 20 validations), and the recorder block
  cadences (diagnostics every 50, rolling snapshot every 100);
- the batch size: 2 runs (L raw seed 1001, Q output_only seed 1001) instead of the 18-run grid; every run is
  still gated by the real `run_scope`;
- `stage.REVIEWED`: only the six placeholders (`@...`) are filled with the uploaded files' SHAs. Every other pin
  must equal the stage's own literal.

Children are started by the real scheduler as `python -I -B <this harness> run-one ...`, so each child applies the
same patches before the stage's own `main`. Afterwards supervisor v14's `classify_run` classifies each run from
its files, and the amendment's per-run gates (`diagnostic_gates`) are evaluated on the 200-update curves. The
report goes to SANITY_REPORT.json in the task root.
usage: python -I -B server_diag_sanity_v1.py main <spec> <spec_sha256> <deadline_seconds>
       python -I -B server_diag_sanity_v1.py run-one <stage args...>
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SANITY_UPDATES = 200
SANITY_RUNS = 2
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
        if len(runs) != SANITY_RUNS or spec.get("max_parallel") != 3:
            raise ValueError("sanity batch shape differs")
        caps = set()
        for index in range(len(runs)):
            scope, _ = stage.run_scope(spec, index)
            caps.add(scope["request"]["limits"]["gpu_memory_cap_mib"])
        if len(caps) != 1:
            raise ValueError("sanity runs must share one cap")
        return caps.pop()
    stage.check_batch = check_batch
    return stage


def main(argv):
    if argv[0] == "run-one":
        stage = patch()
        return stage.main(argv)
    _, spec_path, spec_sha, seconds = argv
    stage = patch()
    started = time.monotonic()
    code = stage.main(["batch", "--spec", spec_path, "--spec-sha256", spec_sha,
                       "--supervised-deadline", str(time.monotonic() + float(seconds))])
    spec = json.loads(Path(spec_path).read_bytes())
    import a4_detached_supervisor_v14 as sup
    from formal_s6_diag_record_v1 import diagnostic_gates
    batch = Path(spec["batch_output_dir"])
    result = json.loads((batch / "batch_result.json").read_bytes()) if (batch / "batch_result.json").exists() else None
    report = {"schema": "skillformer_diag_batch_sanity_v1", "scheduler_exit": code,
              "seconds": round(time.monotonic() - started, 1), "batch_result": result, "runs": {}}
    for entry in spec["runs"]:
        run_root = Path(entry["output_dir"]).parent
        row = {}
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
                       ordinary_clip_count=res["ordinary_clip_count"], diagnostic_files=res.get("diagnostic_files"),
                       gate=diagnostic_gates(step0, res["validations"], res["actual_updates"], SANITY_UPDATES,
                                             res["gradient_norm_rescaled_count"], 0, True),
                       diag_kinds=sorted({r["kind"] for r in diag_rows}),
                       d0_record_ids=diag_rows[0].get("d0_record_ids"))
        failure = run_root / "training/prefix/failure_record.json"
        if failure.exists():
            record = json.loads(failure.read_bytes())
            row["failure"] = {k: record.get(k) for k in ("phase", "error", "last_completed_update")}
            row["failure_detail"] = record.get("failure_detail")
        for log in sorted(run_root.glob("child_a*_stderr.bin")):
            row.setdefault("child_stderr_tail", {})[log.name] = log.read_bytes()[-3000:].decode("utf-8", "replace")
        report["runs"][entry["run_id"]] = row
    out = Path(spec["batch_output_dir"]).parent / "SANITY_REPORT.json"
    out.write_text(json.dumps(report, indent=1, sort_keys=True, default=str), encoding="utf-8")
    print(json.dumps(report, sort_keys=True, default=str)[:200000])
    return 0 if code == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
