"""Build bounded D0/V0 grid-completeness certificates from fixed timelines.

This tool reads only canonical timeline metadata JSON and the exact reviewed
timeline validator.  It emits counts and hashes, never timeline bodies, parent
anchor rows, arrays, exclusions, DB content, or model features.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import types
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
SPEC_SCHEMA = "skillformer_anchor_timeline_certificate_action_v1"
REPORT_SCHEMA = "skillformer_anchor_timeline_certificate_v1"
FILTER_V4_SHA256 = "995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3"
ROLES = {"D0", "V0"}
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SPEC_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_seconds": 600,
    "max_timeline_files": 32,
    "max_timeline_file_bytes": 256 << 20,
    "max_timeline_records": 4096,
    "max_segments_per_parent": 4096,
    "max_parents": 512,
    "max_grid_rows": 2_000_000,
    "max_output_bytes": 8 << 20,
}


class CertificateError(ValueError):
    """Fail-closed schema, identity, provenance, or resource error."""


def require(condition, message):
    if not condition:
        raise CertificateError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _sha(value, label):
    require(isinstance(value, str) and SHA256.fullmatch(value) is not None,
            label + " SHA-256 differs")
    return value


def _entry(value, label):
    require(isinstance(value, dict) and set(value) == {"path", "sha256"},
            label + " entry fields differ")
    path = Path(value["path"])
    require(path.is_absolute(), label + " path must be absolute")
    _sha(value["sha256"], label)
    return path


def _limits(raw):
    require(isinstance(raw, dict) and set(raw) == set(COMPILED_LIMITS),
            "limit fields differ")
    result = {}
    for key, ceiling in COMPILED_LIMITS.items():
        value = raw[key]
        require(type(value) is int and 1 <= value <= ceiling,
                key + " differs or exceeds compiled limit")
        result[key] = value
    return result


def _read(path, expected, max_bytes, deadline, label):
    require(path.is_file() and not path.is_symlink(),
            label + " must be a regular non-symlink file")
    require(path.stat().st_size <= max_bytes, label + " exceeds byte limit")
    require(time.monotonic() < deadline, "certificate time limit exceeded")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "certificate time limit exceeded")
    require(digest(data) == expected, label + " SHA-256 mismatch")
    return data


def load_spec(path, expected):
    _sha(expected, "spec")
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "spec must be an absolute regular non-symlink file")
    require(path.stat().st_size <= MAX_SPEC_BYTES, "spec exceeds byte limit")
    data = path.read_bytes()
    require(digest(data) == expected, "spec SHA-256 mismatch")
    spec = json.loads(data)
    require(canonical(spec) == data, "spec is not canonical JSON")
    require(isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "action_id", "roles", "parents",
        "timeline_payloads", "filter_tool", "limits",
    }, "spec fields differ")
    require(spec["schema"] == SPEC_SCHEMA and spec["contract_id"] == CONTRACT_ID,
            "spec schema/contract differs")
    require(isinstance(spec["action_id"], str) and spec["action_id"].strip(),
            "action_id missing")
    roles = spec["roles"]
    require(isinstance(roles, list) and roles
            and roles == sorted(set(roles)) and set(roles) <= ROLES,
            "roles must be a unique sorted D0/V0 subset")
    bounds = _limits(spec["limits"])
    parents = spec["parents"]
    require(isinstance(parents, list) and parents
            and len(parents) <= bounds["max_parents"]
            and parents == sorted(parents,
                                  key=lambda row: (row["role"], row["parent_log"])),
            "parent scope differs")
    seen = set()
    seen_parent_logs = set()
    for item in parents:
        require(isinstance(item, dict) and set(item) == {"role", "parent_log"}
                and item["role"] in roles
                and isinstance(item["parent_log"], str)
                and PARENT.fullmatch(item["parent_log"]) is not None,
                "parent entry differs")
        key = (item["role"], item["parent_log"])
        require(key not in seen, "parent scope duplicated")
        require(item["parent_log"] not in seen_parent_logs,
                "one parent cannot be declared in more than one role")
        seen.add(key)
        seen_parent_logs.add(item["parent_log"])
    filter_path = _entry(spec["filter_tool"], "filter tool")
    require(spec["filter_tool"]["sha256"] == FILTER_V4_SHA256,
            "filter tool is not reviewed v4")
    timelines = spec["timeline_payloads"]
    require(isinstance(timelines, list) and timelines
            and len(timelines) <= bounds["max_timeline_files"],
            "timeline file count differs or exceeds limit")
    for item in timelines:
        _entry(item, "timeline payload")
    return spec, bounds, filter_path


def _load_filter(entry, bounds, deadline):
    path = _entry(entry, "filter tool")
    data = _read(path, entry["sha256"], bounds["max_timeline_file_bytes"],
                 deadline, "filter tool")
    require(digest(data) == FILTER_V4_SHA256, "reviewed filter bytes differ")
    name = "_skillformer_anchor_certificate_filter_v4"
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    prior = sys.modules.get(name)
    sys.modules[name] = module
    try:
        exec(compile(data, str(path), "exec"), module.__dict__)
    except BaseException:
        if prior is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = prior
        raise
    _read(path, entry["sha256"], bounds["max_timeline_file_bytes"],
          deadline, "filter tool after load")
    return module


def run(spec, bounds):
    deadline = time.monotonic() + bounds["max_seconds"]
    filter_module = _load_filter(spec["filter_tool"], bounds, deadline)
    wanted = {item["parent_log"]: item["role"] for item in spec["parents"]}
    selected = []
    seen = set()
    timeline_shas = []
    total_records = 0
    preflight_grid_total = 0
    preflight_grid_counts = {}
    for entry in spec["timeline_payloads"]:
        data = _read(_entry(entry, "timeline payload"), entry["sha256"],
                     bounds["max_timeline_file_bytes"], deadline,
                     "timeline payload")
        payload = json.loads(data)
        require(canonical(payload) + b"\n" == data,
                "timeline payload must be canonical JSON with exactly one trailing LF")
        require(isinstance(payload, dict)
                and payload.get("schema") == filter_module.TIMELINE_SCHEMA
                and payload.get("contract_id") == CONTRACT_ID
                and isinstance(payload.get("recordings"), list),
                "timeline envelope differs")
        for item in payload["recordings"]:
            require(time.monotonic() < deadline, "certificate time limit exceeded")
            total_records += 1
            require(total_records <= bounds["max_timeline_records"],
                    "timeline record count exceeds limit")
            if not isinstance(item, dict):
                continue
            parent = item.get("recording_id")
            if parent not in wanted:
                continue
            require(parent not in seen, "declared parent timeline duplicated")
            timeline = item.get("timeline")
            require(isinstance(timeline, dict),
                    "declared parent timeline body missing")
            segments = timeline.get("segment_bounds")
            require(isinstance(segments, list)
                    and 1 <= len(segments) <= bounds["max_segments_per_parent"],
                    "declared parent segment count differs or exceeds limit")
            origin = timeline.get("origin_us")
            last = timeline.get("last_frame_us")
            require(type(origin) is int and type(last) is int
                    and 0 < origin <= last,
                    "declared parent preflight grid geometry differs")
            count = (last - origin) // filter_module.STRIDE_US + 1
            require(count > 0
                    and preflight_grid_total + count <= bounds["max_grid_rows"],
                    "preflight grid count exceeds limit")
            preflight_grid_total += count
            preflight_grid_counts[parent] = count
            seen.add(parent)
            selected.append(item)
        timeline_shas.append(entry["sha256"])
    require(seen == set(wanted), "fixed timelines omit a declared parent")
    payload = {"schema": filter_module.TIMELINE_SCHEMA,
               "contract_id": CONTRACT_ID, "recordings": selected}
    try:
        timelines = filter_module.timeline_index([payload])
    except Exception as exc:
        if isinstance(exc, getattr(filter_module, "FilterError", ())):
            raise CertificateError("timeline validation failed: " + str(exc)) from exc
        raise
    require(time.monotonic() < deadline,
            "certificate time limit exceeded after timeline validation")
    require(set(timelines) == set(wanted),
            "validated timelines differ from declared parent scope")
    entries = []
    total_grids = 0
    for parent in sorted(wanted, key=lambda name: (wanted[name], name)):
        require(time.monotonic() < deadline, "certificate time limit exceeded")
        normalized = filter_module.validate_timeline(timelines[parent])
        require(time.monotonic() < deadline,
                "certificate time limit exceeded after parent validation")
        origin = normalized["origin_us"]
        count = normalized["extractor_grid_points"]
        require(type(origin) is int and type(count) is int and count > 0,
                "declared parent has no extractor grid")
        require(count == preflight_grid_counts[parent],
                "validated grid count differs from bounded preflight")
        total_grids += count
        require(total_grids <= bounds["max_grid_rows"],
                "certificate grid count exceeds limit")
        grids = [origin + k * filter_module.STRIDE_US for k in range(count)]
        require(time.monotonic() < deadline,
                "certificate time limit exceeded after grid construction")
        decisions = []
        for index, grid in enumerate(grids):
            if index % 4096 == 0:
                require(time.monotonic() < deadline,
                        "certificate time limit exceeded")
            reason = filter_module._lidar_reason(
                normalized["segments"], grid, normalized["last_frame_us"])
            decisions.append({"grid_timestamp_us": grid,
                              "eligible": reason is None, "reason": reason})
        require(time.monotonic() < deadline,
                "certificate time limit exceeded after lidar decisions")
        entries.append({
            "role": wanted[parent],
            "parent_log": parent,
            "origin_us": origin,
            "stride_us": filter_module.STRIDE_US,
            "extractor_grid_count": count,
            "grid_timestamp_sha256": digest(canonical(grids)),
            "lidar_decision_sha256": digest(canonical(decisions)),
        })
    require(len(entries) == len(spec["parents"])
            and {(item["role"], item["parent_log"]) for item in entries}
            == {(item["role"], item["parent_log"]) for item in spec["parents"]},
            "certificate entries differ from declared parent scope")
    report = {
        "schema": REPORT_SCHEMA,
        "contract_id": CONTRACT_ID,
        "status": "CERTIFIED_FIXED_TIMELINE_GRID",
        "roles": spec["roles"],
        "parents": spec["parents"],
        "parent_count": len(spec["parents"]),
        "total_grid_count": total_grids,
        "timeline_payload_sha256": timeline_shas,
        "filter_tool_sha256": FILTER_V4_SHA256,
        "entries": entries,
        "server_file_read": False,
        "array_read": False,
        "exclusion_file_read": False,
    }
    require(time.monotonic() < deadline,
            "certificate time limit exceeded before serialization")
    encoded = canonical(report)
    require(time.monotonic() < deadline,
            "certificate time limit exceeded during serialization")
    require(len(encoded) <= bounds["max_output_bytes"],
            "certificate exceeds output byte limit")
    return encoded


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--spec", type=Path, required=True)
    result.add_argument("--spec-sha256", required=True)
    return result


def main(argv=None):
    try:
        args = parser().parse_args(argv)
        spec, bounds, _ = load_spec(args.spec, args.spec_sha256)
        encoded = run(spec, bounds)
    except (CertificateError, KeyError, TypeError, ValueError, OSError,
            json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
