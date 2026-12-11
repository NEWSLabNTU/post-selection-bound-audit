"""Fail-closed validator for the non-writer remaining-peak input to Gate F.

This tool does not estimate missing values.  It only accepts exact byte counts with
evidence references and computes the maximum additional non-writer allocation over
explicitly enumerated execution stages.  Existing bytes already reflected in df
must be marked current_df=true and are excluded from the additional requirement.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


REQUIRED_COMPONENTS = {
    "source_zip",
    "extracted_db",
    "scenarionet",
    "retained_dev_cache",
    "h5_nonwriter_temp",
    "checkpoint",
    "action_labels",
    "logs",
}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ACCOUNTING_SCOPES = {"current_df", "nonwriter_future", "writer_budget"}


def validate_and_compute(document: dict) -> dict:
    if document.get("schema") != "nonwriter-stage-peak-ledger-v1":
        raise ValueError("unsupported ledger schema")
    components = document.get("components")
    stages = document.get("stages")
    required_stages = document.get("required_stages")
    if not isinstance(components, list) or not isinstance(stages, list) or not stages:
        raise ValueError("components and at least one stage are required")
    if not isinstance(required_stages, list) or not required_stages or len(required_stages) != len(set(required_stages)):
        raise ValueError("required_stages must be a non-empty unique list")

    by_id: dict[str, dict] = {}
    accounting_keys: set[str] = set()
    for row in components:
        cid = row.get("id")
        if not isinstance(cid, str) or not cid or cid in by_id:
            raise ValueError(f"invalid or duplicate component id: {cid!r}")
        value = row.get("upper_bound_bytes")
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{cid}: exact non-negative upper_bound_bytes required")
        evidence = row.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            raise ValueError(f"{cid}: at least one evidence reference required")
        for item in evidence:
            if not isinstance(item, dict) or not item.get("locator") or not SHA256_RE.fullmatch(str(item.get("sha256", ""))):
                raise ValueError(f"{cid}: evidence must bind locator and lowercase SHA256")
        scope = row.get("accounting_scope")
        if scope not in ACCOUNTING_SCOPES:
            raise ValueError(f"{cid}: invalid accounting_scope")
        key = row.get("accounting_key")
        if not isinstance(key, str) or not key or key in accounting_keys:
            raise ValueError(f"{cid}: missing or duplicate accounting_key")
        accounting_keys.add(key)
        if scope == "current_df":
            if not row.get("observed_at") or not row.get("filesystem"):
                raise ValueError(f"{cid}: current_df requires same-time observed_at and filesystem")
            if row.get("future_action") not in {"retain", "delete"}:
                raise ValueError(f"{cid}: rebuilt/copied bytes require a separate nonwriter_future component")
        elif row.get("future_action") not in {"create", "rebuild", "copy", "retain", "delete"}:
            raise ValueError(f"{cid}: explicit future_action required")
        by_id[cid] = row

    missing_classes = REQUIRED_COMPONENTS - {row.get("class") for row in components}
    if missing_classes:
        raise ValueError(f"missing required component classes: {sorted(missing_classes)}")

    stage_ids = [stage.get("id") for stage in stages]
    if len(stage_ids) != len(set(stage_ids)) or set(stage_ids) != set(required_stages):
        raise ValueError("stage ids must exactly cover required_stages")
    stage_rows = []
    for stage in stages:
        sid = stage.get("id")
        active = stage.get("active_components")
        if not isinstance(sid, str) or not sid or not isinstance(active, list):
            raise ValueError("each stage needs id and active_components")
        unknown = sorted(set(active) - set(by_id))
        if unknown:
            raise ValueError(f"{sid}: unknown components {unknown}")
        if len(active) != len(set(active)):
            raise ValueError(f"{sid}: duplicate active component")
        additional = sum(by_id[c]["upper_bound_bytes"] for c in active if by_id[c]["accounting_scope"] == "nonwriter_future")
        stage_rows.append({"id": sid, "additional_nonwriter_bytes": additional})

    peak = max(row["additional_nonwriter_bytes"] for row in stage_rows)
    return {
        "schema": "nonwriter-stage-peak-result-v1",
        "nonwriter_remaining_peak_bytes": peak,
        "stages": stage_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    raw = args.ledger.read_bytes()
    document = json.loads(raw)
    result = validate_and_compute(document)
    result["input_sha256"] = hashlib.sha256(raw).hexdigest()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
