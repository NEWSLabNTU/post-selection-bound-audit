"""Check attempt, process, physical UUID, and original first-batch evidence association."""
import argparse
import base64
import csv
import json
import re
from pathlib import Path

from shared_common import digest


def raw_record(records, name):
    record = records.get(name)
    if record is None:
        raise KeyError(name)
    raw = base64.b64decode(record["raw_b64"], validate=True)
    if len(raw) != record["bytes"] or digest(raw) != record["sha256"]:
        raise ValueError(f"invalid captured bytes: {name}")
    return raw


def jlines(raw):
    return [json.loads(line) for line in raw.splitlines() if line.strip()]


def normalize_bdf(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-fA-F]{4,8}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-7]", value):
        raise ValueError("PCI BDF unavailable or malformed")
    domain, bus, device = value.upper().split(":")
    return f"{domain.zfill(8)}:{bus}:{device}"


def capture_identity(item):
    return {name: item[name] for name in ("pid", "ppid", "pid_namespace", "nspid",
                                         "start_ticks", "uid", "pgid", "sid", "cgroup", "argv", "visible")}


def config_identity(argv):
    path_index = argv.index("--config") + 1
    sha_index = argv.index("--config-sha256") + 1
    sha = argv[sha_index]
    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise ValueError("configuration digest unavailable")
    return [argv[path_index], sha]


def check(capture):
    observed = {}

    def want(field, value, expected):
        observed[field] = {"observed": value, "expected": expected, "ok": value == expected}

    if capture.get("status") == "UNKNOWN":
        return {"status": "UNKNOWN", "reason": capture.get("reason")}
    records = capture["records"]
    required = ("attempt", "sequence", "job_pid", "watch_log", "job_out", "run_record", "run_events",
                "initial", "forward", "budget_log", "step_log")
    missing = [name for name in required if records.get(name) is None]
    if capture.get("state_file") is None:
        missing.append("initial_model_state.pt")
    missing.extend(name for name in ("capture_boot_id", "observer_host_pid_ns", "approved_observer_host_pid_ns",
                                     "job_after", "entry_after", "run_id", "approved_gpu_bdf",
                                     "approved_gpu_index", "approved_gpu_uuid") if capture.get(name) is None)
    if missing:
        return {"status": "UNKNOWN", "missing": missing, "checks": observed}

    attempt = json.loads(raw_record(records, "attempt"))
    sequence = json.loads(raw_record(records, "sequence"))
    initial = json.loads(raw_record(records, "initial"))
    forward = json.loads(raw_record(records, "forward"))
    run_record = json.loads(raw_record(records, "run_record"))
    events = jlines(raw_record(records, "run_events"))
    job_rows = jlines(raw_record(records, "job_out"))
    watch_rows = jlines(raw_record(records, "watch_log"))
    budget = jlines(raw_record(records, "budget_log"))
    steps = jlines(raw_record(records, "step_log"))
    job, entry = capture["job"], capture["entry"]
    want("attempt", [attempt["attempt_id"], sequence["attempt_id"]], [capture["attempt_id"]] * 2)
    want("lock and host", [attempt["lock_sha256"], attempt["site"]], [capture["lock_sha256"], capture["capture_host"]])
    want("wrapper receipt", sequence["wrapper_returncode"], 0)
    want("account", [job["uid"], entry["uid"]], [attempt["uid"]] * 2)
    want("entry tagged", entry["visible"].get("CL417_SHADOW_ATTEMPT"), capture["attempt_id"])
    want("cgroup matches job", entry["cgroup"], job["cgroup"])
    want("job and entry are independent identities", entry["pid"] != job["pid"], True)
    want("job PID receipt", int(raw_record(records, "job_pid").strip()) in job["nspid"], True)
    named_starts = [row.get("pid") for row in job_rows if row.get("section") == "job_start"]
    want("one native job_start", len(named_starts) == 1 and named_starts[0] in job["nspid"], True)
    want("one bound arm_launched", len([row for row in watch_rows if row.get("event") == "arm_launched"
                                       and str(row.get("job_pid")) in {str(pid) for pid in job["nspid"]}]), 1)
    if not job["nspid"] or not entry["nspid"]:
        return {"status": "UNKNOWN", "missing": ["PID namespace mapping"], "checks": observed}
    want("observer in bound host PID view", capture["observer_host_pid_ns"], capture["approved_observer_host_pid_ns"])
    want("capture boot identity", bool(re.fullmatch(r"[0-9a-f-]{36}", capture["capture_boot_id"])), True)
    want("host PID endpoints", [job["nspid"][0], entry["nspid"][0]], [job["pid"], entry["pid"]])
    want("entry pid namespace matches job", entry["pid_namespace"], job["pid_namespace"])
    want("entry host parent is this job", entry["ppid"], job["pid"])
    want("recorded entry PID is observed process's inner PID", initial["pid"], entry["nspid"][-1])
    want("positive process start ticks", job["start_ticks"] > 0 and entry["start_ticks"] > 0, True)
    want("stable job around NVML query", capture_identity(capture["job_after"]), capture_identity(job))
    want("stable entry around NVML query", capture_identity(capture["entry_after"]), capture_identity(entry))
    for key in ("card_query", "compute_query"):
        if capture[key]["rc"] != 0:
            return {"status": "UNKNOWN", "missing": [key + " successful output"], "checks": observed}
        want(key + " rc", capture[key]["rc"], 0)
    run_id = capture["run_id"]
    if not re.fullmatch(r"[0-9a-f]{32}", run_id):
        raise ValueError("native run UUID unavailable")
    runtime = "mx_shadow/runtime/" + capture["attempt_id"] + "/runs/" + run_id + "/"
    for key, name in (("run_record", "run_record.json"), ("run_events", "run_events.jsonl"),
                      ("initial", "initial_state_record.json"), ("forward", "initial_state_first_forward.json"),
                      ("budget_log", "budget_log.jsonl"), ("step_log", "step_log_rank0.jsonl")):
        want(key + " bound native run path", records[key]["path"], runtime + name)
    launch_rows = [row for row in job_rows
                   if row.get("section") == "step_start" and row.get("id") == capture["attempt_id"]]
    if not launch_rows:
        return {"status": "UNKNOWN", "missing": ["native attempt step_start"], "checks": observed}
    want("one job launch for attempt", len(launch_rows), 1)
    path, config_sha = config_identity(entry["argv"])
    want("observed entry and job share configuration", config_identity(launch_rows[0]["argv"]), [path, config_sha])
    want("native runtime record bound to entry", [run_record["run_identity"], run_record["config_file_sha256"]],
         [capture["attempt_id"], config_sha])
    want("native runtime entry argv", config_identity(run_record["argv"]), [path, config_sha])
    gpu_events = [(i, row) for i, row in enumerate(events) if row.get("kind") == "gpu_bus_checked"]
    if not gpu_events:
        return {"status": "UNKNOWN", "missing": ["same entry's gpu_bus_checked event"], "checks": observed}
    want("one native logical device mapping event", len(gpu_events), 1)
    event_index, gpu_event = gpu_events[0]
    expected_bdf = normalize_bdf(capture["approved_gpu_bdf"])
    want("entry logical device 0 maps to approved BDF",
         [gpu_event["device"], normalize_bdf(gpu_event["bus_id"]), normalize_bdf(gpu_event["bound_bus_id"])],
         [0, expected_bdf, expected_bdf])
    first_evidence = [i for i, row in enumerate(events)
                      if row.get("kind") in ("initial_state_recorded", "initial_state_first_forward")]
    if not first_evidence:
        return {"status": "UNKNOWN", "missing": ["original first-batch events"], "checks": observed}
    want("entry BDF observed before first-batch evidence", event_index < first_evidence[0], True)
    boards = [[v.strip() for v in row] for row in csv.reader(capture["card_query"]["stdout"].splitlines())]
    apps = [[v.strip() for v in row] for row in csv.reader(capture["compute_query"]["stdout"].splitlines())]
    uuid = capture["approved_gpu_uuid"]
    if not re.fullmatch(r"GPU-[0-9a-fA-F-]+", uuid) or not entry["nspid"]:
        raise ValueError("uncorroborated GPU or PID mapping")
    if any(len(row) != 5 for row in boards) or any(len(row) != 2 for row in apps):
        return {"status": "UNKNOWN", "missing": ["parseable NVML rows"], "checks": observed}
    selected = [row for row in boards if row[0] == str(capture["approved_gpu_index"])]
    if not selected:
        return {"status": "UNKNOWN", "missing": ["approved index NVML board row"], "checks": observed}
    want("unique board identity", len([row for row in boards if row[2] == uuid]), 1)
    want("NVML index BDF UUID association", [[normalize_bdf(row[1]), row[2]] for row in selected],
         [[expected_bdf, uuid]])
    mine = [row[1] for row in apps if row[0] == str(entry["nspid"][0])]
    if not mine:
        return {"status": "UNKNOWN", "missing": ["observed host entry PID NVML process row"], "checks": observed}
    want("observed host entry PID physically active on UUID",
         mine, [uuid])
    want("candidate index token retained", entry["visible"].get("CUDA_VISIBLE_DEVICES"),
         str(capture["approved_gpu_index"]))
    tensors = initial["entries"] + initial["non_persistent_buffers"]
    want("entry logical CUDA devices", sorted({t["device"] for t in tensors}), ["cuda:0"])
    state = initial["state_file"]
    want("original initial state file SHA and length", capture["state_file"],
         {"sha256": state["sha256"], "bytes": state["bytes"]})
    want("initial first-batch position", initial["position"], {"epoch": 1, "batch_idx": 0,
         "global_step": 0, "lightning_current_epoch": 0})
    want("forward first-step position", forward["position"], {"epoch": 1, "global_step": 0,
         "lightning_current_epoch": 0})
    ordered = [e for e in events if e.get("kind") in ("initial_state_recorded", "initial_state_first_forward")]
    want("native ordered events and recorded-file SHA", [(e.get("kind"), e.get("record_sha256")) for e in ordered],
         [("initial_state_recorded", records["initial"]["sha256"]),
          ("initial_state_first_forward", records["forward"]["sha256"])])
    want("first step observed", bool(steps) and steps[0].get("epoch") == 1 and steps[0].get("batch_idx") == 0, True)
    want("native budget evidence present", bool(budget), True)
    return {"status": "MATCH" if all(row["ok"] for row in observed.values()) else "MISMATCH", "checks": observed}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("capture", type=Path)
    args = p.parse_args()
    try:
        result = check(json.loads(args.capture.read_bytes()))
    except (KeyError, ValueError, TypeError, OSError) as exc:
        result = {"status": "UNKNOWN", "reason": str(exc)}
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "MATCH" else 2


if __name__ == "__main__":
    raise SystemExit(main())
