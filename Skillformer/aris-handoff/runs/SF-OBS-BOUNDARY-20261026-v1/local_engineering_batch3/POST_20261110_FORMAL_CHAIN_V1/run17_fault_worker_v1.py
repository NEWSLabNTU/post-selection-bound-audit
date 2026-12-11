# -*- coding: utf-8 -*-
"""Fault-injection wrapper for the real run v17 training worker (test only; 2026-11-14; Codex P1 round 2 blocking
item 1, finding 5).

formal_data_supervisor_v3.bounded_call starts the worker in a *spawned* child, so patches made in the test process
never reach it. The test points run v17's module attribute `training_worker` at `fault_worker` (an importable,
picklable function); the parent's real supervise_and_accept / bounded_call then spawn this function, which applies
exactly one controlled fault inside the child and calls the real formal_training_run_v17.training_worker. Nothing
else is replaced except the two data sources a CPU test cannot have:
- formal_native_model_v2.native_types -> the captured native sources (test_raw_stab_diag_wsl_v1.native_namespace, the
  same bytes the trainer tests use);
- run v17's load_d0_v0 -> small synthetic D0/V0 (40 and 6 records, the trainer tests' records()) with record_ids and
  recheck().
Real: preload checks, reserve check, the guarded budget check, trainer v8 with the real model, DiagnosticRecorder,
PrefixWriter, failure records, checkpoint/provenance publication.

Faults (scope["_test_fault"]):
- "none": no fault (control: the run must complete);
- "post_training_budget": the budget check raises the registered budget message at the first check after train_s6
  returned (the round-1 example: before provenance exists);
- "recorder_close": DiagnosticRecorder.close completes its real close, then raises OSError (disk full);
- "after_publication": the budget check raises once provenance.json is published (failure after product
  publication);
- "slow_checks": every budget check first sleeps 1 s (real time, real deadlines), with WORKER_RESERVE_SECONDS set to
  scope["_test_reserve"]: the soft budget fires while the parent's hard deadline is still ahead.
"""
from __future__ import annotations

import time
from pathlib import Path
from unittest.mock import patch

BUDGET = "training time budget exceeded"
FAULTS = ("none", "post_training_budget", "recorder_close", "after_publication", "slow_checks")


def datasets():
    import torch
    import test_raw_stab_diag_wsl_v1 as base

    class Rows(base.IdList):
        def recheck(self):
            return None

    g = torch.Generator().manual_seed(13)
    d0_t, v0_t = torch.randn(40, 30, 2, generator=g) * 10, torch.randn(6, 30, 2, generator=g) * 10
    return {"D0": (Rows(base.records(40, 11), "d"), d0_t), "V0": (Rows(base.records(6, 12), "v"), v0_t)}


def fault_worker(scope, deadline):
    import formal_native_model_v2 as native2
    import formal_s6_diag_record_v1 as recorder_module
    import formal_s6_train_v8 as trainer8
    import formal_training_run_v17 as run17
    import test_raw_stab_diag_wsl_v1 as base
    from formal_data_boundary_v5 import BoundaryError

    fault = scope["_test_fault"]
    if fault not in FAULTS:
        raise ValueError("unknown test fault " + str(fault))
    output = Path(scope["output"])
    state = {"trained": False}
    real_check, real_train, real_close = run17.check_budget, trainer8.train_s6, recorder_module.DiagnosticRecorder.close

    def check_budget(deadline_, expires_at):
        if fault == "slow_checks":
            time.sleep(1.0)
        if fault == "post_training_budget" and state["trained"]:
            raise BoundaryError(BUDGET)
        if fault == "after_publication" and (output / "provenance.json").exists():
            raise BoundaryError(BUDGET)
        return real_check(deadline_, expires_at)

    def train_s6(*args, **kwargs):
        value = real_train(*args, **kwargs)
        state["trained"] = True
        return value

    def close(self):
        real_close(self)
        raise OSError(28, "No space left on device")

    data = datasets()
    namespace = base.native_namespace()  # built with the real native_types BEFORE it is patched (it calls it)
    patches = [patch.object(native2, "native_types", lambda *a, **k: namespace),
               patch.object(run17, "load_d0_v0", lambda scope_: data),
               patch.object(run17, "check_budget", check_budget), patch.object(trainer8, "train_s6", train_s6)]
    if fault == "recorder_close":
        patches.append(patch.object(recorder_module.DiagnosticRecorder, "close", close))
    if fault == "slow_checks":
        patches.append(patch.object(run17, "WORKER_RESERVE_SECONDS", scope["_test_reserve"]))
    for item in patches:
        item.start()
    try:
        return run17.training_worker(scope, deadline)
    finally:
        for item in reversed(patches):
            item.stop()
