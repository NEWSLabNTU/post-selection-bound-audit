"""R03 control-file and role boundary; contract sections 5/12, local batch 1.

Control documents are read once and SHA-checked before any data reader exists.
DB identity uses only an explicitly approved metadata mode, never an implicit
full-file hash (which would itself read future bytes on an input-only path).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA = re.compile(r"[0-9a-f]{64}")
CODE_FILES = ("formal_data_boundary_v3.py", "formal_data_extract_v3.py", "formal_data_load_v3.py",
              "formal_nuplan_source_v3.py", "formal_nuplan_sql_v3.py", "formal_nuplan_processor_v3.py",
              "formal_data_supervisor_v3.py", "formal_time_grid_v3.py")


class BoundaryError(ValueError):
    """Fail closed; control/hash failures occur before any output creation."""


def require(condition, message):
    if not condition:
        raise BoundaryError(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_verified(path, expected):
    require(isinstance(expected, str) and SHA.fullmatch(expected), "invalid expected SHA-256")
    data = Path(path).read_bytes()
    require(digest(data) == expected, "input SHA-256 mismatch: " + str(path))
    return data


def load_controls(entries):
    require(set(entries) == {"policy", "freeze", "parents", "request", "contract"},
            "all five explicit control inputs are required")
    data = {name: read_verified(*entries[name]) for name in sorted(entries)}
    return data, {name: digest(value) for name, value in data.items()}


@dataclass(frozen=True)
class Scope:
    role: str
    parents: tuple
    db_files: tuple
    request: dict
    input_hashes: dict
    expires_at: str

    def check_live(self):
        expiry = datetime.fromisoformat(self.expires_at)
        require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry,
                "data extraction authorization expired")

    def check_db(self, item):
        self.check_live()
        require(item in self.db_files, "DB is outside the approved request")
        path = Path(item["path"])
        info = path.stat()
        require(info.st_size == item["size_bytes"] and info.st_mtime_ns == item["mtime_ns"],
                "approved DB size/mtime changed")
        return path


def validate_frozen_roles(data, hashes):
    """Authenticate shared role controls; each caller still needs its own execution gate."""
    require(all(digest(data[name]) == hashes[name] for name in ("policy", "freeze", "parents", "contract")),
            "control bytes no longer match their authenticated hashes")
    policy, frozen = (json.loads(data[name]) for name in ("policy", "freeze"))
    require(frozen.get("protocol_id") == CONTRACT and frozen.get("allocation_id") == "run03"
            and frozen.get("status") == "FROZEN_BY_EXPLICIT_USER_DECISION", "run03 roles are not frozen")
    require(policy.get("role_freeze", {}).get("sha256") == hashes["freeze"], "policy freeze binding differs")
    require(frozen.get("scientific_contract", {}).get("sha256") == hashes["contract"], "contract binding differs")
    sources = frozen.get("source_files", [])
    require(any(Path(row.get("path", "")).name == "parents.csv" and row.get("sha256") == hashes["parents"]
                for row in sources), "parents CSV is not bound by the independent freeze record")
    rows = list(csv.DictReader(io.StringIO(data["parents"].decode("utf-8-sig"))))
    roles = {row.get("recording_id"): row.get("role") for row in rows}
    require(rows and len(roles) == len(rows), "parent rows are missing or duplicated")
    require(set(frozen.get("roles", {})) == {"D0", "V0", "A", "B"}, "four frozen roles are required")
    require(all(PARENT.fullmatch(name or "") and role in {"D0", "V0", "A", "B"}
                for name, role in roles.items()), "invalid parent/role")
    require(all(sum(role == key for role in roles.values()) == value["parent_logs"]
                for key, value in frozen["roles"].items()), "parent counts differ from the freeze")
    return roles


def validate_tools(request, auth):
    """The existing extraction SHA gate, shared unchanged with every file loader."""
    code_hashes = request.get("code_sha256", {})
    require(set(code_hashes) == set(CODE_FILES) and auth.get("tool_sha256") == code_hashes,
            "exact reviewed execution-code hashes are required")
    for name, expected in code_hashes.items():
        read_verified(Path(__file__).resolve().parent / name, expected)


def validate_scope(data, hashes):
    require(digest(data["request"]) == hashes["request"], "request bytes changed")
    policy, request = (json.loads(data[name]) for name in ("policy", "request"))
    roles = validate_frozen_roles(data, hashes)
    # R03: authorization is operation-specific; old mini/engineering permission is irrelevant.
    auth = policy.get("formal_data_extraction", {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == hashes["request"],
            "no exact extraction authorization")
    require(auth.get("control_sha256") == {key: hashes[key] for key in ("freeze", "parents", "contract")},
            "authorization does not bind the frozen controls")
    require(auth.get("db_identity_mode") == "approved_path_size_mtime_and_log_identity",
            "DB identity/read mode requires a separately approved extraction contract")
    validate_tools(request, auth)
    role = request.get("role")
    require(request.get("contract_id") == CONTRACT and request.get("allocation_id") == "run03",
            "request contract/allocation differs")
    require(role in {"D0", "V0", "A"}, "B and unknown roles are forbidden")
    require(role in auth.get("roles", []), "role not authorized")
    parents = request.get("parent_logs", [])
    require(parents and len(set(parents)) == len(parents) and parents == sorted(parents),
            "explicit sorted unique parent list required")
    require(all(roles.get(parent) == role for parent in parents), "B/out-of-role/unlisted parent rejected")
    require(request.get("targets") is (role in {"D0", "V0"}), "A must be input-only")
    db_files = request.get("db_files", [])
    require(db_files and len({row["path"] for row in db_files}) == len(db_files), "DB paths missing/duplicated")
    for row in db_files:
        require(row.get("parent_log") in parents, "DB parent outside role allowlist")
        path = Path(row["path"])
        require(path.is_absolute() and path.suffix == ".db", "DB path must be explicit absolute .db")
        require(path.stem == row["parent_log"] or path.stem.startswith(row["parent_log"] + "_"),
                "DB filename differs from the approved parent")
        require(type(row.get("size_bytes")) is int and row["size_bytes"] > 0
                and type(row.get("mtime_ns")) is int, "DB metadata is incomplete")
    require({row["parent_log"] for row in db_files} == set(parents), "a requested parent has no DB")
    rows = csv.DictReader(io.StringIO(data["parents"].decode("utf-8-sig")))
    frozen_shards = {row["recording_id"]: int(row["db_shards"]) for row in rows}
    require(all(sum(item["parent_log"] == parent for item in db_files) == frozen_shards[parent]
                for parent in parents), "explicit DB count differs from the frozen whole-parent shard count")
    require(request.get("all_registered_shards_included") is True, "whole-parent shard completeness not attested")
    require(request.get("sampling_rule") == auth.get("sampling_rule")
            and request.get("sampling_rule") == "nearest_grid_v3",
            "sampling rule must be explicitly approved; no implicit timestamp mapping")
    scope = Scope(role, tuple(parents), tuple(db_files), request, hashes, auth.get("expires_at", ""))
    scope.check_live()
    return scope


def load_scope(entries):
    data, hashes = load_controls(entries)
    return validate_scope(data, hashes)


def add_control_arguments(parser):
    for name in ("policy", "freeze", "parents", "request", "contract"):
        parser.add_argument("--" + name, required=True, type=Path)
        parser.add_argument("--" + name + "-sha256", required=True)


def argument_entries(args):
    return {name: (getattr(args, name), getattr(args, name + "_sha256"))
            for name in ("policy", "freeze", "parents", "request", "contract")}


def run(entries):
    scope = load_scope(entries)
    return {"status": "CONTROL_BOUNDARY_VALID", "role": scope.role,
            "parents": len(scope.parents), "DBs": len(scope.db_files),
            "input_sha256": scope.input_hashes, "data_opened": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    add_control_arguments(parser)
    args = parser.parse_args(argv)
    try:
        report = run(argument_entries(args))
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
