"""Write offline-only observations without invoking the observer or checker."""
import base64
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ATTEMPT = "cl417-ab-rehearsal-offline-device"
RUN_ID = "0123456789abcdef" * 2
GPU = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
PATH = f"mx_shadow/runtime/{ATTEMPT}/runs/{RUN_ID}/"
CFG = "/pure-fixture/mx_shadow/code/configs/shadow.json"
CFG_SHA = "a" * 64


def encoded(obj):
    return json.dumps(obj, sort_keys=True).encode()


def envelope(raw, path):
    return {"path": path, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "raw_b64": base64.b64encode(raw).decode()}


def main():
    lock_sha = "b" * 64
    state = {"sha256": "c" * 64, "bytes": 70}
    entry_argv = ["python", "-B", "/pure-fixture/mx_shadow/code/train_entry.py", "--mode", "train",
                  "--config", CFG, "--config-sha256", CFG_SHA]
    job_argv = ["python", "-B", "-I", "-S", "/pure-fixture/mx_shadow/code/job_formal_local.py"]
    launch_argv = list(entry_argv)
    launch_argv[2] = "/pure-fixture/mx_shadow/code/entry_launcher.py"
    run = {"run_identity": ATTEMPT, "config_file_sha256": CFG_SHA, "argv": entry_argv[2:]}
    initial = {"pid": 10, "entries": [{"device": "cuda:0"}], "non_persistent_buffers": [{"device": "cuda:0"}],
               "position": {"epoch": 1, "batch_idx": 0, "global_step": 0, "lightning_current_epoch": 0},
               "state_file": state}
    forward = {"position": {"epoch": 1, "global_step": 0, "lightning_current_epoch": 0}}
    records = {
        "attempt": envelope(encoded({"attempt_id": ATTEMPT, "site": "newslab-server-241",
                                     "uid": 1000090, "lock_sha256": lock_sha}), "records/attempt_started.json"),
        "sequence": envelope(encoded({"attempt_id": ATTEMPT, "wrapper_returncode": 0}), "records/sequence_result.json"),
        "job_pid": envelope(b"3\n", "mx_shadow/code/job/job.pid"),
        "watch_log": envelope(encoded({"event": "arm_launched", "job_pid": "3"}), "control/watcher/watch.log"),
        "job_out": envelope(encoded({"section": "job_start", "pid": 3}) + b"\n" +
                            encoded({"section": "step_start", "id": ATTEMPT, "argv": launch_argv}),
                            "mx_shadow/code/job/job.out"),
        "run_record": envelope(encoded(run), PATH + "run_record.json"),
        "initial": envelope(encoded(initial), PATH + "initial_state_record.json"),
        "forward": envelope(encoded(forward), PATH + "initial_state_first_forward.json"),
        "budget_log": envelope(encoded({"kind": "synthetic_budget_record"}), PATH + "budget_log.jsonl"),
        "step_log": envelope(encoded({"epoch": 1, "batch_idx": 0}), PATH + "step_log_rank0.jsonl"),
    }
    gpu_event = {"kind": "gpu_bus_checked", "device": 0, "bus_id": "0000:04:00.0", "bound_bus_id": "00000000:04:00.0"}
    events = [gpu_event, {"kind": "initial_state_recorded", "record_sha256": records["initial"]["sha256"]},
              {"kind": "initial_state_first_forward", "record_sha256": records["forward"]["sha256"]}]
    records["run_events"] = envelope(b"\n".join(encoded(row) for row in events), PATH + "run_events.jsonl")
    identity = {"uid": 1000090, "cgroup": "0::/fixture/attempt", "pid_namespace": "pid:[4026550123]"}
    job = {**identity, "pid": 20103, "ppid": 20100, "nspid": [20103, 3], "start_ticks": 100,
           "pgid": 20103, "sid": 20103, "argv": job_argv, "visible": {"CL417_SHADOW_ATTEMPT": ATTEMPT}}
    entry = {**identity, "pid": 20110, "ppid": 20103, "nspid": [20110, 10], "start_ticks": 120,
             "pgid": 20110, "sid": 20110, "argv": entry_argv,
             "visible": {"CUDA_VISIBLE_DEVICES": "1", "CL417_SHADOW_ATTEMPT": ATTEMPT}}
    proof = {"attempt_id": ATTEMPT, "run_id": RUN_ID, "lock_sha256": lock_sha, "capture_host": "newslab-server-241",
             "capture_boot_id": "5e33a879-2c4d-414a-be3b-8bebd437acb4",
             "observer_host_pid_ns": "pid:[4026531836]", "approved_observer_host_pid_ns": "pid:[4026531836]",
             "approved_gpu_index": 1, "approved_gpu_bdf": "00000000:04:00.0", "approved_gpu_uuid": GPU,
             "card_query": {"rc": 0, "stdout": f"1, 00000000:04:00.0, {GPU}, 1000, 32607\n"},
             "compute_query": {"rc": 0, "stdout": f"20110, {GPU}\n"},
             "state_file": state, "job": job, "job_after": job, "entry": entry, "entry_after": entry, "records": records}
    with (HERE / "device_observation_fixture.json").open("xb") as output:
        output.write(encoded(proof) + b"\n")


if __name__ == "__main__":
    main()
