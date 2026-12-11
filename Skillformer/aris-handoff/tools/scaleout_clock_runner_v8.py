"""Short-root job-agnostic clock runner paired with gate v7.

Pinned runner v6 still performs the unchanged single date action. Public
policy-copy/test-root routing replaces test-time mutation of module globals.
"""
from __future__ import annotations

import hashlib
import sys
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUNNER_V6_SHA256 = "d1169459b03982564e94b794f98558351afe3c2f4fd5dd4452e10941ef48d817"
GATE_SHA256 = "57d838a058f8da9c1601be32721778433779ae7f7b595acd2e54e856451ebee7"
RECORDS_BASE = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" / "CLOCK_GENERIC_V1")
REQUEST = (HERE.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "POST_20261103_CLOCK_GENERIC_COEXISTENCE_V1" /
           "REUSABLE_SERVER_CLOCK_MEASUREMENT_REQUEST_V4_DRAFT.md")
GATE = HERE / "update_scaleout_clock_gate_v7.py"


def _load_exact(path, wanted_sha, name):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != wanted_sha:
        raise RuntimeError("pinned dependency SHA-256 mismatch: " + path.name)
    module = types.ModuleType(name)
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


_v6 = _load_exact(HERE / "scaleout_clock_runner_v6.py",
                  RUNNER_V6_SHA256,
                  "_skillformer_clock_runner_v6_pinned_for_v8")
_gate = _load_exact(GATE, GATE_SHA256, "_skillformer_generic_clock_gate_v7_for_runner_v8")
_base = _v6._base


def validate_mainline_facts(approval):
    try:
        _gate.validate_coexistence(approval)
    except (_gate.Refused, OSError, ValueError, KeyError, TypeError) as exc:
        raise _base.Refused(str(exc)) from exc


_base.RECORDS_BASE = RECORDS_BASE
_base.REQUEST = REQUEST
_base.GATE = GATE
_base.validate_mainline_facts = validate_mainline_facts
_base.__file__ = __file__
_base._v2.__file__ = __file__


def __getattr__(name):
    return getattr(_v6, name)


def configure(entry_name, record_root):
    return _v6.configure(entry_name, record_root)


def run():
    return _v6.run()


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry")
    parser.add_argument("record_root", type=Path)
    parser.add_argument("action", choices=["clock-measure"])
    parser.add_argument("--policy", type=Path, default=_gate.REAL_POLICY)
    parser.add_argument("--test-records-base", type=Path)
    args = parser.parse_args(argv)
    try:
        selected = _gate.select_records_base(args.test_records_base, args.policy)
        _base.RECORDS_BASE = selected
        _base._v2.POLICY = args.policy
        configure(args.entry, args.record_root)
        summary = run()
    except (_base.Refused, _gate.Refused, OSError, ValueError, KeyError, TypeError, ImportError,
            AttributeError, UnicodeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    print(_base.json.dumps({"status": summary["status"]}, sort_keys=True))
    return 0 if summary["status"] == "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
