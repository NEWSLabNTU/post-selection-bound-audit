"""Build the local artifact inventory and parse native Python syntax without importing entries."""
import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = {
    "cpu_probe.py": "Frozen local CPU probe",
    "cpu_cases.json": "Frozen CPU shape and positive/negative contract",
    "records/cpu_pre_run.sha256": "Pre-execution CPU input digests",
    "records/cpu_probe.txt": "Raw local measured results",
    "records/h5py_download.txt": "From official PyPI, Windows CPU tooling only",
    "records/h5py_install.txt": "Local no-index dependency installation from the recorded wheel",
    "offline_deps/h5py-3.13.0-cp39-cp39-win_amd64.whl": "Local H5 dependency wheel, not a site runtime pin",
    "fixtures/positive/probe/train/0.h5": "Generated wholly synthetic positive H5",
    "fixtures/positive/probe/train/file_list.pkl": "Synthetic H5 index, Windows-bound path",
    "fixtures/missing_key/probe/train/0.h5": "Synthetic negative, one key omitted from one group",
    "fixtures/missing_key/probe/train/file_list.pkl": "Index for single-key negative",
    "fixtures/synthetic_basis.json": "CPU fixture-only acceptance basis, no approval",
    "fixtures/synthetic_bindings.json": "Local fixture SHA bindings, no production authority",
    "fixtures/synthetic_frozen_roots.json": "Local fixture root, file list and basis checks",
    "fixtures/synthetic_membership.jsonl": "Local 128-row expected membership",
    "shadow/site_lock.pending.json": "Pending site inputs, no execution authority",
    "shadow/native_observation_contract.json": "Prepared lab approval/schema and observation mapping",
    "shadow/lab_common.py": "Prepared lab path and approval bindings",
    "shadow/start_shadow.py": "Prepared guarded lab entry, not executed",
    "shadow/observe_native.py": "Prepared native local collector, not executed",
    "shadow/check_native.py": "Prepared evidence association checker, not executed",
    "shadow/native_case_plan.json": "Prepared native identity and receipt cases, not executed",
    "inventory_local.py": "Point-named local inventory and syntax parser",
    "records/native_pre_scan.sha256": "Digests pinned before native syntax check",
}

SOURCES = {
    "autobot_dataset.py": "candidate-pinned AutoBot constructor, retained bytes",
    "base_dataset.py": "candidate-pinned cache data path, retained bytes",
    "common_utils.py": "candidate-pinned helper, retained bytes",
    "entry_samples.py": "candidate-pinned membership and binding, retained bytes",
    "entry_determinism.py": "candidate-pinned shuffle trace, retained bytes",
    "entry_config.py": "candidate-pinned configuration validation, retained bytes",
    "train_entry.py": "r3 candidate program, retained bytes; never imported or called",
    "entry_launcher.py": "candidate launcher, retained bytes; not executed",
    "entry_stop.py": "candidate controlled stop, retained bytes; not executed",
    "job_formal_local.py": "candidate job, retained bytes; not executed",
}

FILES.update({"shadow/sources/" + name: info for name, info in SOURCES.items()})
records = []
for relative, origin in FILES.items():
    path = ROOT / relative
    data = path.read_bytes()
    if path.suffix == ".py" and path.parent == ROOT / "shadow":
        ast.parse(data, filename=relative)
    records.append({"path": relative, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "origin": origin})
with (ROOT / "bundle_inventory.json").open("x", encoding="utf-8") as f:
    json.dump({"files": records, "syntax_only": ["shadow/lab_common.py", "shadow/start_shadow.py",
                      "shadow/observe_native.py", "shadow/check_native.py"], "launch_files_executed": 0},
              f, indent=2, sort_keys=True)
    f.write("\n")
print(f"BUNDLE_STATIC_INVENTORY files={len(records)} native_python_parsed=4 native_executed=0")
