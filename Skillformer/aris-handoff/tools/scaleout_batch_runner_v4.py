"""Scale-out runner v4 with a 1 MiB control-upload transport ceiling.

v3 is byte-pinned and unchanged.  The sole behavioral change is
``MAX_SCRIPT_BYTES = 1 MiB`` in the delegated control-upload path.  This is a
local transport payload-size ceiling; it does not alter load, memory, PSI,
read, rchar, output, timeout or any other resource/authorization threshold.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V3_SHA256 = "b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c"
MAX_CONTROL_UPLOAD_SCRIPT_BYTES = 1 << 20


def _load_exact():
    path = HERE / "scaleout_batch_runner_v3.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != RUNNER_V3_SHA256:
        raise RuntimeError("pinned scale-out runner v3 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_scaleout_batch_runner_v3_pinned_for_v4")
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


_v3 = _load_exact()
_v3._v1.MAX_SCRIPT_BYTES = MAX_CONTROL_UPLOAD_SCRIPT_BYTES
_v3._v1.__file__ = __file__


def __getattr__(name):
    return getattr(_v3, name)


def main(argv=None):
    return _v3.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
