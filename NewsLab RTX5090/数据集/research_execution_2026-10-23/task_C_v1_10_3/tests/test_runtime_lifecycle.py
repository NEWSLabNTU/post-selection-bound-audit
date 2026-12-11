"""Real local v1.2 RPC/subprocess; SDK and Linux process fence explicitly mocked."""
import copy
import json
import os
import subprocess
import sys
from pathlib import Path
from fixtures_v19 import Server, write, binding, normal_fixture, ROOT
from runtime_contract import tree_snapshot, RuntimeGuard, no_writers
from native_h5_ledger_adapter import tree_allocated_bytes


def make(server, case="success"):
    rp, sp, _ = normal_fixture(server, 128 << 20)
    spec = json.loads(sp.read_text())
    spec["lifecycle"] = "separate-runtime-preexit-held-postexit-close-v1"
    spec["readonly_maps"] = {"path": "TEST_ONLY_SYNTHETIC_SDK", "sha256": "0"*64}
    for n, item in enumerate(spec["recordings"]):
        item["runtime"] = {"task_id": "runtime-"+str(n), "component": "synthetic-runtime",
            "initial_logical_bytes": 64 << 20, "maximum_logical_bytes": 64 << 20}
    if case == "runtime_exhausted":
        spec["recordings"][0]["runtime"].update(initial_logical_bytes=1, maximum_logical_bytes=1)
    # Keep the original fixture files; publish a new bound sidecar/request.
    new = server.root / "dispatch-v110.json"; write(new, spec)
    req = json.loads(rp.read_text()); req.update(dispatch_spec_path=str(new), dispatch_spec_sha256=binding(new)["sha256"])
    if case in ("live_writer", "close_failure"):
        req["fixture_case"] = case
    p = server.root / "request-v110.json"; write(p, req)
    return p


def main(base):
    base.mkdir(parents=True, exist_ok=False)
    cases = []
    for name in ("success", "live_writer", "close_failure", "prehold_shrink", "extra_held"):
        server = Server(base / name)
        try:
            req = make(server, name)
            if name == "extra_held":
                r = server.client.reserve(task_id="unrelated-held", stage="scenes", component="test",
                    output_root=str(server.root/"never-written"), bytes_requested=1<<20)
                server.client.hold(token=r["token"], actual_written_bytes=0, reason="test only")
            env = dict(os.environ)
            if name == "prehold_shrink":
                env["TASK_C_TEST_PREHOLD_SHRINK"] = "1"
            p = subprocess.run([sys.executable, "-B", str(ROOT/"tests"/"fixture_dispatch.py"), str(req)],
                capture_output=True, env=env, timeout=45)
            assert p.stdout, p.stderr.decode(errors="replace")
            receipt = json.loads(p.stdout.splitlines()[-1])
            status = server.client.status()
            if name == "success":
                assert p.returncode == 0, receipt
                assert [r["state"] for r in status["reservations"]] == ["COMMITTED", "CLOSED_RESIDUAL"]*2 + ["COMMITTED"]
                assert receipt["committed_bytes"] == status["stages"]["scenes"]["committed_bytes"]
                for rec in receipt["recordings"]:
                    assert tree_snapshot(Path(rec["output_root"])) == rec["publish_commit_snapshot"]
                    assert not (Path(rec["output_root"])/".runtime").exists()
                    assert rec["runtime_hold"]["measured_actual_bytes"] > rec["runtime_close"]["committed_residual_bytes"]
                    assert rec["timing"]["converter_ready_unix_ns"] > rec["timing"]["spawn_unix_ns"]
                    assert rec["timing"]["publish_committed_unix_ns"] > rec["timing"]["exit_observed_unix_ns"]
            else:
                assert p.returncode != 0, receipt
                assert not any(r["state"] == "COMMITTED" for r in status["reservations"])
                assert len(status["reservations"]) == (1 if name == "extra_held" else 2)
                if name == "prehold_shrink":
                    assert status["reservations"][1]["state"] == "ACTIVE"  # no fabricated higher actual
                elif name != "extra_held":
                    assert status["reservations"][1]["state"] == "HELD"
            write(server.root/"receipt.json", receipt); write(server.root/"status.json", status)
            cases.append({"case": name, "status": "PASS", "exit_code": p.returncode})
        finally:
            server.stop()
    # Direct real-RPC runtime ceiling denial: no implicit extension or file write.
    server = Server(base/"runtime_cap")
    try:
        root = server.root/"runtime"
        r = server.client.reserve(task_id="cap", stage="scenes", component="test", output_root=str(root), bytes_requested=8192)
        root.mkdir(); (root/"owned.bin").write_bytes(b"x"*8192)
        guard = RuntimeGuard(server.client, r, root, server.root/"publication")
        try: guard.authorize_remaining()
        except RuntimeError: pass
        else: raise AssertionError("runtime exhausted cap accepted")
        assert server.client.status()["reservations"][0]["actual_written_bytes"] == 0
        cases.append({"case": "runtime_cap_rejects_no_extension", "status": "PASS"})
    finally: server.stop()
    if sys.platform != "linux":
        try: no_writers({"pid":1,"start_ticks":1,"session_id":1}, [], {})
        except RuntimeError: pass
        else: raise AssertionError("non-Linux proof accepted")
        cases.append({"case": "real_process_fence_refuses_windows", "status": "PASS"})
    result = {"status":"PASS", "cases":cases, "v1_2_rpc":"REAL_LOCAL", "worker_processes":"REAL_LOCAL_SERIAL",
        "SDK":"SYNTHETIC", "Linux_exit_identity_and_scan":"MOCKED_IN_TEST_ONLY_NOT_VALIDATED",
        "production_authorized":False, "server_connected":False, "D_real_two_recording_acceptance":"REQUIRED_NOT_RUN"}
    write(base/"RESULT.json", result); print(json.dumps(result))

if __name__ == "__main__": main(Path(sys.argv[1]).resolve())
