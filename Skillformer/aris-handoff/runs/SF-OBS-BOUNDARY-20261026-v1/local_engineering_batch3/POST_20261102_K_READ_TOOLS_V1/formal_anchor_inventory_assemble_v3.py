"""Provenance bridge into the reviewed anchor inventory assembler v1.

The row, grid-certificate, completeness, and output checks are delegated to an
exact-SHA pinned copy of assembler v1.  Version 3 adds a separate D2 lidar-proxy provenance mode.
Version 2 added one truthful input mode:
the D1 authenticated D0/V0 adapter may declare that it read server files,
identity arrays, and exclusions.  It is accepted only for FULL_TIME_RULE.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import sys
import time
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_anchor_inventory_assemble_action_v3"
ADAPTER_MODE = "D1_AUTHENTICATED_D0_V0_ARRAY_AND_EXCLUSION_ADAPTER_V1"
PROXY_MODE = "D2_AUTHENTICATED_METADATA_LIDAR_PROXY_V1"
SYNTHETIC_MODE = "SYNTHETIC_OR_PRENORMALIZED_METADATA_ONLY"
SHA = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
ASSEMBLER_V1_SHA256 = "7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b"


class Refused(ValueError):
    """Fail-closed bridge or pinned-v1 validation error."""


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def plain(path, expected, maximum, label):
    require(isinstance(expected, str) and SHA.fullmatch(expected),
            label + " SHA-256 differs")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            label + " must be an absolute regular non-symlink file")
    require(path.stat().st_size <= maximum, label + " exceeds byte limit")
    raw = path.read_bytes()
    require(digest(raw) == expected, label + " SHA-256 mismatch")
    return raw


def load_spec(path, expected):
    raw = plain(path, expected, MAX_SPEC_BYTES, "spec")
    spec = json.loads(raw)
    require(canonical(spec) == raw, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "rule", "roles",
        "normalized_source", "timeline_certificate", "assembler_v1", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action ID missing")
    return spec


def load_v1(pin):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"},
            "assembler v1 pin fields differ")
    require(pin["sha256"] == ASSEMBLER_V1_SHA256,
            "assembler v1 is not the reviewed pinned version")
    plain(pin["path"], pin["sha256"], 2 << 20, "assembler v1")
    path = Path(pin["path"])
    module_spec = importlib.util.spec_from_file_location("pinned_anchor_assembler_v1", path)
    require(module_spec is not None and module_spec.loader is not None,
            "assembler v1 could not be loaded")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    require(Path(module.__file__).resolve() == path.resolve()
            and module.CONTRACT_ID == CONTRACT,
            "assembler v1 module identity differs")
    return module


def run(spec, v1):
    bounds = v1._limits(spec["limits"])
    deadline = time.monotonic() + bounds["max_seconds"]
    require(spec["rule"] in v1.RULES, "inventory rule differs")
    require(isinstance(spec["roles"], list) and spec["roles"]
            and spec["roles"] == sorted(set(spec["roles"]))
            and set(spec["roles"]) <= v1.ROLES,
            "roles must be a sorted D0/V0 subset")
    certificate = v1._read_entry(spec["timeline_certificate"],
                                 bounds["max_input_bytes"], deadline,
                                 "timeline certificate")
    parents, certificate_index, total = v1._certificate_index(
        certificate, spec["roles"], bounds, deadline)
    source = v1._read_entry(spec["normalized_source"],
                            bounds["max_input_bytes"], deadline,
                            "normalized source", normalized=True)
    mode = source.get("source_mode")
    if mode == ADAPTER_MODE:
        require(spec["rule"] == "FULL_TIME_RULE"
                and source.get("server_file_read") is True
                and source.get("array_read") is True
                and source.get("exclusion_file_read") is True,
                "D1 adapter provenance/rule differs")
        shadow = dict(source, source_mode=SYNTHETIC_MODE,
                      server_file_read=False, array_read=False,
                      exclusion_file_read=False)
    elif mode == PROXY_MODE:
        require(spec["rule"] == "LIDAR_PROXY"
                and source.get("server_file_read") is True
                and source.get("array_read") is False
                and source.get("exclusion_file_read") is False,
                "D2 proxy provenance/rule differs")
        shadow = dict(source, source_mode=SYNTHETIC_MODE,
                      server_file_read=False, array_read=False,
                      exclusion_file_read=False)
    else:
        require(mode == SYNTHETIC_MODE
                and source.get("server_file_read") is False
                and source.get("array_read") is False
                and source.get("exclusion_file_read") is False,
                "normalized source provenance is not permitted")
        shadow = source
    rows = v1._validate_source(shadow, spec["rule"], spec["roles"], parents,
                               certificate_index, total, bounds, deadline)
    inventory = {"schema": v1.INVENTORY_SCHEMA, "contract_id": CONTRACT,
                 "rule": spec["rule"], "roles": spec["roles"],
                 "parents": parents, "rows": rows}
    encoded = canonical(inventory)
    require(time.monotonic() < deadline, "assembler time limit exceeded")
    require(len(encoded) <= bounds["max_output_bytes"],
            "inventory exceeds output byte limit")
    return encoded


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--spec-sha256", required=True)
    try:
        args = parser.parse_args(argv)
        spec = load_spec(args.spec, args.spec_sha256)
        output = run(spec, load_v1(spec["assembler_v1"]))
    except (Refused, OSError, KeyError, TypeError, ValueError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
