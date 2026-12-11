"""Inventory only the named outputs and frozen preparation sources."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GROUPS = {
    "static_derivation": ["derive_shared.py", "records/derive_pre.sha256", "records/derive_shared.txt",
        "shadow/shared_common.py", "shadow/start_shared.py", "shadow/launcher.diff",
        "shadow/observe_shared.py", "shadow/check_shared.py", "shadow/observer.diff",
        "shadow/watch_shared.py", "shadow/watcher.diff", "shadow/start_gate.diff",
        "shadow/start_241.sh", "shadow/code_pins.json", "staged/verify_deploy.py",
        "staged/shadow_sequence.sh", "staged/site_lock.shared.pending.json", "staged/shared_contract.json"],
    "static_validation": ["audit_shared.py", "records/audit_pre.sha256", "records/audit_shared.txt",
        "static_shell_check.sh", "records/shell_pre.sha256", "records/static_shell_check.txt"],
    "ssh_once_and_local_recovery": ["read_241_shared.sh", "records/ssh_pins.txt", "records/ssh_wrapper.txt",
        "recover_241_sources.py", "records/recover_pre.sha256", "records/recover.txt",
        "interpret_snapshot.py", "records/snapshot_pre.sha256", "records/snapshot.txt",
        "recovered/unitraj/datasets/types.py", "recovered/unitraj/utils/visualization.py",
        "recovered/unitraj/configs/config.yaml", "recovered/unitraj/configs/method/autobot.yaml"],
    "wsl_cpu_and_fixtures": ["linux_probe_env.py", "records/wsl_inventory.txt", "records/linux_env.txt",
        "records/linux_env_pre.sha256", "records/linux_pip.txt", "prepare_linux_wheels.py",
        "records/linux_cpu_wheel.txt", "records/linux_cpu_dependencies.txt", "records/linux_wheel_unpack.txt",
        "linux_four_cases.json", "linux_four_workers.py", "records/linux_four_workers.txt", "records/linux_four_pre.sha256",
        "linux_case/fixtures/positive/probe/train/0.h5", "linux_case/fixtures/positive/probe/train/file_list.pkl",
        "linux_case/fixtures/synthetic_bindings.json", "linux_case/fixtures/synthetic_basis.json",
        "linux_case/fixtures/synthetic_frozen_roots.json", "linux_case/fixtures/synthetic_membership.jsonl"],
}
items = []
for origin, names in GROUPS.items():
    for relative in names:
        path = ROOT / relative
        raw = path.read_bytes()
        items.append({"path": relative, "origin": origin, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
with (ROOT / "bundle_inventory.json").open("x", encoding="utf-8") as f:
    json.dump({"files": items, "cpu_dependency_wheels": "records/linux_wheel_unpack.txt",
               "dynamic_deployment": "PENDING", "candidate_bytes_modified": False}, f, indent=2, sort_keys=True)
    f.write("\n")
print(f"SHARED_BUNDLE files={len(items)} dynamic_deployment=PENDING")
