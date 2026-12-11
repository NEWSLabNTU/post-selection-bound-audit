"""Batch builder v3 wired to driver v12 and worker v12.

The complete v2 builder is reused without changing its frozen-role, stat/map,
ledger or output rules.  Only the versioned modules that derive/validate limits
are replaced.  Exact sibling paths are added explicitly for ``python -I -B``.
"""
from __future__ import annotations

import importlib
import importlib.util
import sys
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
driver = importlib.import_module("formal_scaleout_driver_v12")
worker = importlib.import_module("formal_scaleout_remote_worker_v12")
_SPEC = importlib.util.spec_from_file_location("formal_scaleout_batch_builder_v2_pinned", _HERE / "formal_scaleout_batch_builder_v2.py")
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError("cannot load the pinned v2 batch builder")
_v2 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_v2)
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
