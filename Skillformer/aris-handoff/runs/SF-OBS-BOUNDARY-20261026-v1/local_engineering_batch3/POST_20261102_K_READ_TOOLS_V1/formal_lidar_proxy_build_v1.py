"""Build LIDAR_PROXY rows from authenticated D2 anchors and fixed timelines.

The v1 certificate stores hashes rather than decisions.  Its original action
and fixed timeline inputs are therefore replayed with pinned filter v4, and
the resulting certificate must match byte-for-byte before any row is emitted.
No DB, array, or exclusion file is opened by this builder.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import formal_anchor_inventory_assemble_v3 as bridge

SPEC_SCHEMA = "skillformer_lidar_proxy_build_action_v1"
SOURCE_MODE = "D2_AUTHENTICATED_METADATA_LIDAR_PROXY_V1"
CERT_TOOL_SHA = "889319dbbcd081a378a3d3b1001b3c114b00fa03c8a6f3f53742c033a27285cb"
ADAPTER_SHA = "c566dd9d391f0561217715a0ff3f4c196da69d1b4b2d713e562e2b828c263d08"
require = bridge.require
canonical = bridge.canonical


def load_module(path, expected, name):
    bridge.plain(path, expected, 2 << 20, name)
    module_spec = importlib.util.spec_from_file_location(name, path)
    require(module_spec is not None and module_spec.loader is not None,
            name + " module unavailable")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def run(spec):
    v1 = bridge.load_v1(spec["assembler_v1"])
    bounds = v1._limits(spec["limits"])
    deadline = time.monotonic() + bounds["max_seconds"]
    certificate = v1._read_entry(spec["timeline_certificate"],
                                 bounds["max_input_bytes"], deadline, "certificate")
    parents, index, total = v1._certificate_index(certificate, spec["roles"], bounds, deadline)
    # Reuse the reviewed D1 adapter's SHA/schema/status/scope D2 authentication.
    adapter = load_module(Path(__file__).with_name("formal_d1_identity_exclusion_adapter_v1.py"),
                          ADAPTER_SHA, "pinned_d1_for_d2_auth")
    keys = {(row["role"], row["parent_log"]) for row in parents}
    d2 = adapter.d2_index(spec, {"max_json_bytes": bounds["max_input_bytes"],
                                 "max_rows": bounds["max_rows"]}, deadline, keys)
    pin = spec["certificate_tool"]
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}
            and pin["sha256"] == CERT_TOOL_SHA, "certificate tool pin differs")
    cert = load_module(pin["path"], CERT_TOOL_SHA, "pinned_certificate_v1")
    action_pin = spec["certificate_action"]
    require(isinstance(action_pin, dict) and set(action_pin) == {"path", "sha256"},
            "certificate action pin differs")
    action, cbounds, _ = cert.load_spec(action_pin["path"], action_pin["sha256"])
    require(action["roles"] == spec["roles"] and action["parents"] == parents,
            "certificate action scope differs")
    require(cbounds["max_grid_rows"] <= bounds["max_rows"]
            and cbounds["max_seconds"] <= bounds["max_seconds"]
            and cbounds["max_timeline_file_bytes"] <= bounds["max_input_bytes"],
            "certificate replay limits exceed builder limits")
    require(cert.run(action, cbounds) == canonical(certificate),
            "recomputed certificate differs from supplied certificate")
    filter_module = cert._load_filter(action["filter_tool"], cbounds, deadline)
    wanted = {row["parent_log"] for row in parents}
    selected = []
    for entry in action["timeline_payloads"]:
        raw = cert._read(Path(entry["path"]), entry["sha256"],
                         cbounds["max_timeline_file_bytes"], deadline, "fixed timeline")
        payload = json.loads(raw)
        selected.extend(row for row in payload["recordings"]
                        if row.get("recording_id") in wanted)
    timelines = filter_module.timeline_index([{
        "schema": filter_module.TIMELINE_SCHEMA, "contract_id": bridge.CONTRACT,
        "recordings": selected}])
    rows = []
    for key in sorted(keys):
        item, grids = index[key]
        require(sorted(d2[key]) == grids, "D2 and certificate grids differ")
        normalized = filter_module.validate_timeline(timelines[key[1]])
        decisions = []
        for grid in grids:
            require(time.monotonic() < deadline, "proxy builder time limit exceeded")
            reason = filter_module._lidar_reason(normalized["segments"], grid,
                                                   normalized["last_frame_us"])
            decisions.append({"grid_timestamp_us": grid, "eligible": reason is None,
                              "reason": reason})
            rows.append(dict(decisions[-1], role=key[0], parent_log=key[1],
                             anchor_timestamp_us=d2[key][grid]))
        require(bridge.digest(canonical(decisions)) == item["lidar_decision_sha256"],
                "recomputed lidar decisions differ from certificate")
    require(len(rows) == total, "proxy total row count differs")
    source = {"schema": v1.SOURCE_SCHEMA, "contract_id": bridge.CONTRACT,
              "rule": "LIDAR_PROXY", "roles": spec["roles"], "parents": parents,
              "rows": rows, "source_mode": SOURCE_MODE,
              "server_file_read": True, "array_read": False,
              "exclusion_file_read": False}
    # Keep all v1 row, grid coverage and decision-hash checks in force.
    shadow = dict(source, source_mode=bridge.SYNTHETIC_MODE, server_file_read=False)
    v1._validate_source(shadow, "LIDAR_PROXY", spec["roles"], parents,
                        index, total, bounds, deadline)
    output = canonical(source)
    require(len(output) <= bounds["max_output_bytes"] and time.monotonic() < deadline,
            "proxy builder output/time limit exceeded")
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--spec-sha256", required=True)
    try:
        args = parser.parse_args(argv)
        raw = bridge.plain(args.spec, args.spec_sha256, bridge.MAX_SPEC_BYTES, "spec")
        spec = json.loads(raw)
        require(canonical(spec) == raw and isinstance(spec, dict) and set(spec) == {
            "schema", "contract_id", "action_id", "roles", "d2_report",
            "timeline_certificate", "certificate_action", "certificate_tool",
            "assembler_v1", "limits"}, "proxy spec fields/canonical bytes differ")
        require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == bridge.CONTRACT
                and isinstance(spec["action_id"], str) and spec["action_id"].strip(),
                "proxy spec identity differs")
        require(isinstance(spec["roles"], list) and spec["roles"]
                and spec["roles"] == sorted(set(spec["roles"]))
                and set(spec["roles"]) <= {"D0", "V0"}, "proxy roles differ")
        output = run(spec)
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
