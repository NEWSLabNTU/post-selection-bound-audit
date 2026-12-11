"""Isolated-mode entry for the reviewed A-input lidar filter v3.

Version 4 changes only module loading and the report schema label.  The
reviewed v3 implementation and the record-identity canonicalizer are loaded
from exact, pinned sibling bytes without adding the tools directory to
``sys.path``.  Therefore the public CLI also starts under ``python -I``.

No real-data operation is authorized by this module.  It still consumes only
candidate identity metadata and saved timeline summaries; it has no future,
target, DB, map, or numeric-array reader.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


FILTER_V3_SHA256 = "60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1"
BOUNDARY_V3_SHA256 = "4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b"
REPORT_SCHEMA_V4 = "skillformer_a_lidar_filter_report_v4"


def _verified_bytes(path: Path, expected: str) -> bytes:
    data = path.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != expected:
        raise RuntimeError(
            "pinned A-filter dependency SHA-256 mismatch: %s" % path.name)
    return data


def _load_exact(name: str, path: Path, expected: str):
    """Execute exact sibling bytes as *name* without changing ``sys.path``."""
    data = _verified_bytes(path, expected)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(data, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


_TOOLS = Path(__file__).resolve().parent
_prior_boundary = sys.modules.get("formal_data_boundary_v3")
_boundary = _load_exact(
    "formal_data_boundary_v3",
    _TOOLS / "formal_data_boundary_v3.py",
    BOUNDARY_V3_SHA256,
)
try:
    _implementation = _load_exact(
        "_skillformer_formal_a_lidar_filter_v3_pinned",
        _TOOLS / "formal_a_lidar_filter_v3.py",
        FILTER_V3_SHA256,
    )
finally:
    if _prior_boundary is None:
        sys.modules.pop("formal_data_boundary_v3", None)
    else:
        sys.modules["formal_data_boundary_v3"] = _prior_boundary

# The algorithm is the reviewed v3 byte sequence.  Only the emitted schema
# identifies the isolated entry version used to produce a future report.
_implementation.REPORT_SCHEMA = REPORT_SCHEMA_V4


def __getattr__(name):
    return getattr(_implementation, name)


def main(argv=None):
    return _implementation.main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
