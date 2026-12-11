"""Scale-out driver v13 accepting truthful pre-release gate failures.

Version 12 remains unchanged.  This adapter preserves its rchar-v4 limits,
clock/cutoff rules, one-parent execution and ledger state machine.  Worker gate
samples are all retained and their flags are recomputed from the unchanged
thresholds.  Earlier waiting samples may fail; only the final existing
``consecutive_start_samples`` samples that actually release extraction must
pass both the hard and conservative gates.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
DRIVER_V12_SHA256 = "a3d924ad7c95a082730169ec3eada07edfc30ce7aef1fb256bafa194edd57812"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned scale-out driver dependency SHA-256 mismatch: %s" % Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_v12 = _load_exact(
    "_skillformer_formal_scaleout_driver_v12_pinned_for_v13",
    _HERE / "formal_scaleout_driver_v12.py", DRIVER_V12_SHA256)
for _name in dir(_v12):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v12, _name))


def validate_remote_gate_samples(samples):
    require(isinstance(samples, list)
            and len(samples) >= GATE_VALUES["consecutive_start_samples"],
            "worker result lacks the release gate samples")
    required = {"at_utc", "load1", "mem_available_kib", "io_some_avg60",
                "io_full_avg60", "hard_pass", "conservative_pass"}
    for sample in samples:
        require(isinstance(sample, dict) and set(sample) == required
                and isinstance(sample["at_utc"], str) and sample["at_utc"]
                and type(sample["hard_pass"]) is bool
                and type(sample["conservative_pass"]) is bool,
                "server gate sample fields differ")
        hard = (sample["load1"] <= GATE_VALUES["hard_load1_max"]
                and sample["mem_available_kib"] >= GATE_VALUES["mem_available_kib_min"]
                and sample["io_some_avg60"] <= GATE_VALUES["hard_io_some_avg60_max"]
                and sample["io_full_avg60"] <= GATE_VALUES["hard_io_full_avg60_max"])
        conservative = (sample["io_some_avg60"] <= GATE_VALUES["start_io_some_avg60_max"]
                        and sample["io_full_avg60"] <= GATE_VALUES["start_io_full_avg60_max"])
        require(sample["hard_pass"] is hard
                and sample["conservative_pass"] is conservative,
                "server gate sample flags do not match their values")
    count = GATE_VALUES["consecutive_start_samples"]
    release_samples = samples[-count:]
    require(all(sample["hard_pass"] is True
                and sample["conservative_pass"] is True
                for sample in release_samples),
            "final release samples do not pass the unchanged start gates")
    return samples


# v12's run_batch is the v11 function and resolves validation/policy identity
# in that pinned module.
_v12.validate_remote_gate_samples = validate_remote_gate_samples
_v12._v11.validate_remote_gate_samples = validate_remote_gate_samples
_v12._v11.__file__ = __file__
run_batch = _v12._v11.run_batch
load_plan = _v12._v11.load_plan
validate_plan = _v12._v11.validate_plan
build_worker_argv = _v12._v11.build_worker_argv


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 6,
                "usage: formal_scaleout_driver_v13.py PLAN PLAN_SHA POLICY POLICY_SHA ENTRY OUT")
        summary = run_batch(argv[0], argv[1], argv[2], argv[3], argv[4], argv[5])
        print(json.dumps({"status": summary["status"],
                          "accepted": len(summary["accepted_parents"])}, sort_keys=True))
        return 0 if summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" else 2
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

