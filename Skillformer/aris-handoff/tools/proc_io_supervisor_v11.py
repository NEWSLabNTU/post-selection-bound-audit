"""Supervisor v11: v10 accounting with the V0-only rchar x1.1 limit."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUPERVISOR_V10_SHA256 = "8c4061c13b21385075d5c70f4a7b7aa7af7146513554ef4ab9419500133ad154"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned supervisor-v11 dependency differs: " + Path(path).name)
    module = types.ModuleType(name); module.__file__ = str(path); module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


formula = load_exact("_skillformer_formula_v5_for_supervisor_v11",
                     HERE / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
_v10 = load_exact("_skillformer_supervisor_v10_for_v11",
                  HERE / "proc_io_supervisor_v10.py", SUPERVISOR_V10_SHA256)


def supervise(role, command, record, output_root, work_root, shard_bytes, map_bytes,
              max_records, output_bytes_limit, poll_seconds=0.1,
              term_grace_seconds=5.0, residual_grace_seconds=2.0,
              kill_grace_seconds=2.0):
    _v10.rchar_formula.rchar_limit_bytes = lambda shard, map_size, records: (
        formula.rchar_limit_bytes(role, shard, map_size, records))
    _v10.RCHAR_FORMULA_VERSION = formula.FORMULA_VERSION
    original_upgrade = _v10._upgrade_receipt

    def upgrade(record_path, records):
        original_upgrade(record_path, records)
        path = Path(record_path)
        value = json.loads(path.read_bytes())
        value["rchar_formula_version"] = formula.FORMULA_VERSION
        value["rchar_limit_role"] = role
        value["limit_derivation"]["rchar"] = formula.derivation_text(role)
        pending = path.with_name(path.name + ".v11.pending")
        _v10.require(not os.path.lexists(pending), "v11 receipt pending path already exists")
        raw = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode("utf-8")
        with open(pending, "xb") as handle:
            handle.write(raw); handle.flush(); os.fsync(handle.fileno())
        os.replace(pending, path)

    _v10._upgrade_receipt = upgrade
    try:
        return _v10.supervise(command, record, output_root, work_root, shard_bytes,
                              map_bytes, max_records, output_bytes_limit, poll_seconds,
                              term_grace_seconds, residual_grace_seconds,
                              kill_grace_seconds)
    finally:
        _v10._upgrade_receipt = original_upgrade


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=("D0", "V0", "A"), required=True)
    for name in ("record", "output-root", "work-root"):
        parser.add_argument("--" + name, required=True)
    for name in ("shard-bytes", "map-bytes", "max-records", "output-bytes-limit"):
        parser.add_argument("--" + name, type=int, required=True)
    parser.add_argument("--poll-seconds", type=float, default=0.1)
    parser.add_argument("--term-grace-seconds", type=float, default=5.0)
    parser.add_argument("--residual-grace-seconds", type=float, default=2.0)
    parser.add_argument("--kill-grace-seconds", type=float, default=2.0)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    try:
        return supervise(args.role, command, args.record, args.output_root,
                         args.work_root, args.shard_bytes, args.map_bytes,
                         args.max_records, args.output_bytes_limit,
                         args.poll_seconds, args.term_grace_seconds,
                         args.residual_grace_seconds, args.kill_grace_seconds)
    except (_v10.Refused, OSError, ValueError, KeyError, TypeError,
            json.JSONDecodeError) as exc:
        print("REFUSED before v11 receipt became usable: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

