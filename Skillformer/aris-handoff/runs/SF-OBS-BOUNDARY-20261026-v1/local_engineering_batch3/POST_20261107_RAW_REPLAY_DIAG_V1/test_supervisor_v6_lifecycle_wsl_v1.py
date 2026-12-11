"""N11: real Linux /proc, sessions, supervisor v6, watchdog, and process churn."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), *(str(HERE.parent / name) for name in
    ("POST_20261106_DETACHED_LAUNCH_V1", "POST_20261106_SHARED_GPU_V1"))]

import a4_detached_supervisor_v6 as sup

PROC = Path("/proc")
COMMAND = [sys.executable, "-I", "-B", str(Path(__file__).resolve())]


def stage(root):
    checks = {}
    (root / "gpu_checks").mkdir()
    for phase in ("startup", "post_load"):
        raw = sup.canonical({"schema": "skillformer_gpu_capacity_observation_v1", "phase": phase,
                             "checked_at_utc": sup.stamp(), "cap_mib": 7168, "required_free_mib": 9216,
                             "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": [],
                             "gpu_count": 1, "memory_used_mib": 0, "memory_total_mib": 16384,
                             "utilization_gpu_pct": 0, "compute_process_count": 0, "free_mib": 16384})
        (root / "gpu_checks" / f"{phase}.json").write_bytes(raw)
        checks[phase] = sup.digest(raw)
    (root / "replay").mkdir()
    files = {"replay/diag.json": b'{"fixture":true}\n', "replay/steps.jsonl": b'{"step":1}\n'}
    for name, raw in files.items():
        (root / name).write_bytes(raw)
    sys.stdout.buffer.write(sup.canonical({"status": "REPLAY_COMPLETE", "gpu_checks_sha256": checks,
                                          "replay_sha256": {name: sup.digest(raw) for name, raw in files.items()}}))


def launch_doc(root):
    return json.loads((root / "launch_fixture.json").read_bytes())


def supervise(root, scenario, fd):
    launch = launch_doc(root)
    real_scan, real_read = sup.supervisor_scan.scan, sup.proc.bounded_file
    transient_end = time.monotonic() + 4.5
    fixture_ids = []

    def churn(scope, deadline, **kwargs):
        if scenario == "normal" or (scenario == "transient" and time.monotonic() >= transient_end):
            return real_scan(scope, deadline, **kwargs)
        env = dict(os.environ)
        env.pop(sup.proc.MARKER)
        command = [sys.executable, "-I", "-B", "-c", "import sys; sys.stdin.buffer.read(1)"]
        with subprocess.Popen(command, env=env, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL) as child:
            path = PROC / str(child.pid)
            row = sup.proc.proc_stat(path, deadline)

            def reap_after_real_environ(name, cap, limit):
                raw = real_read(name, cap, limit)
                if name == path / "environ":
                    # Schedule a real exit/reap between two actual stat reads.
                    child.stdin.close()
                    child.wait(timeout=1)
                    fixture_ids.append({key: row[key] for key in sup.proc.EXCLUDED_FIELDS})
                return raw

            try:
                with patch.object(sup.proc, "bounded_file", reap_after_real_environ):
                    return real_scan(scope, deadline, **kwargs)
            finally:
                child.stdin.close()

    with os.fdopen(fd, "wb", closefd=True), patch.object(sup.supervisor_scan, "scan", churn):
        sup.supervise(root, launch, [*COMMAND, "stage", str(root)], fd, test_session=os.getsid(0))
    (root / "fixture_identities.json").write_bytes(sup.canonical(fixture_ids))


def watch(root, scenario):
    return 0 if sup.watchdog(root, launch_doc(root), [*COMMAND, "supervise", str(root), scenario],
                             test_session="isolated") else 2


def exercise(root, scenario):
    root.mkdir()
    entry = f"a4_n11_{scenario}"
    marker = entry + ":1:" + os.urandom(16).hex()
    origin = time.monotonic()
    launch = {"entry": entry, "remote_root": str(root), "plan_sha256": "2" * 64, "marker": marker,
              "origin": origin, "timeouts": {"inner": 3, "remote_hard": 34},
              "limits": {"output_bytes": 8 << 20, "return_bytes": 16 << 20},
              "server_started_at": sup.stamp(), "verified_files": {}, "gpu_memory_cap_mib": 7168}
    (root / "launch_fixture.json").write_bytes(sup.canonical(launch))
    invocation = subprocess.run([*COMMAND, "watch", str(root), scenario], start_new_session=True,
                                env=dict(os.environ, **{sup.proc.MARKER: marker}), capture_output=True, timeout=38)
    assert invocation.returncode == 0 and invocation.stderr == b"", invocation.stderr
    state = json.loads((root / "state.json").read_bytes())
    watchdog = json.loads((root / "watchdog.json").read_bytes())
    trace = state["cleanup"]
    ids = []
    if scenario != "normal":
        fixtures = {item["pid"]: item for item in json.loads((root / "fixture_identities.json").read_bytes())}
        ids = [item for row in trace for item in row["unknown_details"] if item["pid"] in fixtures]
        assert ids and all(item == fixtures[item["pid"]] for item in ids), (scenario, fixtures, ids, state["status"])
        assert all(item["pid"] not in fixtures for row in trace for item in row["signals"])
        assert all(item["pid"] not in fixtures for item in watchdog["signals"])
        assert all(not (PROC / str(pid)).exists() for pid in fixtures)
    term = sup.proc.times(origin, launch["timeouts"])["term"]
    if scenario == "persistent":
        assert state["status"] == "CLEANUP_UNVERIFIED" and not (root / "result.json").exists()
        assert watchdog["status"] == "CLEARED" and watchdog["scans"][0]["phase"] == "term"
        assert trace[-1]["census"]["unknown"] > 0 and trace[-1]["round"] > 6
        assert 0.8 <= term - trace[-1]["at_monotonic"] <= 1.8
    else:
        assert state["status"] == "COMPLETE" and watchdog["status"] == "NOT_NEEDED"
        result = json.loads((root / "result.json").read_bytes())
        assert result["task"]["child_exit"] == 0 and result["task"]["status"] == "REPLAY_COMPLETE"
        assert result["cleanup"] == trace and trace[-1]["census"]["unknown"] == 0
        if scenario == "normal":
            assert all(row["census"]["unknown"] == 0 for row in trace)
        else:
            assert trace[-1]["round"] > 6
    return {"supervisor_status": state["status"], "watchdog_status": watchdog["status"],
            "rounds": trace[-1]["round"], "retained_unknown_counts": [row["census"]["unknown"] for row in trace],
            "last_scan_before_term_seconds": term - trace[-1]["at_monotonic"],
            "unknown_identity_sample": ids[0] if ids else None,
            "watchdog_term_unknown": watchdog["scans"][0]["census"]["unknown"]}


def main(argv):
    if not argv:
        with tempfile.TemporaryDirectory(prefix="a4_nonfinite_n11_") as folder:
            cases = {name: exercise(Path(folder) / name, name) for name in ("normal", "transient", "persistent")}
        sys.stdout.buffer.write(sup.canonical({"python": sys.executable, "version": sys.version.split()[0],
                                              "real_proc": True, "real_subprocesses": True,
                                              "gpu_observations_synthetic": True, "cases": cases}))
        return 0
    mode, value, *rest = argv
    root = Path(value)
    if mode == "watch":
        return watch(root, rest[0])
    if mode == "supervise":
        supervise(root, rest[0], int(rest[1]))
    elif mode == "stage":
        stage(root)
    else:
        raise ValueError("unknown fixture role")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
