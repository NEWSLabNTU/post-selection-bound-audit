"""Synthetic-only map-tool substitute for the byte-faithful shell-chain test.

It never opens paths named by the production-shaped request.  It emits the
same report schema and the fields consumed by the shell and runner so the
supervisor/wrapper/result-recording chain can be exercised without real data.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys


LOCATION_TO_CITY = {
    "sg-one-north": "singapore",
    "us-ma-boston": "boston",
    "us-pa-pittsburgh-hazelwood": "pittsburgh",
    "us-nv-las-vegas-strip": "las_vegas",
}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3:
        print("REFUSED: expected request, request SHA and output", file=sys.stderr)
        return 2
    request_path, request_sha, output_path = map(pathlib.Path, argv)
    raw = request_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != str(request_sha):
        print("REFUSED: request SHA differs", file=sys.stderr)
        return 2
    request = json.loads(raw)
    city = LOCATION_TO_CITY[request["expected_location"]]
    report = {
        "schema": "skillformer_server_parent_map_report_v4",
        "contract_id": request["contract_id"],
        "role": "D0",
        "parent_log": request["parent_log"],
        "archive": request["archive"],
        "city": city,
        "request_sha256": str(request_sha),
        "aligned_by_precommitted_rule": True,
        "future_target_or_label_read": False,
        "directory_listing": False,
        "whole_parent_ego_timeline_read": True,
        "synthetic_schema_substitute": True,
        "use": "synthetic wrapper-chain test only; no DB or GPKG opened",
    }
    with open(output_path, "xb") as handle:
        handle.write((json.dumps(report, sort_keys=True, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"parent_log": report["parent_log"],
                      "aligned_by_precommitted_rule": True}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
