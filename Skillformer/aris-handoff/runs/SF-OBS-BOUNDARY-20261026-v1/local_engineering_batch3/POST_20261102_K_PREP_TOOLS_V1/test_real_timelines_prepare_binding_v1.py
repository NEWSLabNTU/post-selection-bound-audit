"""Run only bridge-v4 prepare_binding on the four approved fixed timelines."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import time
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
ROLE_FREEZE_SHA256 = "e3450a0ca1ba49d74c8bd1ec5c4b30751d2807de89d38270d7e07cfee7944392"
PARENTS_SHA256 = "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca"
TIMELINE_RELATIVE = [
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/"
    "timeline_full_run01_b1of4/stdout.json",
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/"
    "timeline_full_run01_b2of4/stdout.json",
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/"
    "timeline_full_run01_b3of4/stdout.json",
    "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/preflight/"
    "timeline_full_run01_b4of4/stdout.json",
]


def compact(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(repo, work, package):
    sys.path[:0] = [str(package), str(repo / "aris-handoff" / "tools")]
    from formal_k_filter_bridge_v4 import prepare_binding

    role_root = (repo / "aris-handoff" / "runs" /
                 "SF-OBS-BOUNDARY-20261026-v1" / "roles")
    freeze_path = role_root / "ROLE_FREEZE_RECORD_RUN03_20261028_224554.json"
    parents_path = role_root / "role_allocation_run03" / "parents.csv"
    freeze_bytes = freeze_path.read_bytes()
    parents_bytes = parents_path.read_bytes()
    if sha(freeze_bytes) != ROLE_FREEZE_SHA256 or sha(parents_bytes) != PARENTS_SHA256:
        raise ValueError("frozen role control bytes differ")
    freeze = json.loads(freeze_bytes)
    if not (freeze.get("protocol_id") == CONTRACT
            and freeze.get("allocation_id") == "run03"
            and freeze.get("status") == "FROZEN_BY_EXPLICIT_USER_DECISION"
            and freeze.get("roles", {}).get("A", {}).get("parent_logs") == 45):
        raise ValueError("frozen role control envelope differs")
    if not any(Path(item.get("path", "")).name == "parents.csv"
               and item.get("sha256") == PARENTS_SHA256
               for item in freeze.get("source_files", [])):
        raise ValueError("frozen role control does not bind parents.csv")
    role_rows = list(csv.DictReader(io.StringIO(parents_bytes.decode("utf-8-sig"))))
    frozen_a = sorted(row.get("recording_id") for row in role_rows
                      if row.get("role") == "A")
    if len(frozen_a) != 45 or len(set(frozen_a)) != 45:
        raise ValueError("frozen A parent scope differs")

    timeline_entries = []
    parent_ids = []
    for relative in TIMELINE_RELATIVE:
        path = (repo / relative).resolve()
        data = path.read_bytes()
        payload = json.loads(data)
        if not isinstance(payload, dict) or payload.get("contract_id") != CONTRACT:
            raise ValueError("fixed timeline envelope differs")
        rows = payload.get("recordings")
        if not isinstance(rows, list) or not rows:
            raise ValueError("fixed timeline recordings missing")
        for row in rows:
            if not isinstance(row, dict) or not isinstance(row.get("recording_id"), str):
                raise ValueError("fixed timeline recording identity differs")
            parent_ids.append(row["recording_id"])
        timeline_entries.append({"path": str(path), "sha256": sha(data)})
    if len(parent_ids) != len(set(parent_ids)):
        raise ValueError("fixed timeline recording identity duplicated")
    if not set(frozen_a) <= set(parent_ids):
        raise ValueError("fixed timelines omit a frozen A parent")

    filter_path = (repo / "aris-handoff" / "tools" /
                   "formal_a_lidar_filter_v4.py").resolve()
    rule_path = (repo / "aris-handoff" / "runs" /
                 "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
                 "POST_20261101_K_A4_LOCAL_PREP" /
                 "A_LIDAR_FILTER_MATCHING_RULE_V3.md").resolve()
    binding = {
        "schema": "skillformer_k_a_lidar_filter_binding_v4",
        "contract_id": CONTRACT,
        "source_manifest_sha256": "f" * 64,
        "a_parent_logs": frozen_a,
        "filter_tool": {"path": str(filter_path),
                        "sha256": sha(filter_path.read_bytes())},
        "matching_rule": {"path": str(rule_path),
                          "sha256": sha(rule_path.read_bytes())},
        "timeline_payloads": timeline_entries,
        "limits": {"max_timeline_files": 4,
                   "max_timeline_file_bytes": 256 << 20,
                   "max_timeline_records": 4096},
    }
    work.mkdir(parents=True, exist_ok=False)
    binding_path = work / "real_timeline_prepare_binding.json"
    binding_bytes = compact(binding)
    binding_path.write_bytes(binding_bytes)
    entry = {"path": str(binding_path), "sha256": sha(binding_bytes)}
    _, timelines, provenance = prepare_binding(
        entry,
        a_manifest_sha256="f" * 64,
        frozen_a_parents=frozen_a,
        deadline=time.monotonic() + 120,
    )
    if set(timelines) != set(frozen_a):
        raise ValueError("prepare_binding selected parent set differs")
    if provenance["timeline_source_file_count"] != 4:
        raise ValueError("prepare_binding file count differs")
    if provenance["actual_K_computed"] or provenance["actual_K_frozen"]:
        raise ValueError("prepare_binding claimed K execution")
    if (provenance["selected_frozen_a_per_source"] != [12, 10, 10, 13]
            or provenance["non_a_records_skipped_without_body_validation"] != 444):
        raise ValueError("prepare_binding frozen-A selection counts differ")
    # Deliberately emit no timeline bodies or parent identities.
    return compact({
        "schema": "skillformer_real_timeline_prepare_binding_test_v1",
        "contract_id": CONTRACT,
        "status": "PASS",
        "operation": "prepare_binding_only",
        "timeline_file_count": 4,
        "selected_parent_count": len(frozen_a),
        "selected_frozen_a_per_source": [12, 10, 10, 13],
        "non_a_records_skipped_without_body_output": 444,
        "timeline_content_emitted": False,
        "actual_K_computed": False,
        "actual_K_frozen": False,
    })


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--repo-root", type=Path, required=True)
    result.add_argument("--work-root", type=Path, required=True)
    result.add_argument("--package-root", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        report = run(args.repo_root.resolve(), args.work_root.resolve(),
                     args.package_root.resolve())
    except (KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
