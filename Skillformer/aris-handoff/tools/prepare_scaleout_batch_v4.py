"""Prepare lexicographically ordered v13 scale-out bundles.

v3 remains unchanged.  v4 pins builder v5, so every future generated bundle
uses lexical parent order while retaining the reviewed v13 driver and waiting
control-upload gate.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREPARER_V1_SHA256 = "206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3"
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
CONTROL_GATE_V2_SHA256 = "16cb9a0b03a0cc9249dff9fefbf9fd59f34882560bf3a14cb9816d6495416211"
# Filled after builder v5 is created; this is a fixed source pin, not runtime input.
BUILDER_V5_SHA256 = "a7b1614f29af314fc58711940e68b61281f2ed221bf1583a1e5e6793dd61d2cd"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned batch-preparer dependency SHA-256 mismatch: %s" %
                           Path(path).name)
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


control_gate = _load_exact(
    "_skillformer_control_upload_gate_v2_for_preparer_v4",
    HERE / "formal_control_upload_gate_v2.py", CONTROL_GATE_V2_SHA256)
driver = _load_exact(
    "_skillformer_scaleout_driver_v13_for_preparer_v4",
    HERE / "formal_scaleout_driver_v13.py", DRIVER_V13_SHA256)
builder = _load_exact(
    "_skillformer_batch_builder_v5_for_preparer_v4",
    HERE / "formal_scaleout_batch_builder_v5.py", BUILDER_V5_SHA256)
_v1 = _load_exact(
    "_skillformer_batch_preparer_v1_pinned_for_v4",
    HERE / "prepare_scaleout_batch_v1.py", PREPARER_V1_SHA256)
_v1.builder = builder
_v1.driver = driver
_v1.WORK = driver.transport.WORK
_v1.PRESSURE = control_gate.PRESSURE_WAIT

for _name in dir(_v1):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v1, _name))

prepare = _v1.prepare


def main(argv=None):
    return _v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
