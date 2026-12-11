"""Read-only per-parent D2 grid acceptance; never edits rows or certificates."""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v3 as c

ASSEMBLER_SHA = "7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b"
PREP = c.HERE.parent / "POST_20261102_K_PREP_TOOLS_V1"
FILTER_SHA = "995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3"


def read_certificate(pin):
    raw = c.read_pin(pin, 8 << 20)
    value = json.loads(raw)
    c.require(c.canon(value).rstrip(b"\n") == raw, "certificate canonical bytes differ")
    return value


def compare(report, spec, certificate):
    deadline = time.monotonic()+600
    v1 = c.load_exact(PREP / "formal_anchor_inventory_assemble_v1.py", ASSEMBLER_SHA, "kr1_d2_certificate_assembler")
    filt = c.load_exact(c.TOOLS / "formal_a_lidar_filter_v4.py", FILTER_SHA, "kr1_d2_nearest_grid_filter")
    c.require(filt.TOLERANCE_US == 150000, "approved filter tolerance differs")
    bounds = {"max_parents": 512, "max_rows": 2_000_000}
    parents, expected, total = v1._certificate_index(certificate, spec["d2_roles"], bounds, deadline)
    keys = {(x["role"], x["parent_log"]) for x in spec["parents"] if x["role"] in spec["d2_roles"]}
    c.require(set(expected) == keys, "certificate does not exactly cover declared D2 parents")
    c.require(report["schema"] == "skillformer_k_db_metadata_read_report_v1"
              and report["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
              and report["status"] == "READ_ONLY_METADATA_COMPLETE"
              and report["parents"] == spec["parents"] and report["d2_roles"] == spec["d2_roles"],
              "D2 report identity/scope differs")
    rows = report["d2_anchor_rows"]
    c.require(isinstance(rows, list) and len(rows) <= bounds["max_rows"], "D2 row limit exceeded")
    actual = {key: [] for key in keys}
    for row in rows:
        c.require(time.monotonic() < deadline, "D2 acceptance time limit exceeded")
        c.require(isinstance(row, dict) and set(row) == {
            "role", "parent_log", "grid_timestamp_us", "anchor_timestamp_us"}, "D2 row fields differ")
        key = (row["role"], row["parent_log"])
        grid = row["grid_timestamp_us"]
        c.require(key in keys and type(grid) is int and grid > 0, "D2 row outside scope")
        anchor = row["anchor_timestamp_us"]
        c.require(anchor is None or (type(anchor) is int and anchor > 0), "invalid D2 anchor timestamp")
        actual[key].append(row)
    counts, differences, mappings = [], [], []
    for key in sorted(keys):
        entry, grids = expected[key]
        count_match = len(actual[key]) == entry["extractor_grid_count"]
        mapped, offsets, parent_mappings = [], set(), []
        grid_mapping_valid, anchors_match = True, True
        max_anchor_offset = None
        for row in actual[key]:
            c.require(time.monotonic() < deadline, "D2 acceptance time limit exceeded")
            grid, anchor = row["grid_timestamp_us"], row["anchor_timestamp_us"]
            detail = {"role": key[0], "parent_log": key[1],
                      "extractor_grid_timestamp_us": grid, "anchor_timestamp_us": anchor,
                      "certificate_grid_timestamp_us": None, "offset_us": None,
                      "anchor_offset_us": None, "mapping_error": None}
            try:
                index, ideal = filt._nearest_grid(grid, entry["origin_us"], entry["extractor_grid_count"])
            except filt.FilterError as exc:
                grid_mapping_valid = False
                detail["mapping_error"] = str(exc)
                parent_mappings.append(detail)
                continue
            mapped.append(index)
            offset = grid-ideal
            offsets.add(offset)
            detail.update(certificate_grid_timestamp_us=ideal, offset_us=offset)
            if anchor is not None:
                anchor_offset = anchor-ideal
                detail["anchor_offset_us"] = anchor_offset
                maximum = abs(anchor_offset)
                max_anchor_offset = maximum if max_anchor_offset is None else max(max_anchor_offset, maximum)
                anchors_match = anchors_match and maximum < filt.TOLERANCE_US
            parent_mappings.append(detail)
        one_to_one = (grid_mapping_valid and len(mapped) == len(grids)
                      and len(set(mapped)) == len(grids)
                      and set(mapped) == set(range(len(grids))))
        unique_offset = grid_mapping_valid and len(offsets) == 1
        offset_valid = unique_offset and abs(next(iter(offsets))) < filt.TOLERANCE_US
        detail = {"role": key[0], "parent_log": key[1], "D2_grid_count": len(actual[key]),
                  "certificate_extractor_grid_count": entry["extractor_grid_count"],
                  "count_match": count_match, "mapping_one_to_one": one_to_one,
                  "offset_us": next(iter(offsets)) if unique_offset else None,
                  "observed_offsets_us": sorted(offsets), "offset_unique": unique_offset,
                  "offset_strictly_below_150ms": offset_valid,
                  "anchors_strictly_below_150ms": grid_mapping_valid and anchors_match,
                  "max_abs_anchor_offset_us": max_anchor_offset}
        counts.append(detail)
        mappings.extend(parent_mappings)
        if not (count_match and one_to_one and offset_valid and grid_mapping_valid and anchors_match):
            differences.append(detail)
    return {"schema": "skillformer_read1_d2_certificate_acceptance_v2",
            "status": "MATCH" if not differences else "D2_GRID_MISMATCH_REQUIRES_USER",
            "parent_count": len(keys), "certificate_total_grid_count": total,
            "D2_total_grid_count": len(rows), "parent_grid_counts": counts,
            "mismatches": differences, "mapping_records": mappings,
            "approved_filter_sha256": FILTER_SHA, "rows_modified": False}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("report", "spec", "certificate"):
        p.add_argument("--"+name, type=Path, required=True)
        p.add_argument("--"+name+"-sha256", required=True)
    args = p.parse_args(argv)
    try:
        report = json.loads(c.read_pin({"path": str(args.report.resolve()), "sha256": args.report_sha256}, c.REPORT_CAP))
        spec = json.loads(c.read_pin({"path": str(args.spec.resolve()), "sha256": args.spec_sha256}))
        c.require(report["spec_sha256"] == args.spec_sha256, "report/spec binding differs")
        certificate = read_certificate({"path": str(args.certificate.resolve()), "sha256": args.certificate_sha256})
        result = compare(report, spec, certificate)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("REFUSED: "+str(exc), file=sys.stderr)
        return 2
    encoded = c.canon(result)
    if len(encoded) > c.REPORT_CAP:
        print("REFUSED: mapping output exceeds byte cap", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(encoded)
    return 0 if result["status"] == "MATCH" else 4


if __name__ == "__main__":
    raise SystemExit(main())
