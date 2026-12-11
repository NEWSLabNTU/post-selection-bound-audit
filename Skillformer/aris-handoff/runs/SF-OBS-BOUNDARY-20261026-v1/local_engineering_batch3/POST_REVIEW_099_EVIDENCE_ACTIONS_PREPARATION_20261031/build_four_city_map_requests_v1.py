"""Build four canonical v4 map-recheck requests from accepted local evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


PROJECT = Path(r"D:\Codex\Skillformer")
PREP = (PROJECT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_REVIEW_099_EVIDENCE_ACTIONS_PREPARATION_20261031")
SOURCE = (PROJECT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
          "local_engineering_batch3" / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031" /
          "FULL_STAT_EXECUTE_V2_ATTEMPT3" / "001_full_stat.stdout.bin")
SOURCE_SHA256 = "b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6"
MAP_METADATA = {
    "path": "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/maps/nuplan-maps-v1.0.json",
    "sha256": "b9c0a62335dded8b25e634bc63e3f271908b6f4f803398f0250ef7769facc504",
}
CITIES = (
    ("singapore", "2021.09.10.07.07.06_veh-49", "sg-one-north"),
    ("boston", "2021.09.07.15.28.24_veh-40", "us-ma-boston"),
    ("pittsburgh", "2021.09.03.17.40.20_veh-42", "us-pa-pittsburgh-hazelwood"),
    ("las_vegas", "2021.05.14.18.15.19_veh-35", "us-nv-las-vegas-strip"),
)


def digest(value):
    return hashlib.sha256(value).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def main():
    raw = SOURCE.read_bytes()
    if len(raw) != 1093148 or digest(raw) != SOURCE_SHA256:
        raise SystemExit("accepted full-stat report identity differs")
    report = json.loads(raw)
    if (report.get("schema") != "skillformer_parent_shard_stat_report_v3"
            or report.get("data_opened") is not False
            or report.get("map_content_opened") is not False):
        raise SystemExit("accepted full-stat report scope differs")
    parents = {row["parent_log"]: row for row in report["parents"]}
    maps = {row["location"]: row for row in report["map_files"]}
    rows = []
    for city, parent_log, location in CITIES:
        parent = parents[parent_log]
        map_row = maps[location]
        if parent["role"] != "D0" or parent["city"] != city:
            raise SystemExit("candidate role/city differs: " + city)
        request = {
            "schema": "skillformer_server_parent_map_request_v4",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "parents_csv": report["parents_csv"],
            "role": "D0",
            "parent_log": parent_log,
            "archive": parent["archive"],
            "expected_location": location,
            "expected_shard_count": parent["shard_count"],
            "all_registered_shards_included": True,
            "db_files": [
                {"path": item["path"], "size_bytes": item["size_bytes"],
                 "mtime_ns": item["mtime_ns"], "parent_log": parent_log}
                for item in parent["db_files"]
            ],
            "map_metadata": MAP_METADATA,
            "map_file": {
                "path": map_row["path"], "size_bytes": map_row["size_bytes"],
                "mtime_ns": map_row["mtime_ns"], "location": location,
                "version": map_row["version"],
                "approved_sha256": map_row["approved_sha256"],
            },
            "samples": 50,
            "thresholds": {"median_m_max": 1.0, "p95_m_max": 3.0,
                           "fraction_within_5m_min": 0.95},
        }
        request["db_files"].sort(key=lambda item: item["path"])
        encoded = canonical(request)
        output = PREP / ("MAP_RECHECK_REQUEST_V4_%s_20261031.json" % city.upper())
        output.write_bytes(encoded)
        shard_bytes = sum(item["size_bytes"] for item in request["db_files"])
        map_bytes = request["map_file"]["size_bytes"]
        rows.append({
            "city": city,
            "parent_log": parent_log,
            "archive": parent["archive"],
            "request": str(output.relative_to(PROJECT)).replace("\\", "/"),
            "request_sha256": digest(encoded),
            "request_bytes": len(encoded),
            "db_shards": len(request["db_files"]),
            "shard_bytes": shard_bytes,
            "map_bytes": map_bytes,
            "physical_read_limit": shard_bytes + map_bytes + 2147483648,
            "logical_rchar_limit": 4 * (shard_bytes + map_bytes) + 536870912,
        })
    audit = {
        "schema": "skillformer_four_city_map_request_build_audit_v1",
        "source_path": str(SOURCE.relative_to(PROJECT)).replace("\\", "/"),
        "source_sha256": SOURCE_SHA256,
        "source_bytes": len(raw),
        "map_tool_schema": "skillformer_server_parent_map_request_v4",
        "city_order": [row["city"] for row in rows],
        "requests": rows,
        "server_contact": False,
        "db_or_map_content_read": False,
    }
    (PREP / "FOUR_CITY_MAP_REQUEST_BUILD_AUDIT_V1.json").write_bytes(canonical(audit))
    print(json.dumps(audit, sort_keys=True))


if __name__ == "__main__":
    main()
