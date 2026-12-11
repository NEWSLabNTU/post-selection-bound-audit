"""Batch builder v4 wired to driver v13 and worker v13.

The complete v2 builder remains unchanged.  This adapter pins and injects the
review candidate driver/worker while preserving frozen roles, reports, ledger,
output limits and request construction.  It generates local artifacts only.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
BUILDER_V2_SHA256 = "054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305"
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
WORKER_V13_SHA256 = "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"


def _load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned batch-builder dependency SHA-256 mismatch: %s" % Path(path).name)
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


driver = _load_exact("_skillformer_scaleout_driver_v13_for_builder_v4",
                     _HERE / "formal_scaleout_driver_v13.py", DRIVER_V13_SHA256)
worker = _load_exact("_skillformer_scaleout_worker_v13_for_builder_v4",
                     _HERE / "formal_scaleout_remote_worker_v13.py", WORKER_V13_SHA256)
_v2 = _load_exact("_skillformer_scaleout_batch_builder_v2_pinned_for_v4",
                  _HERE / "formal_scaleout_batch_builder_v2.py", BUILDER_V2_SHA256)
_v2.driver = driver
_v2.worker = worker
for _name in dir(_v2):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v2, _name))

build = _v2.build
new_role_ledger = _v2.new_role_ledger


def main(argv=None):
    return _v2.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

