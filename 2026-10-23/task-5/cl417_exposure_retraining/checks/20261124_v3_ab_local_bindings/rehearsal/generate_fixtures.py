"""Generate deterministic synthetic JSON under this local review directory."""
import base64
import json
import struct

from preflight_ab import PACK, PROGRAMS, sha256


def dump(data):
    return json.dumps(data, ensure_ascii=True, indent=2, sort_keys=True).encode() + b"\n"


def b64(raw):
    return base64.b64encode(raw).decode("ascii")


def synthetic_input():
    rows = [
        {"sample_id": f"synthetic-{i}", "history_xy": [[i, 0], [i + 1, 0], [i + 2, 0]],
         "target_xy": [[i + 3, 0], [i + 4, 0]], "valid": [True, True]}
        for i in range(4)
    ]
    return {"schema": "cl417-ab-synthetic-review-input-v1", "origin": "synthetic-only",
            "loader_compatibility": "unverified", "rows": rows,
            "preceding_terminal_fixture": {"state": "completed_finished",
                                           "result": {"terminal_state": "finished"}}}


def example(config, pins, synthetic_bytes):
    shadow = config["shadow"]
    root = shadow["root"]
    run_dir = root + "/runtime/" + shadow["run_id"]
    cgroup = "/cl417-ab/offline-fixture"
    pid, entry_pid, ticks, uid = 321, 322, 2001, 1001
    card = config["candidate"]["card"]
    gpu = {"index": card["index"], "bdf": card["bdf"], "free_mib": 16384,
           "uuid": "GPU-00000000-0000-0000-0000-000000000042",
           "mps": 0, "own_compute": 0, "owner_known": True}
    digest = sha256(struct.pack("<f", 0.5))
    entries = [{"name": "weight", "shape": [1], "dtype": "torch.float32", "device": "cuda:0", "sha256": digest}]
    auxiliary = [{"name": "mask", "shape": [1], "dtype": "torch.bool", "device": "cuda:0", "sha256": sha256(b"\x01")}]
    state_digest = sha256(json.dumps({"weight": digest}, sort_keys=True).encode())
    rng = {f"{name}_state_sha256": sha256(name.encode())
           for name in ("python", "numpy", "torch", "cuda", "loader_generator")}
    position = {"epoch": 1, "batch_idx": 0, "global_step": 0, "lightning_current_epoch": 0}
    state = b"CL417 synthetic fixture state bytes; not a Torch state file\n"
    state_sha = sha256(state)
    initial = {
        "schema": "cl612-initial-state-v1", "position": position, "pid": entry_pid, "run_dir": run_dir,
        "objects": {k: True for k in ("pl_module_is_built_model", "lightning_module_is_pl_module",
                                    "strategy_model_is_pl_module", "training_mode")},
        "param_bytes_sha256": state_digest, "entry_count": 1, "entries": entries, "non_persistent_buffers": auxiliary,
        "state_file": {"name": "initial_model_state.pt", "writer": "entry_budget.save_state_bounded",
                       "sha256": state_sha, "bytes": len(state), "limit_bytes": 4096},
        "rng_before": rng, "rng_after": rng, "rng_unchanged": True,
        "cuda_allocations": {"before": 12, "after_copy": 12, "after_save": 12},
        "build_point": {"devices": ["cpu"], "equal_to_first_pass": True, "param_bytes_sha256": state_digest,
                        "entries": [dict(entries[0], device="cpu")]},
    }
    forward = {
        "schema": "cl612-first-forward-v1", "position": {key: v for key, v in position.items() if key != "batch_idx"},
        "pid": entry_pid, "run_dir": run_dir, "module": "synthetic_projection", "at_first_step": True,
        "equal_to_batch_start": True, "differing_entries": [], "differing_non_persistent": [],
        "non_persistent_buffers": auxiliary, "param_bytes_sha256": state_digest,
        "batch_start_param_bytes_sha256": state_digest, "rng": rng, "rng_equal_to_batch_start_after": True,
        "capture_rng_unchanged": True, "cuda_allocations": {"before": 12, "after_copy": 12},
    }
    launch_objects = {
        "config": {"run_id": shadow["run_id"], "data_sha256": sha256(synthetic_bytes), "mode": "train"},
        "payload": {"run_id": shadow["run_id"], "intent": "offline-fixture"},
        "job": {"run_id": shadow["run_id"], "kind": "offline-fixture"},
    }
    launch_inputs = {name: {"blob_b64": b64(dump(obj)), "sha256": sha256(dump(obj))}
                     for name, obj in launch_objects.items()}
    cfg_sha = launch_inputs["config"]["sha256"]
    events = [{"kind": name} for name in ("watcher_card", "start_card", "deploy_checked", "job_start",
                                         "job_card", "launcher_spawn", "cpu_build", "cuda_move",
                                         "before_save", "state_bounded_write")]
    events += [
        {"kind": "after_save", "passed": True, "path": "initial_model_state.pt", "state_sha256": state_sha},
        {"kind": "initial_state_recorded", "record_sha256": sha256(dump(initial)),
         "state_file_sha256": state_sha, "param_bytes_sha256": state_digest},
        {"kind": "initial_state_first_forward", "record_sha256": sha256(dump(forward)),
         "module": forward["module"], "param_bytes_sha256": state_digest},
        {"kind": "first_step_record"}, {"kind": "start_exit"}, {"kind": "arm_launched"},
    ]
    return {
        "evidence_kind": "synthetic-offline", "entry_device": "cuda:0",
        "isolation_observation": {
            "run_id": shadow["run_id"], "root": root, "uid": uid, "cgroup": cgroup, "data_origin": shadow["data_origin"],
            "isolation": {"private_pid": True, "private_mount": True, "network_denied": True,
                          "production_visible": False, "credential_visible": False},
            "mounts": [{"role": k, "mode": mode, "resolved": root + "/" + k} for k, mode in sorted(shadow["filesystems"].items())],
            "resolved_fixture_links": [root + "/fixtures/synthetic_inputs.json"], "fresh": ["fresh-train", False, None],
            "source_sha": {item: pins[item]["sha256"] for item in PROGRAMS}, "launch_inputs": launch_inputs,
        },
        "cards": {"watcher": dict(gpu), "start": dict(gpu), "job": dict(gpu, decision="free_enough:A")},
        "launch": {
            "job_count": 1, "job_pids": [pid] * 3, "receipt_start_ticks": ticks,
            "proc": {"pid": pid, "uid": uid, "start_ticks": ticks, "pgid": pid, "sid": pid,
                     "cgroup": cgroup, "python_flags": ["-B", "-I", "-S"], "argv_program": root + "/deploy/job_formal_local.py"},
            "mode": "train", "entry_pid": entry_pid, "entry_dir": run_dir, "entry_cgroup": cgroup,
            "launcher_argv_program": root + "/deploy/entry_launcher.py", "launcher_cfg_sha": cfg_sha,
            "bound_cfg_sha": cfg_sha, "post_start_identity": [pid, ticks], "watched_seconds": 120,
        },
        "custody": {"delivery_receipt": "offline-fixture", "vm_attempt": "offline-fixture",
                    "host_attempt": "offline-fixture", "host_ledger_count": 1, "resend_count": 0},
        "raw_b64": {"initial_record": b64(dump(initial)), "first_forward": b64(dump(forward)), "initial_state": b64(state)},
        "events": events,
    }


def main():
    config = json.loads((PACK / "shadow_config.json").read_bytes())
    pins = json.loads((PACK / "rehearsal/source_pins.json").read_bytes())
    fixtures = PACK / "fixtures"
    fixtures.mkdir(exist_ok=True)
    synthetic = dump(synthetic_input())
    observation = dump(example(config, pins, synthetic))
    for name, data in (("synthetic_inputs.json", synthetic), ("observations.json", observation)):
        with (fixtures / name).open("xb") as f:
            f.write(data)
        print(f"{name} bytes={len(data)} sha256={sha256(data)}")


if __name__ == "__main__":
    main()
