"""Build LIDAR_PROXY v2 from rekeyed ideal-grid D2 and fixed timelines.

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

import hashlib
sys.path.insert(0, str(Path(__file__).resolve().parent))
REKEY_SHA = "7bf40973dc8e22ed3c1f4905170668b6f64f006963251a561336d4f88f8cf6ba"
_rekey_path = Path(__file__).with_name("formal_anchor_grid_rekey_v1.py")
if hashlib.sha256(_rekey_path.read_bytes()).hexdigest() != REKEY_SHA:
    raise SystemExit("REFUSED: rekey module SHA differs")
_rekey_spec = importlib.util.spec_from_file_location("builder_pinned_rekey", _rekey_path)
rekey = importlib.util.module_from_spec(_rekey_spec)
_rekey_spec.loader.exec_module(rekey)
_bridge_path = Path(__file__).resolve().parent.parent / "POST_20261102_K_READ_TOOLS_V1" / "formal_anchor_inventory_assemble_v3.py"
bridge = rekey.module({"path": str(_bridge_path), "sha256": "e6933c4620ba4d4efc1dd89d794e0a77e764359ac51c557fc5fffb41677eb04a"}, "e6933c4620ba4d4efc1dd89d794e0a77e764359ac51c557fc5fffb41677eb04a", "builder_pinned_bridge_v3")

SPEC_SCHEMA = "skillformer_lidar_proxy_build_action_v2"
SOURCE_MODE = "D2_REKEYED_IDEAL_GRID_LIDAR_PROXY_V2"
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
    keys = {(row["role"], row["parent_log"]) for row in parents}
    authenticated = rekey.authenticate_result(spec["rekeyed_d2"], "D2",
        spec["timeline_certificate"], bounds, deadline)
    require(authenticated["roles"] == spec["roles"] and authenticated["parents"] == parents,
            "rekeyed D2 scope differs")
    d2 = {key: {} for key in keys}
    for row in authenticated["rows"]:
        d2[(row["role"], row["parent_log"])][row["grid_timestamp_us"]] = row["anchor_timestamp_us"]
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
              "exclusion_file_read": False, "grid_rekey": spec["rekeyed_d2"],
              "builder_tool_sha256": bridge.digest(Path(__file__).read_bytes())}
    # Keep all v1 row, grid coverage and decision-hash checks in force.
    shadow = dict(source, source_mode=bridge.SYNTHETIC_MODE, server_file_read=False)
    shadow.pop("grid_rekey")
    shadow.pop("builder_tool_sha256")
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
            "schema", "contract_id", "action_id", "roles", "rekeyed_d2",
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
