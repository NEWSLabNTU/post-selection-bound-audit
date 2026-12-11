"""Driver v14: v13 gates with the V0-only rchar x1.1 formula."""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVER_V13_SHA256 = "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned driver-v14 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


formula = load_exact("_skillformer_rchar_formula_v5_for_driver_v14",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
_v13 = load_exact("_skillformer_driver_v13_for_v14",
                  HERE / "formal_scaleout_driver_v13.py", DRIVER_V13_SHA256)
_old_derive = _v13._v12.derive_limits


def derive_limits(role, max_records, shard_bytes, map_bytes):
    limits = dict(_old_derive(role, max_records, shard_bytes, map_bytes))
    limits["rchar_limit"] = formula.rchar_limit_bytes(
        role, shard_bytes, map_bytes, limits["max_records"])
    return limits


_v13._v12.derive_limits = derive_limits
_v13._v12._v11.derive_limits = derive_limits
_v13._v12._v11.__file__ = __file__
run_batch = _v13._v12._v11.run_batch


def __getattr__(name):
    return getattr(_v13, name)

