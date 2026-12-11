"""Versioned bridge v4 from the reviewed real A lidar filter into K's A stream.

The bridge reads only a canonical binding specification, the pinned matching
rule, and pinned full-timeline metadata JSON.  It loads the exact reviewed
``formal_a_lidar_filter_v4.py`` bytes by absolute path.  Mixed-role timeline
files are selected by ``recording_id`` first; only frozen-A bodies are passed to
the real filter validator.  Missing/duplicate A parents fail closed.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from pathlib import Path


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
BINDING_SCHEMA = "skillformer_k_a_lidar_filter_binding_v4"
FILTER_V4_SHA256 = "995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3"
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_BINDING_BYTES = 1 << 20
COMPILED_LIMITS = {
    "max_timeline_files": 32,
    "max_timeline_file_bytes": 256 << 20,
    "max_timeline_records": 4096,
}


class IntegrationError(ValueError):
    """Fail-closed filter binding, identity, or resource error."""


def require(condition, message):
    if not condition:
        raise IntegrationError(message)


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
            "filter binding limit fields differ")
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
    require(time.monotonic() < deadline, "filter binding time limit exceeded")
    data = path.read_bytes()
    require(time.monotonic() < deadline, "filter binding time limit exceeded")
    require(digest(data) == expected, label + " SHA-256 mismatch")
    return data


def load_binding_spec(entry, deadline):
    path = _entry(entry, "filter binding")
    data = _read(path, entry["sha256"], MAX_BINDING_BYTES, deadline,
                 "filter binding")
    payload = json.loads(data)
    require(canonical(payload) == data, "filter binding is not canonical JSON")
    require(isinstance(payload, dict) and set(payload) == {
        "schema", "contract_id", "source_manifest_sha256", "a_parent_logs",
        "filter_tool", "matching_rule", "timeline_payloads", "limits",
    }, "filter binding fields differ")
    require(payload["schema"] == BINDING_SCHEMA
            and payload["contract_id"] == CONTRACT_ID,
            "filter binding schema/contract differs")
    _sha(payload["source_manifest_sha256"], "source manifest")
    parents = payload["a_parent_logs"]
    require(isinstance(parents, list) and parents
            and parents == sorted(set(parents)),
            "filter binding A parent list differs")
    _entry(payload["filter_tool"], "filter tool")
    require(payload["filter_tool"]["sha256"] == FILTER_V4_SHA256,
            "filter binding is not the reviewed v4 filter")
    _entry(payload["matching_rule"], "matching rule")
    timelines = payload["timeline_payloads"]
    bounds = _limits(payload["limits"])
    require(isinstance(timelines, list) and timelines
            and len(timelines) <= bounds["max_timeline_files"],
            "timeline file count differs or exceeds limit")
    for item in timelines:
        _entry(item, "timeline payload")
    return payload, bounds


def _load_filter(entry, deadline):
    path = _entry(entry, "filter tool")
    data = _read(path, entry["sha256"], 1 << 20, deadline, "filter tool")
    require(digest(data) == FILTER_V4_SHA256, "reviewed filter bytes differ")
    name = "_skillformer_k_bridge_real_a_filter_v4"
    import types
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
    _read(path, entry["sha256"], 1 << 20, deadline,
          "filter tool after load")
    return module


def _select_frozen_a(payloads, expected, filter_module, max_records, deadline):
    selected, seen = [], set()
    skipped = 0
    source_counts = []
    total_records = 0
    for payload in payloads:
        require(time.monotonic() < deadline, "filter binding time limit exceeded")
        require(isinstance(payload, dict)
                and payload.get("schema") == filter_module.TIMELINE_SCHEMA
                and payload.get("contract_id") == CONTRACT_ID
                and isinstance(payload.get("recordings"), list),
                "full timeline payload envelope differs")
        source_selected = 0
        for raw in payload["recordings"]:
            total_records += 1
            require(total_records <= max_records,
                    "timeline record count exceeds limit")
            if not isinstance(raw, dict):
                skipped += 1
                continue
            parent = raw.get("recording_id")
            if parent not in expected:
                skipped += 1
                continue
            require(parent not in seen,
                    "frozen A timeline is duplicated across full files")
            seen.add(parent)
            selected.append(raw)
            source_selected += 1
        source_counts.append(source_selected)
    missing = sorted(expected - seen)
    require(not missing, "frozen A timeline is missing from full files")
    require(len(selected) == len(expected), "selected frozen A count differs")
    return ({"schema": filter_module.TIMELINE_SCHEMA,
             "contract_id": CONTRACT_ID, "recordings": selected},
            skipped, source_counts, total_records)


def prepare_binding(entry, *, a_manifest_sha256, frozen_a_parents, deadline):
    """Load and validate one complete real-filter binding."""
    spec, bounds = load_binding_spec(entry, deadline)
    require(spec["source_manifest_sha256"] == _sha(a_manifest_sha256,
            "observed A manifest"),
            "filter binding source manifest differs from A inputs")
    expected = set(frozen_a_parents)
    require(expected and len(expected) == len(frozen_a_parents),
            "frozen A parent list is empty or duplicated")
    require(spec["a_parent_logs"] == sorted(expected),
            "filter binding parents differ from A inputs")
    filter_module = _load_filter(spec["filter_tool"], deadline)
    _read(_entry(spec["matching_rule"], "matching rule"),
          spec["matching_rule"]["sha256"], 1 << 20, deadline,
          "matching rule")
    payloads = []
    timeline_shas = []
    for item in spec["timeline_payloads"]:
        data = _read(_entry(item, "timeline payload"), item["sha256"],
                     bounds["max_timeline_file_bytes"], deadline,
                     "timeline payload")
        payload = json.loads(data)
        require(canonical(payload) + b"\n" == data,
                "timeline payload must be canonical JSON with exactly one trailing LF")
        payloads.append(payload)
        timeline_shas.append(item["sha256"])
    selected, skipped, per_source, total = _select_frozen_a(
        payloads, expected, filter_module,
        bounds["max_timeline_records"], deadline)
    try:
        timelines = filter_module.timeline_index([selected])
    except Exception as exc:
        if isinstance(exc, getattr(filter_module, "FilterError", ())):
            raise IntegrationError(
                "selected frozen-A timeline validation failed: " + str(exc)) from exc
        raise
    require(set(timelines) == expected,
            "validated filter timelines are not exactly frozen A")
    provenance = {
        "schema": BINDING_SCHEMA,
        "contract_id": CONTRACT_ID,
        "binding_sha256": entry["sha256"],
        "source_manifest_sha256": a_manifest_sha256,
        "a_parent_count": len(expected),
        "filter_tool_sha256": spec["filter_tool"]["sha256"],
        "matching_rule_sha256": spec["matching_rule"]["sha256"],
        "timeline_payload_sha256": timeline_shas,
        "timeline_source_file_count": len(payloads),
        "timeline_record_count": total,
        "selected_frozen_a_per_source": per_source,
        "non_a_records_skipped_without_body_validation": skipped,
        "non_a_records_retained": 0,
        "actual_K_computed": False,
        "actual_K_frozen": False,
    }
    require(time.monotonic() < deadline,
            "filter binding time limit exceeded after validation")
    return filter_module, timelines, provenance


def filtered_a_parent_stream(parents, *, filter_module, timelines,
                             frozen_a_parents, deadline):
    """Filter exactly one traversal of the complete frozen-A parent stream."""
    expected = set(frozen_a_parents)
    require(expected and len(expected) == len(frozen_a_parents),
            "frozen A parent list is empty or duplicated")

    def checked():
        seen = set()
        for parent, rows in parents:
            require(time.monotonic() < deadline,
                    "filter binding time limit exceeded during A stream")
            require(parent in expected, "K A stream contains a non-A parent")
            require(parent not in seen, "K A stream parent is duplicated")
            seen.add(parent)
            def bounded_rows():
                for row in rows:
                    require(time.monotonic() < deadline,
                            "filter binding time limit exceeded during A rows")
                    yield row
            yield parent, bounded_rows()
        require(seen == expected, "K A stream omits a frozen A parent")

    try:
        for parent, rows in filter_module.filter_parent_stream(checked(), timelines):
            require(time.monotonic() < deadline,
                    "filter binding time limit exceeded after A parent")
            yield parent, rows
    except Exception as exc:
        if isinstance(exc, getattr(filter_module, "FilterError", ())):
            raise IntegrationError("real A filter rejected K stream: " + str(exc)) from exc
        raise


