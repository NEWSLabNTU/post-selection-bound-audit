"""Retry-batch gate v11: v10 plus one approved retry-record SHA pin.

This adapter is only for a V0 preserved-failure retry batch.  All v10 state
machine, coexistence, locking, result and byte-preservation rules remain in
force.  The init record and resulting policy entry additionally bind the exact
retry approval bytes that driver v16 must consume.
"""
from __future__ import annotations

import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
GATE_V10_SHA256 = "be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b"
EXTRA_KEY = "approved_retry_approval_sha256"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned gate-v11 dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


_v10 = load_exact("_skillformer_batch_gate_v10_for_v11",
                  HERE / "update_execution_policy_gate_v10.py", GATE_V10_SHA256)
_base = _v10._base
Refused = _base.Refused
require = _base.require

_base.INIT_KEYS = frozenset(set(_base.INIT_KEYS) | {EXTRA_KEY})
_original_validate_entry = _base.validate_entry


def validate_entry(entry):
    actions = _original_validate_entry(entry)
    require(_base.valid_sha(entry.get(EXTRA_KEY)),
            "retry approval SHA-256 is absent from the policy entry")
    return actions


_base.validate_entry = validate_entry
_base.AUDIT_SCHEMA = "skillformer_policy_batch_gate_audit_v4_retry_pin"
_base.__file__ = __file__


def __getattr__(name):
    return getattr(_base, name)


def run(argv=None):
    return _base.run(argv)


def main():
    try:
        return run()
    except (Refused, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
