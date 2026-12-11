"""Check A1–A4 and B1–B3 against offline captures. Never starts a process."""
import json
import re

from observe_ab import order_positions, snapshot
from preflight_ab import check_isolation, sha256

POSITION = {"epoch": 1, "batch_idx": 0, "global_step": 0, "lightning_current_epoch": 0}
FORWARD_POSITION = {k: v for k, v in POSITION.items() if k != "batch_idx"}
RNG_KEYS = {f"{key}_state_sha256" for key in ("python", "numpy", "torch", "cuda", "loader_generator")}
OBJECT_KEYS = ("pl_module_is_built_model", "lightning_module_is_pl_module",
               "strategy_model_is_pl_module", "training_mode")


def state_digest(entries):
    return sha256(json.dumps({e["name"]: e["sha256"] for e in entries}, sort_keys=True).encode())


def hex_digest(value):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value) is not None


def one_event(rows, kind):
    return [event for event in rows if event["kind"] == kind]


def judge(observation, config, pins):
    checked = {name: [] for name in ("A1", "A2", "A3", "A4", "B1", "B2", "B3")}

    def check(group, field, value, expected):
        ok = type(value) is type(expected) and value == expected
        checked[group].append({"field": field, "observed": value, "expected": expected, "ok": ok})

    def order(group, rows, names):
        indices = order_positions(rows, names)
        check(group, "/".join(names), indices is not None and indices == sorted(indices), True)

    def equal_counts(group, field, sample, keys):
        counts = [sample.get(key) for key in keys]
        check(group, field, all(type(n) is int and n >= 0 for n in counts) and len(set(counts)) == 1, True)

    raw, initial, forward = snapshot(observation)
    events = observation["events"]
    isolation = observation["isolation_observation"]
    attach = observation["launch"]
    card = config["candidate"]["card"]
    check_isolation(isolation, config, pins, check)

    for layer in ("watcher", "start", "job"):
        snap = observation["cards"][layer]
        check("A2", f"{layer} index and bus", [snap["index"], snap["bdf"]], [card["index"], card["bdf"]])
        check("A2", f"{layer} GPU UUID", snap["uuid"], observation["cards"]["watcher"]["uuid"])
        check("A2", f"{layer} memory gate", type(snap["free_mib"]) is int and snap["free_mib"] >= card["min_free_mib"], True)
        check("A2", f"{layer} MPS count", snap["mps"], 0)
        if layer != "start":  # start labels the snapshot, the watcher and job check ownership
            check("A2", f"{layer} owner gate", [snap["own_compute"], snap["owner_known"]], [0, True])
    check("A2", "GPU UUID present", bool(re.fullmatch(r"GPU-[0-9a-f-]+", observation["cards"]["watcher"]["uuid"])), True)
    check("A2", "job gate disposition", observation["cards"]["job"]["decision"], "free_enough:A")
    order("A2", events, ("watcher_card", "start_card", "job_card", "launcher_spawn"))

    proc = attach["proc"]
    check("A3", "exactly one detached job", attach["job_count"], 1)
    check("A3", "three PID receipts", attach["job_pids"], [proc["pid"]] * 3)
    check("A3", "live identity", [proc["start_ticks"], attach["receipt_start_ticks"]], [proc["start_ticks"]] * 2)
    check("A3", "job session", [proc["pgid"], proc["sid"], proc["cgroup"]], [proc["pid"], proc["pid"], isolation["cgroup"]])
    check("A3", "UID/current cgroup", [proc["uid"], attach["entry_cgroup"]], [isolation["uid"], isolation["cgroup"]])
    check("A3", "interpreter flags and fresh mode", [proc["python_flags"], attach["mode"]],
          [config["shadow"]["child_python_flags"], "train"])
    expected_argv = [isolation["root"] + "/deploy/" + name for name in ("job_formal_local.py", "entry_launcher.py")]
    check("A3", "job/launcher argv", [proc["argv_program"], attach["launcher_argv_program"]], expected_argv)
    check("A3", "configuration digest at launcher", attach["launcher_cfg_sha"], attach["bound_cfg_sha"])
    check("A3", "configuration digest at preflight", attach["bound_cfg_sha"], isolation["launch_inputs"]["config"]["sha256"])
    check("A3", "configuration digest present", hex_digest(attach["bound_cfg_sha"]), True)
    check("A3", "job retains same identity after start", attach["post_start_identity"], [proc["pid"], proc["start_ticks"]])
    check("A3", "post-start observation seconds", attach["watched_seconds"] >= config["candidate"]["post_start_seconds"], True)
    order("A3", events, ("deploy_checked", "job_start", "start_exit", "arm_launched"))

    receipt = observation["custody"]
    check("A4", "one attempt, no resends", [receipt["host_ledger_count"], receipt["resend_count"]], [1, 0])
    if receipt["delivery_receipt"] is not None:
        check("A4", "delivery and VM/host ledgers",
              [receipt["delivery_receipt"], receipt["vm_attempt"]], [receipt["host_attempt"]] * 2)

    position = initial.get("position")
    check("B1", "initial schema and position", [initial.get("schema"), position], ["cl612-initial-state-v1", POSITION])
    check("B1", "objects and training mode", {k: initial["objects"].get(k) for k in OBJECT_KEYS},
          {k: True for k in OBJECT_KEYS})
    check("B1", "record tied to launched entry",
          [initial.get("pid"), initial.get("run_dir")], [attach["entry_pid"], attach["entry_dir"]])
    build = initial["build_point"]
    check("B1", "CPU build digest", [build["devices"], build["equal_to_first_pass"], build["param_bytes_sha256"]],
          [["cpu"], True, initial["param_bytes_sha256"]])
    check("B1", "CPU build digest re-derived", state_digest(build["entries"]), build["param_bytes_sha256"])
    buffers = initial["non_persistent_buffers"]
    devices = sorted({e["device"] for e in initial["entries"] + buffers})
    check("B1", "one bound CUDA device", devices, [observation["entry_device"]])
    check("B1", "recorded CUDA device", re.fullmatch(r"cuda:[0-9]+", observation["entry_device"]) is not None, True)
    order("B1", events, ("launcher_spawn", "cpu_build", "cuda_move", "initial_state_recorded"))

    state = initial["state_file"]
    entries = initial["entries"]
    check("B2", "state file hash and size", [sha256(raw["initial_state"]), len(raw["initial_state"])],
          [state["sha256"], state["bytes"]])
    check("B2", "state filename/writer and positive bounded size",
          [state["name"], state["writer"], 0 < state["bytes"] <= state["limit_bytes"]],
          ["initial_model_state.pt", "entry_budget.save_state_bounded", True])
    check("B2", "state entry count and unique names", [len(set(e["name"] for e in entries)), len(entries) > 0],
          [initial["entry_count"], True])
    check("B2", "valid state entry digests", all(hex_digest(e["sha256"]) for e in entries), True)
    check("B2", "aggregate tensor digest", state_digest(entries), initial["param_bytes_sha256"])
    after = initial["rng_after"]
    check("B2", "same five RNG digests", [set(after) == RNG_KEYS, all(hex_digest(v) for v in after.values()),
                                        after == initial["rng_before"], initial["rng_unchanged"]],
          [True, True, True, True])
    equal_counts("B2", "allocations unchanged at batch start", initial["cuda_allocations"], ("before", "after_copy", "after_save"))
    order("B2", events, ("before_save", "state_bounded_write", "after_save", "initial_state_recorded"))
    check("B2", "after_save receipt", one_event(events, "after_save"),
          [{"kind": "after_save", "passed": True, "path": state["name"], "state_sha256": state["sha256"]}])
    check("B2", "initial event identity",
          one_event(events, "initial_state_recorded"),
          [{"kind": "initial_state_recorded", "record_sha256": sha256(raw["initial_record"]),
            "state_file_sha256": state["sha256"], "param_bytes_sha256": initial["param_bytes_sha256"]}])

    check("B3", "first forward schema and binding",
          [forward["schema"], forward["position"], forward["pid"], forward["run_dir"]],
          ["cl612-first-forward-v1", FORWARD_POSITION, attach["entry_pid"], attach["entry_dir"]])
    check("B3", "first training submodule", bool(forward["module"]), True)
    check("B3", "unchanged values and diff lists",
          [forward["at_first_step"], forward["equal_to_batch_start"], forward["differing_entries"],
           forward["differing_non_persistent"], forward["non_persistent_buffers"]],
          [True, True, [], [], buffers])
    check("B3", "two recorded parameter hashes", [forward["param_bytes_sha256"], forward["batch_start_param_bytes_sha256"]],
          [initial["param_bytes_sha256"]] * 2)
    check("B3", "I7 cross-point RNG", [forward["rng"], forward["rng_equal_to_batch_start_after"]], [after, True])
    check("B3", "no RNG change within forward capture", forward["capture_rng_unchanged"], True)
    equal_counts("B3", "allocations unchanged at first forward", forward["cuda_allocations"], ("before", "after_copy"))
    check("B3", "forward event identity", one_event(events, "initial_state_first_forward"),
          [{"kind": "initial_state_first_forward", "record_sha256": sha256(raw["first_forward"]),
            "module": forward["module"], "param_bytes_sha256": forward["param_bytes_sha256"]}])
    order("B3", events, ("initial_state_recorded", "initial_state_first_forward", "first_step_record"))

    statuses = {group: ("PASS" if all(row["ok"] for row in rows) else "FAIL") for group, rows in checked.items()}
    if statuses["A4"] == "PASS" and receipt["delivery_receipt"] is None:
        statuses["A4"] = "UNKNOWN"
    return statuses, checked
