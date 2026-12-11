"""Prepare a v12/v10 scale-out batch locally; v1 remains unchanged.

This wrapper uses builder v3 and driver v12, retaining the v1 upload-script,
ledger and local-only behavior.  It supports isolated ``python -I -B`` startup.
"""
from __future__ import annotations

import importlib
import importlib.util
import sys
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
builder = importlib.import_module("formal_scaleout_batch_builder_v3")
driver = importlib.import_module("formal_scaleout_driver_v12")
_SPEC = importlib.util.spec_from_file_location("prepare_scaleout_batch_v1_pinned", _HERE / "prepare_scaleout_batch_v1.py")
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError("cannot load the pinned v1 batch preparer")
_v1 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_v1)
_v1.builder = builder
_v1.driver = driver
_v1.WORK = driver.transport.WORK
for _name in dir(_v1):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v1, _name))

prepare = _v1.prepare


def main(argv=None):
    return _v1.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
