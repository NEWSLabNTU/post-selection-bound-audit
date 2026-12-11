"""One-off, local WSL only: repeat the real receipt chain and keep the supervisor receipt of any failure."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, "/mnt/d/Codex/Skillformer/aris-handoff/tools")
import formal_scaleout_remote_worker_v11 as target
from test_formal_scaleout_worker_v11_real_receipt import RealReceiptFixture

COUNT = int(sys.argv[1])
fails = 0
for i in range(COUNT):
    for role in ("D0", "V0", "A"):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealReceiptFixture(root, role=role)
            try:
                fixture.run_real()
            except Exception as exc:
                fails += 1
                print("FAIL", i, role, type(exc).__name__, str(exc)[:200])
                evidence = fixture.request["evidence"]
                path = Path(evidence["supervisor_receipt"])
                if path.exists():
                    value = json.loads(path.read_bytes())
                    print({k: value.get(k) for k in ("status", "leader_exit_code", "group_clear", "final_measurement_complete",
                                                     "final_measurement_error", "errors", "monitor_error", "early_stop_trigger",
                                                     "final_limit_trigger", "final_cumulative", "final_output_bytes", "limits")})
                else:
                    print("no supervisor receipt")
                for name in ("stdout", "stderr"):
                    print(name, Path(evidence[name]).read_bytes()[:600])
print("runs", COUNT * 3, "fails", fails)
