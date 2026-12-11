#!/usr/bin/env python3
"""Prove runtime expected counters come from the fixed D file, including ego mapping."""
import argparse
import importlib.util
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tiny-batches", required=True)
    parser.add_argument("--mapping", action="append", nargs=2, metavar=("BATCH_ID", "TEMPLATE"), required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    script = Path(__file__).resolve().parents[1] / "scripts" / "inspect_native_h5.py"
    spec = importlib.util.spec_from_file_location("task_e_inspector", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected_totals = {"isolated-tiny-01": 42, "isolated-tiny-02": 36}
    results = []
    for batch_id, mapping_path in args.mapping:
        payload = json.loads(Path(mapping_path).read_text(encoding="utf-8"))
        by_anchor = {}
        exact_sdc_ids = []
        for index, row in enumerate(payload["rows"]):
            anchor = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]))
            sdc_id = "exact-sdc-{}-{}".format(batch_id, index)
            exact_sdc_ids.append(sdc_id)
            by_anchor[anchor] = {"sdc_id": sdc_id}
        expected, fixed = module.build_expected(Path(args.tiny_batches), batch_id, by_anchor)
        if sum(expected.values()) != expected_totals[batch_id]:
            raise AssertionError("fixed expected total mismatch")
        if any(sum(v for key, v in expected.items() if key[2] == sdc_id) != 1 for sdc_id in exact_sdc_ids):
            raise AssertionError("each fixed anchor ego must map once to exact metadata.sdc_id")
        results.append({
            "batch_id": batch_id, "expected_targets": sum(expected.values()),
            "unique_expected_identities": len(expected), "exact_sdc_id_occurrences": 2,
            "request_identity_sha256": fixed["request_identity_sha256"], "status": "PASS",
        })
    if set(x["batch_id"] for x in results) != set(expected_totals):
        raise AssertionError("both fixed batches required")
    result = {"schema": "task-e-fixed-D-expected-test-v0.1", "status": "PASS", "batches": results}
    output = Path(args.output)
    if output.exists():
        raise SystemExit("refuse existing test output")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "output": str(output)}))


if __name__ == "__main__":
    main()

