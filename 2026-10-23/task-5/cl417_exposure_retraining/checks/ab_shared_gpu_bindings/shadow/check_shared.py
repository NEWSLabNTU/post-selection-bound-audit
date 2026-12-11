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


def check(capture):
    observed = {}

    def want(field, value, expected):
        observed[field] = {"observed": value, "expected": expected, "ok": value == expected}

    records = capture["records"]
    required = ("attempt", "sequence", "job_pid", "watch_log", "job_out", "run_events",
                "initial", "forward", "budget_log", "step_log")
    missing = [name for name in required if records.get(name) is None]
    if capture.get("state_file") is None:
        missing.append("initial_model_state.pt")
    if missing:
        return {"status": "UNKNOWN", "missing": missing, "checks": observed}

    attempt = json.loads(raw_record(records, "attempt"))
    sequence = json.loads(raw_record(records, "sequence"))
    initial = json.loads(raw_record(records, "initial"))
    forward = json.loads(raw_record(records, "forward"))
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
    want("recorded entry PID belongs to observed process", initial["pid"] in entry["nspid"], True)
    want("stable observer identity", job["start_ticks"] > 0 and entry["start_ticks"] > 0, True)
    for key in ("card_query", "compute_query"):
        want(key + " rc", capture[key]["rc"], 0)
    boards = [[v.strip() for v in row] for row in csv.reader(capture["card_query"]["stdout"].splitlines())]
    apps = [[v.strip() for v in row] for row in csv.reader(capture["compute_query"]["stdout"].splitlines())]
    uuid = capture["approved_gpu_uuid"]
    if not re.fullmatch(r"GPU-[0-9a-fA-F-]+", uuid) or not entry["nspid"]:
        raise ValueError("uncorroborated GPU or PID mapping")
    want("physical board present", len([r for r in boards if len(r) == 5 and r[2] == uuid]), 1)
    want("observed host entry PID physically active on UUID",
         [r[1] for r in apps if len(r) == 2 and r[0] == str(entry["nspid"][0])], [uuid])
    want("entry sees one UUID by UUID token", entry["visible"].get("CUDA_VISIBLE_DEVICES"), uuid)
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
