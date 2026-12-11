"""Isolated synthetic SDK/Windows identity seam, never shipped in code/."""
import atexit
import json
import os
import sys
import tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import recording_worker as worker
import production_entry as converter

owned = None

def loader():
    global owned
    owned = tempfile.TemporaryDirectory(prefix="owned-test-", dir=os.environ["TMPDIR"])
    (Path(owned.name) / "module.py").write_bytes(b"x" * 8192)
    atexit.register(owned.cleanup)

def build(row, dbroot, maproot):
    if row.get("fixture_case") == "convert_failure":
        raise RuntimeError("synthetic converter failure")
    return "scene-" + str(row["actual_anchor_timestamp_us"]) + ".pkl", {
        "metadata": {"scenario_id": row["start_token"], "sdc_id": "ego", "order_marker": row["actual_anchor_timestamp_us"]},
        "fixture": "x" * 4097}

worker.proc_identity = lambda pid: {"pid": pid, "start_ticks": 123, "session_id": pid,
    "process_group_id": pid, "parent_pid": os.getppid()}
worker.install_no_detach_boundary = lambda *args: {"policy":"no-python-child-or-detach-v1", "TEST_ONLY_WINDOWS_MOCK":True}
worker.load_sdk = loader
worker.validate_maps = lambda *a, **k: None  # synthetic SDK only; not in code/
class FakeMaps:
    def __init__(self, binding, root):
        self.receipt = {"status": "READONLY_MAP_BINDING_VERIFIED", "policy_binding": binding,
            "store": "local", "source_write_permission_added": False, "ensure_calls": ["TEST_ONLY"]}
    def finish(self):
        return self.receipt
worker.install_readonly_maps = FakeMaps
converter.build_converted_anchor = build
if os.environ.get("TASK_C_TEST_PREHOLD_SHRINK") == "1":
    original = worker.RuntimeGuard.hold_actual
    def shrink(self):
        owned.cleanup()  # only this isolated fixture's own files
        return original(self)
    worker.RuntimeGuard.hold_actual = shrink
raise SystemExit(worker.main())
