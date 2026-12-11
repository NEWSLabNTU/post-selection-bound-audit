# -*- coding: utf-8 -*-
"""Test-only worker stubs for package 2c (importable by a spawn child; never used by an action)."""
from __future__ import annotations

import time


def sleeping_worker(scope, deadline):
    """Outlives any test deadline: the REAL bounded_call must end it and the parent must publish nothing."""
    time.sleep(120)
    return {"status": "CANDIDATE_WRITTEN"}


class Head:
    """The first n records of a REAL InputSequence (declared slice)."""

    def __init__(self, seq, n):
        self.seq, self.n = seq, n

    def __len__(self):
        return self.n

    def __getitem__(self, item):
        assert isinstance(item, slice)
        return self.seq[slice(*item.indices(self.n))]


def route_worker(scope, deadline):
    """The REAL enf_worker in the spawn child with the declared test patches: device cpu, no GPU reservation, V0 = the
    first 8 records of the REAL InputSequence (the pairing load_targets is skipped). P2C_ROUTE_MODE selects: ok;
    fail (raises before any output); alluneval (every target build raises); malformed (a report row removed after the
    worker wrote it); big (the report padded past the 64 KiB receipt cap after the worker wrote it)."""
    import json
    import os
    from pathlib import Path
    import formal_data_load_v5 as load
    import formal_enf_eval_v1 as enf
    from formal_data_boundary_v5 import canonical, digest
    mode = os.environ["P2C_ROUTE_MODE"]
    real = load.InputSequence
    load.InputSequence = lambda *args, **kwargs: Head(real(*args, **kwargs), 8)
    load.load_targets = lambda *args, **kwargs: None
    enf.DEVICE = "cpu"
    enf.reserve_gpu = lambda *args, **kwargs: None
    if mode == "fail":
        raise RuntimeError("test: E-nf worker failure")
    if mode == "alluneval":
        def builder(scope_, ns, config, device):
            def build(target, raw):
                raise RuntimeError("test: every target unevaluable")
            return build
        enf.model_builder = builder
    candidate = enf.enf_worker(scope, deadline)
    if mode in ("malformed", "big"):
        path = Path(scope["output"]) / enf.REPORT_NAME
        report = json.loads(path.read_bytes())
        if mode == "malformed":
            report["rows"].pop(sorted(report["rows"])[0])
        else:
            report["device"] = "x" * (70 << 10)
        raw = canonical(report)
        path.write_bytes(raw)
        candidate = dict(candidate, report_sha256=digest(raw))
    return candidate


ROUTE_SERVER = r"""
import json, os, sys, time
from pathlib import Path
bundle, task, mode, p2c = sys.argv[1:5]
sys.path[:0] = [bundle]
sys.path.append(p2c)
os.environ["P2C_ROUTE_MODE"] = mode
import a4_remote_stage_v21 as stage
spec = json.loads((Path(task) / "task_spec.json").read_bytes())
stage.load_closure(spec)
scope, entry = stage.run_scope(spec, 0)
Path(entry["output_dir"]).parent.mkdir(parents=True, exist_ok=False)  # as the scheduler at admission (declared)
import formal_enf_eval_v1 as enf
assert Path(enf.__file__).parent == Path(bundle), "the E-nf entry was not imported from the bundle"
import p2c_worker_stub_v1 as stub
cap = scope["request"]["limits"]["gpu_memory_cap_mib"]
scope.update(gpu_startup_observation={"decision": "PASS", "cap_mib": cap},
             gpu_evidence_dir=str(Path(entry["output_dir"]).parent / "gpu_checks_a1"), gpu_lock_path=None)
enf.enf_worker = stub.route_worker
try:
    result = enf.supervise_and_accept_enf(scope, time.monotonic() + 1800)
    print(json.dumps({"status": "COMPLETE", "result": result}))
except BaseException as exc:
    print(json.dumps({"status": "FAILED", "error": "%s: %s" % (type(exc).__name__, str(exc)[:500])}))
"""
