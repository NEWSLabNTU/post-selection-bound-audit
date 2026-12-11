"""Preparer v6: v5 upload ceiling with driver-v14 role-aware rchar limits."""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREPARER_V5_SHA256 = "dff55d049c950f4eec67d07bde41f4c7124afb1c5f7853c74cc35886904f956c"
DRIVER_V14_SHA256 = "9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8"
WORKER_V14_SHA256 = "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned preparer-v6 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


driver = load_exact("_skillformer_driver_v14_for_preparer_v6",
                    HERE / "formal_scaleout_driver_v14.py", DRIVER_V14_SHA256)
worker = load_exact("_skillformer_worker_v14_for_preparer_v6",
                    HERE / "formal_scaleout_remote_worker_v14.py", WORKER_V14_SHA256)
_v5 = load_exact("_skillformer_preparer_v5_for_v6",
                 HERE / "prepare_scaleout_batch_v5.py", PREPARER_V5_SHA256)
_v5._v4.driver = driver
_v5._v4._v1.driver = driver
_v5._v4._v1.WORK = driver.transport.WORK
_v5._v4.builder._v4.driver = driver
_v5._v4.builder._v4.worker = worker
_v5._v4.builder._v4._v2.driver = driver
_v5._v4.builder._v4._v2.worker = worker
_v5.__file__ = __file__
prepare = _v5._v4._v1.prepare


def __getattr__(name):
    return getattr(_v5, name)


def main(argv=None):
    return _v5.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())

