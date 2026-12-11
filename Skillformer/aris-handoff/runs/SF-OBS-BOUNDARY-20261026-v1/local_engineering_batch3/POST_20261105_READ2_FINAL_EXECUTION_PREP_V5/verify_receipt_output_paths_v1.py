#!/usr/bin/env python3
"""Verify production-only receipt output paths without opening numeric arrays."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path, PurePosixPath


CATALOG_SHA = "4a3c9b2dc80f0509cb0e3ea9352681529502cd4644e6393d101b083e22029154"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
WORK = PurePosixPath("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
NEW_PARENTS = {
    "2021.05.14.00.01.18_veh-30",
    "2021.07.22.17.54.22_veh-17",
    "2021.07.23.00.10.00_veh-47",
}


def sha_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit("usage: verify_receipt_output_paths_v1.py CATALOG OUTPUT_JSON")
    catalog_path = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()
    catalog_raw = catalog_path.read_bytes()
    if sha_bytes(catalog_raw) != CATALOG_SHA:
        raise RuntimeError("catalog SHA differs")
    catalog = json.loads(catalog_raw.decode("utf-8"))
    rows = []
    new_rows = []
    for pin in catalog["receipts"]:
        receipt_path = Path(pin["path"])
        if not receipt_path.is_absolute() or receipt_path.is_symlink() or not receipt_path.is_file():
            raise RuntimeError(f"receipt path missing/not regular: {pin['parent_log']}")
        raw = receipt_path.read_bytes()
        if sha_bytes(raw) != pin["sha256"]:
            raise RuntimeError(f"receipt SHA differs: {pin['parent_log']}")
        receipt = json.loads(raw.decode("utf-8"))
        if not (
            receipt["contract_id"] == CONTRACT
            and receipt["parent_log"] == pin["parent_log"]
            and receipt["role"] == pin["role"]
            and receipt["status"] == "ENGINEERING_ACCEPTED"
            and receipt["numeric_arrays_read_by_receipt"] is False
        ):
            raise RuntimeError(f"receipt identity/status differs: {pin['parent_log']}")
        role_output = PurePosixPath(receipt["role_output_dir"])
        if not role_output.is_absolute() or WORK not in role_output.parents:
            raise RuntimeError(f"role_output_dir outside WORK: {pin['parent_log']}")
        text = str(role_output)
        if "/runtime/" in text or text.endswith("/runtime") or "/data/h5/" in text or text.endswith("/data/h5"):
            raise RuntimeError(f"role_output_dir enters forbidden tree: {pin['parent_log']}")
        if role_output.parts[-2:] != ("formal_output", pin["role"]):
            raise RuntimeError(f"role_output_dir suffix differs: {pin['parent_log']}")
        row = {
            "parent_log": pin["parent_log"],
            "role": pin["role"],
            "receipt_sha256": pin["sha256"],
            "role_output_dir": text,
        }
        rows.append(row)
        if pin["parent_log"] in NEW_PARENTS:
            new_rows.append(row)
    if len(rows) != 352 or {row["parent_log"] for row in new_rows} != NEW_PARENTS:
        raise RuntimeError("catalog/new-parent coverage differs")
    digest = sha_bytes(
        json.dumps(rows, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    )
    result = {
        "schema": "skillformer_read2_receipt_output_path_certificate_v1",
        "status": "PASS_LOCAL_METADATA_ONLY_NOT_EXECUTION_AUTHORIZATION",
        "catalog_sha256": CATALOG_SHA,
        "receipt_count": len(rows),
        "all_under_work": True,
        "all_outside_runtime_and_data_h5": True,
        "all_match_formal_output_role_suffix": True,
        "all_numeric_arrays_read_by_receipt_false": True,
        "ordered_rows_sha256": digest,
        "three_former_gaps": sorted(new_rows, key=lambda row: row["parent_log"]),
        "server_connected": False,
        "numeric_arrays_opened": False,
    }
    output.parent.mkdir(parents=True, exist_ok=False)
    output.write_bytes((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"status": "PASS", "receipt_count": len(rows), "sha256": sha_bytes(output.read_bytes())}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
