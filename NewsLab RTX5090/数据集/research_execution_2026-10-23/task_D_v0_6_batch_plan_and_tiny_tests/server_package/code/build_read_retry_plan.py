#!/usr/bin/env python3
"""Create a fresh load/read-only retry plan over attempt3 conversion artifacts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


PARENT = Path("/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10")
SOURCE = PARENT / "attempt3"
ROOT = PARENT / "attempt4"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    plan = json.loads((SOURCE / "config/read_acceptance_plan.json").read_text(encoding="utf-8"))
    plan["authorization_scope"] = (
        "load/read-only retry after attempt3 completed both isolated conversions; "
        "one simultaneous two-directory load_data call per model; no conversion or ledger write"
    )
    plan["isolation_root"] = str(ROOT)
    fixed = ROOT / "inputs/tiny_test_batches.json"
    mapping = ROOT / "inputs/scenario_mapping.json"
    plan["fixed_tiny_batches"]["path"] = str(fixed)
    plan["scenario_mapping"] = str(mapping)
    for model in ("autobot", "wayformer"):
        plan["models"][model]["dataset_config"]["cache_path"] = str(ROOT / "cache" / model)
    plan_path = ROOT / "config/read_acceptance_plan.json"
    plan_path.write_text(json.dumps(plan, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    preconditions = {
        "schema": "task-d-read-retry-preconditions-v0.1",
        "status": "PASS",
        "attempt": 4,
        "reason": "attempt3 model import failed before load_data because conversion environment lacked h5py",
        "source_attempt3_conversion_outputs_reused_read_only": True,
        "source_attempt3_controller_exitcode": int((SOURCE / "logs/controller.exitcode").read_text().strip()),
        "source_batch_directories": [item["path"] for item in plan["batch_directories"]],
        "source_batch_manifests": {
            batch: sha256_file(SOURCE / "inputs" / batch / "production_manifest.json")
            for batch in ("isolated-tiny-01", "isolated-tiny-02")
        },
        "source_conversion_stderr_bytes": {
            batch: (SOURCE / "logs" / (batch + ".convert.stderr")).stat().st_size
            for batch in ("isolated-tiny-01", "isolated-tiny-02")
        },
        "attempt3_isolated_ledger": str(SOURCE / "ledger/isolated.sqlite3"),
        "attempt3_isolated_endpoint": str(SOURCE / "ledger/isolated.sock"),
        "attempt4_cache_absent_before_run": {
            model: not (ROOT / "cache" / model).exists() for model in ("autobot", "wayformer")
        },
        "attempt4_work_directory": str(ROOT / "work"),
        "attempt4_results_directory": str(ROOT / "results"),
        "production_ledger_opened": False,
        "production_ledger_basis": "retry code reads only concrete attempt3 artifacts and does not inspect a production ledger",
        "gpu_allowed": False,
        "load_data_workers": 1,
        "threads": 1,
        "max_data_num": [42, 36],
        "starting_frame": [0, 0],
        "plan_sha256": sha256_file(plan_path),
        "fixed_tiny_batches_sha256": sha256_file(fixed),
        "scenario_mapping_sha256": sha256_file(mapping),
    }
    if not all(preconditions["attempt4_cache_absent_before_run"].values()):
        raise SystemExit("attempt4 cache root existed before read test")
    (ROOT / "evidence/preconditions.json").write_text(
        json.dumps(preconditions, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": "PASS", "plan": str(plan_path), "plan_sha256": preconditions["plan_sha256"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
