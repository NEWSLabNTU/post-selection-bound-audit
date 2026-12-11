#!/usr/bin/env python3
"""Require exact identity agreement for AutoBot and Wayformer across two batches."""
import argparse
import json
from collections import Counter
from pathlib import Path


def counter_from_rows(rows, field):
    return Counter({
        (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]), str(row["target_id"])):
        int(row[field]) for row in rows if int(row[field])
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", action="append", nargs=3, metavar=("ID", "AUTOBOT_JSON", "WAYFORMER_JSON"), required=True)
    parser.add_argument("--output-json", required=True)
    args = parser.parse_args()
    if len(args.batch) != 2:
        raise SystemExit("exactly two --batch entries are required")
    union_expected = {"autobot": Counter(), "wayformer": Counter()}
    union_actual = {"autobot": Counter(), "wayformer": Counter()}
    seen_by_batch = {}
    checks = []
    for batch_id, ab_path, wf_path in args.batch:
        models = {}
        for model, path in (("autobot", ab_path), ("wayformer", wf_path)):
            report = json.loads(Path(path).read_text(encoding="utf-8"))
            if report["batch_id"] != batch_id or report["model"] != model:
                raise SystemExit("batch/model label mismatch: {} {}".format(batch_id, model))
            expected = counter_from_rows(report["identity_rows"], "expected_count")
            actual = counter_from_rows(report["identity_rows"], "actual_count")
            models[model] = (report, expected, actual)
            union_expected[model].update(expected)
            union_actual[model].update(actual)
        same_expected = models["autobot"][1] == models["wayformer"][1]
        both_pass = all(models[m][0]["status"] == "PASS" for m in models)
        cross_batch_duplicates = bool(set(seen_by_batch).intersection(models["autobot"][1]))
        seen_by_batch.update({key: batch_id for key in models["autobot"][1]})
        checks.append({
            "batch_id": batch_id, "same_expected_identities": same_expected,
            "both_models_pass": both_pass, "cross_batch_duplicate_expected_identity": cross_batch_duplicates,
            "expected_targets": sum(models["autobot"][1].values()),
        })
    union_expected_same = union_expected["autobot"] == union_expected["wayformer"]
    union_actual_same = union_actual["autobot"] == union_actual["wayformer"]
    status = "PASS" if (
        all(c["same_expected_identities"] and c["both_models_pass"] and not c["cross_batch_duplicate_expected_identity"] for c in checks)
        and union_expected_same and union_actual_same
        and union_expected["autobot"] == union_actual["autobot"]
    ) else "FAIL"
    result = {
        "schema": "task-e-two-batch-two-model-union-v0.1", "status": status,
        "checks": checks, "union_expected_same_between_models": union_expected_same,
        "union_actual_same_between_models": union_actual_same,
        "union_expected_targets": sum(union_expected["autobot"].values()),
        "union_actual_targets_autobot": sum(union_actual["autobot"].values()),
        "union_actual_targets_wayformer": sum(union_actual["wayformer"].values()),
    }
    out = Path(args.output_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
    print(json.dumps(result, sort_keys=True))
    return 0 if status == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())

