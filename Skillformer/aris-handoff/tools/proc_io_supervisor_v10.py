"""Supervisor v10: v9 accounting with the adopted max-record rchar term.

The v9 process accounting, bounded cleanup, residual checks and physical-read
formula are reused unchanged.  v10 requires ``--max-records`` and atomically
upgrades the completed v9 receipt to schema v6 so the formula input and exact
derivation are auditable.  It also starts under ``python -I -B``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import sys
import types
from pathlib import Path


_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
RCHAR_FORMULA_V4_SHA256 = "ceb1e253648d410ae567c7c006541b7aa0b8c5733681c48d8cb0ea3d79c954a6"
SUPERVISOR_V9_SHA256 = "16b4fb056aedcc2d3e8b1d9a34d8d97f048a84bf70aa53a617fbed57569f8ffe"


def _verified_bytes(path, expected):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("pinned supervisor dependency SHA-256 mismatch: %s" % Path(path).name)
    return data


def _load_exact(name, path, expected):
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


_prior_formula = sys.modules.get("formal_rchar_formula_v4")
rchar_formula = _load_exact(
    "formal_rchar_formula_v4", _HERE / "formal_rchar_formula_v4.py",
    RCHAR_FORMULA_V4_SHA256)
try:
    _v9 = _load_exact(
        "_skillformer_proc_io_supervisor_v9_pinned",
        _HERE / "proc_io_supervisor_v9.py", SUPERVISOR_V9_SHA256)
finally:
    if _prior_formula is None:
        sys.modules.pop("formal_rchar_formula_v4", None)
    else:
        sys.modules["formal_rchar_formula_v4"] = _prior_formula
for _name in dir(_v9):
    if not _name.startswith("__"):
        globals().setdefault(_name, getattr(_v9, _name))

RCHAR_RECORD_TERM_BYTES = rchar_formula.RECORD_TERM_BYTES_PER_MAX_RECORD
RCHAR_FORMULA_VERSION = rchar_formula.FORMULA_VERSION


def derived_limits(shard_bytes, map_bytes, max_records, output_bytes_limit):
    require(type(max_records) is int and max_records > 0,
            "positive integer max records required")
    limits = dict(_ORIGINAL_DERIVED_LIMITS(shard_bytes, map_bytes, output_bytes_limit))
    limits["rchar"] = rchar_formula.rchar_limit_bytes(
        shard_bytes, map_bytes, max_records)
    return limits


_ORIGINAL_DERIVED_LIMITS = _v9.derived_limits


def _upgrade_receipt(record, max_records):
    path = Path(record)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and not path.is_symlink(),
            "v9 receipt is not a regular non-symlink file")
    raw = path.read_bytes()
    require(len(raw) <= (8 << 20), "v9 receipt exceeds the v10 upgrade bound")
    value = json.loads(raw)
    require(value.get("schema") == "skillformer_proc_io_supervisor_receipt_v5",
            "v9 receipt schema differs before v10 upgrade")
    value["schema"] = "skillformer_proc_io_supervisor_receipt_v6"
    value["max_records"] = max_records
    value["rchar_formula_version"] = RCHAR_FORMULA_VERSION
    value["limit_derivation"]["rchar"] = (
        "4 * (shard_bytes + map_bytes) + fixed 512 MiB environment allowance "
        "+ 12 MiB * pre-run-fixed max_records"
    )
    pending = path.with_name(path.name + ".v10.pending")
    require(not os.path.lexists(pending), "v10 receipt pending path already exists")
    data = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
    with open(pending, "xb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(pending, path)


def supervise(command, record, output_root, work_root, shard_bytes, map_bytes,
              max_records, output_bytes_limit, poll_seconds=0.1,
              term_grace_seconds=5.0, residual_grace_seconds=2.0,
              kill_grace_seconds=2.0):
    _v9.derived_limits = lambda shard, map_size, output: derived_limits(
        shard, map_size, max_records, output)
    result = _v9.supervise(command, record, output_root, work_root, shard_bytes,
                           map_bytes, output_bytes_limit, poll_seconds,
                           term_grace_seconds, residual_grace_seconds,
                           kill_grace_seconds)
    _upgrade_receipt(record, max_records)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--work-root", required=True)
    parser.add_argument("--shard-bytes", type=int, required=True)
    parser.add_argument("--map-bytes", type=int, required=True)
    parser.add_argument("--max-records", type=int, required=True)
    parser.add_argument("--output-bytes-limit", type=int, required=True)
    parser.add_argument("--poll-seconds", type=float, default=0.1)
    parser.add_argument("--term-grace-seconds", type=float, default=5.0)
    parser.add_argument("--residual-grace-seconds", type=float, default=2.0)
    parser.add_argument("--kill-grace-seconds", type=float, default=2.0)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    try:
        return supervise(command, args.record, args.output_root, args.work_root,
                         args.shard_bytes, args.map_bytes, args.max_records,
                         args.output_bytes_limit, args.poll_seconds,
                         args.term_grace_seconds, args.residual_grace_seconds,
                         args.kill_grace_seconds)
    except (Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED before v10 receipt became usable: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
