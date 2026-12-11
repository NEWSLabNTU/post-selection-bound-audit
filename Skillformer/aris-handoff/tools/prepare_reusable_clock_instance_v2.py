"""Create a bounded-name reusable-clock instance locally; no execution."""
from __future__ import annotations

import hashlib
import re
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREPARER_V1_SHA256 = "b1f6cee4d7914affefa0e75f90716e2a0fce802041786f9bff6852a487fbbad4"
PACKAGE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_FIX_V2")
RECORDS_BASE = PACKAGE / "REUSABLE_CLOCK_RECORDS"
GATE = HERE / "update_scaleout_clock_gate_v4.py"
GATE_SHA256 = "ae1ab23726b11b15d44d7bba7ca2d2c1a9a817d4f7bdf511bb927d77cc1a623b"
RUNNER = HERE / "scaleout_clock_runner_v5.py"
RUNNER_SHA256 = "4d56c5ae4fe00160d9184f4ae8df96957c9489f287ca8fdbcc1fced8ebedb1ab"
REQUEST = PACKAGE / "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V2.md"
REQUEST_SHA256 = "7ba9e26f9ca1cf8970d397527d5171ceaeb1ea6a7ec19d918182378a744007db"
ENTRY_NAME = re.compile(r"scaleout_clock_remeasure_[a-z0-9][a-z0-9_]{0,8}")
MAX_ENTRY_NAME_CHARS = len("scaleout_clock_remeasure_") + 9


def _load_exact():
    path = HERE / "prepare_reusable_clock_instance_v1.py"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PREPARER_V1_SHA256:
        raise RuntimeError("pinned reusable clock preparer v1 SHA-256 mismatch")
    module = types.ModuleType("_skillformer_clock_preparer_v1_pinned_for_v2")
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


_v1 = _load_exact()
_v1.RECORDS_BASE = RECORDS_BASE
_v1.GATE = GATE
_v1.GATE_SHA256 = GATE_SHA256
_v1.RUNNER = RUNNER
_v1.RUNNER_SHA256 = RUNNER_SHA256
_v1.REQUEST = REQUEST
_v1.REQUEST_SHA256 = REQUEST_SHA256
_v1.ENTRY_NAME = ENTRY_NAME
Refused = _v1.Refused
require = _v1.require


def prepare(entry_name):
    require(len(entry_name or "") <= MAX_ENTRY_NAME_CHARS,
            "reusable clock entry name exceeds the fixed length limit")
    return _v1.prepare(entry_name)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 1,
                "usage: prepare_reusable_clock_instance_v2.py ENTRY")
        result = prepare(argv[0])
    except (Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_v1.json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
