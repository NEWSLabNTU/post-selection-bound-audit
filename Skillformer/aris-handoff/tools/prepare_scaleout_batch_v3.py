"""Prepare future v13 scale-out batches with a waiting control-upload gate.

Versions 1 and 2 remain unchanged.  This adapter uses builder v4/driver v13
and replaces only the generated shell pressure preamble: the existing hard
thresholds are retried for at most 1,800 seconds before the script's first
filesystem write.  Building a batch is local preparation and authorizes no
execution.  No real bundle is generated merely by importing this module.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
PREPARER_V1_SHA256 = "206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3"
BUILDER_V4_SHA256 = "9df515e5c0f756a4dc1e6afba6326cc9eb8ff54322e56ccd97400c1cac6f7282"
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
CONTROL_GATE_V2_SHA256 = "16cb9a0b03a0cc9249dff9fefbf9fd59f34882560bf3a14cb9816d6495416211"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if expected is None or hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned batch-preparer dependency SHA-256 mismatch: %s" % Path(path).name)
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


control_gate = _load_exact("_skillformer_control_upload_gate_v2_for_preparer_v3",
                           _HERE / "formal_control_upload_gate_v2.py",
                           CONTROL_GATE_V2_SHA256)
driver = _load_exact("_skillformer_scaleout_driver_v13_for_preparer_v3",
                     _HERE / "formal_scaleout_driver_v13.py", DRIVER_V13_SHA256)


def _load_after_builder_sha_is_filled():
    builder = _load_exact("_skillformer_batch_builder_v4_for_preparer_v3",
                          _HERE / "formal_scaleout_batch_builder_v4.py", BUILDER_V4_SHA256)
    prior = _load_exact("_skillformer_batch_preparer_v1_pinned_for_v3",
                        _HERE / "prepare_scaleout_batch_v1.py", PREPARER_V1_SHA256)
    prior.builder = builder
    prior.driver = driver
    prior.WORK = driver.transport.WORK
    prior.PRESSURE = control_gate.PRESSURE_WAIT
    return builder, prior


builder = None
_v1 = None


def _initialize():
    global builder, _v1
    if _v1 is None:
        builder, _v1 = _load_after_builder_sha_is_filled()
        for name in dir(_v1):
            if not name.startswith("__"):
                globals().setdefault(name, getattr(_v1, name))
    return _v1


def prepare(*args, **kwargs):
    return _initialize().prepare(*args, **kwargs)


def main(argv=None):
    return _initialize().main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

