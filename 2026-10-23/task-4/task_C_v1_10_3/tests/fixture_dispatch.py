"""Windows-only test seams; real child + real RPC, fake SDK/kernel observations."""
import json
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import recording_dispatcher as dispatcher
import recording_lifecycle as lifecycle
dispatcher.require_linux = lambda: None
dispatcher.validate_maps = lifecycle.validate_maps = lambda *a, **k: None  # synthetic SDK ONLY
lifecycle.proc_identity = lambda pid: {"pid": pid, "start_ticks": 123, "session_id": pid,
    "process_group_id": pid, "parent_pid": os.getpid()}
lifecycle.worker_command = lambda: [sys.executable, "-B", str(Path(__file__).with_name("fixture_worker.py"))]

def fence(worker, roots, wait_evidence):
    return {"status": "PASS", "test_only": True, "proof": "SYNTHETIC_WINDOWS_NOT_REAL_LINUX"}
lifecycle.no_writers = fence
req = json.loads(Path(sys.argv[1]).read_text())
case = req.pop("fixture_case", None)
if case == "live_writer":
    def live(worker, roots, wait_evidence):
        raise RuntimeError("synthetic remaining writer reference")
    lifecycle.no_writers = live
if case == "close_failure":
    def failed_close(self, **kw):
        raise RuntimeError("synthetic close transport failure; no retry")
    dispatcher.LedgerClient.close_held = failed_close
try:
    print(json.dumps(dispatcher.RecordingDispatcher().dispatch(**req), sort_keys=True))
except BaseException as exc:
    print(json.dumps({"status": "FAIL", "error": str(exc), "native_failure": getattr(exc, "report", None)}, sort_keys=True))
    raise SystemExit(1)
