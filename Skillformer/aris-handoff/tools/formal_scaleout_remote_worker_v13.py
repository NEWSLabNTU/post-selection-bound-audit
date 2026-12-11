"""Remote worker v13 with bounded wait-and-resample resource gates.

Version 12 remains unchanged.  This adapter preserves its rchar-v4 formula,
request validation, extraction wrapper, receipts, warning whitelist and all
threshold values.  A hard-gate miss is now a waiting sample rather than an
immediate refusal.  Every sample is retained; extraction is released only
after the existing consecutive-start condition is met by samples that pass
both the hard and conservative gates.  The existing 1,800 second monotonic
wait limit still binds both failure and success, before any attempt directory
or data access is created.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
WORKER_V12_SHA256 = "e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned scale-out worker dependency SHA-256 mismatch: %s" % Path(path).name)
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
    "_skillformer_formal_scaleout_remote_worker_v12_pinned_for_v13",
    _HERE / "formal_scaleout_remote_worker_v12.py", WORKER_V12_SHA256)
for _name in dir(_v12):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v12, _name))


def wait_for_gate(check_start, cutoff, now_fn, mono_fn, sleep_fn, pressure_fn, samples=None):
    """Wait for the unchanged release condition while preserving every sample."""
    samples = [] if samples is None else samples
    begun, consecutive = mono_fn(), 0
    gate_deadline = begun + GATES["max_gate_wait_seconds"]
    while True:
        check_start("before gate passed")
        require(mono_fn() < gate_deadline, "server resource gate wait limit reached")
        sample = pressure_fn()
        sample_time = now_fn()
        hard, conservative = gate_flags(sample)
        samples.append({"at_utc": sample_time.isoformat(), **sample,
                        "hard_pass": hard, "conservative_pass": conservative})
        # Checked before accepting a pass, so the wait limit binds success too.
        now_mono = mono_fn()
        require(now_mono < gate_deadline, "server resource gate wait limit reached")
        consecutive = consecutive + 1 if hard and conservative else 0
        if consecutive >= GATES["consecutive_start_samples"]:
            return samples
        sleep_fn(min(GATES["sample_interval_seconds"], gate_deadline - now_mono,
                     max(0.0, (cutoff - sample_time).total_seconds())))


# v12's exported run is the v11 function and resolves globals in that pinned
# module.  Replace only the gate function and bind runtime identity to v13.
_v12.wait_for_gate = wait_for_gate
_v12._v11.wait_for_gate = wait_for_gate
_v12._v11.__file__ = __file__
run = _v12._v11.run


def main(argv=None):
    return _v12._v11.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

