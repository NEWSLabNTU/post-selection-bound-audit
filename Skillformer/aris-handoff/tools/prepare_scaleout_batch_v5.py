"""Prepare ordered scale-out bundles with a 1 MiB upload-script ceiling.

v4 is byte-pinned and unchanged.  This adapter changes only the preparer's
local transport-size ceiling from 256 KiB to 1 MiB.  The matching runner v4
already enforces the same ceiling.  No load, memory, PSI, disk, read, rchar,
output, timeout, role, ledger or authorization rule is changed.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREPARER_V4_SHA256 = "db231cc9abd8bf5fe837d5c70318cc6d311bb5c308ecf3ecb1b100ac8d2469e9"
MAX_CONTROL_UPLOAD_SCRIPT_BYTES = 1 << 20


def _load_exact():
    path = HERE / "prepare_scaleout_batch_v4.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PREPARER_V4_SHA256:
        raise RuntimeError("pinned batch preparer v4 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_batch_preparer_v4_pinned_for_v5")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[module.__name__] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(module.__name__) is module:
            del sys.modules[module.__name__]
        raise
    return module


_v4 = _load_exact()
_v4._v1.MAX_SCRIPT_BYTES = MAX_CONTROL_UPLOAD_SCRIPT_BYTES
_v4._v1.__file__ = __file__

for _name in dir(_v4):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v4, _name))

prepare = _v4.prepare


def main(argv=None):
    return _v4.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
