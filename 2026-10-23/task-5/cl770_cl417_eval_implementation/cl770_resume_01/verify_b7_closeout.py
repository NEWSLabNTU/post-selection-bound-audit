"""Verify redacted B7 process evidence and the unchanged formal baseline."""
import hashlib
import json
from pathlib import Path
import sys
from collections import Counter


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"
STAGES = ("prepare", "mx_f3", "my_f3", "mx_score", "my_score", "mx_reconcile", "my_reconcile", "trigger", "p6")


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_receipt(number, host):
    root = LOG / f"{number}_{host}"
    meta = json.loads((root / "meta.json").read_bytes())
    raw = (root / "stdout.txt").read_bytes()
    err = (root / "stderr.txt").read_bytes()
    require(meta["n"] == number and meta["host"] == host and meta["rc"] == 0 and
            (meta["stdout_sha256"], meta["stderr_sha256"]) == (sha(raw), sha(err)), "receipt mismatch")
    print(f"RECEIPT {number} {meta['end']} {meta['stdout_sha256']}")
    return meta, raw.decode("utf-8").splitlines()


def selected(lines, start):
    return [json.loads(line[len(start):]) for line in lines if line.startswith(start)]


def roots_a0(lines):
    return tuple(selected(lines, prefix) for prefix in ("PIN ", "PACKAGE ", "DEV_CONTAINER_METADATA "))


def check_c(number):
    meta, training = read_receipt(number, "10.4.42.243")
    require(meta["request_sha256"] == "497be0df5a29cb9c803705342715f4c33819706a600168bd4ec6d979ff5ad006",
            "C resume request binding")
    prior_path = LOG / "3219_10.4.42.243/stdout.txt"
    prior = prior_path.read_bytes()
    require(sha(prior) == "e298698518a8d910a19a790fde3ba2fa10c739019143b63cd91e7877ff2fa3d5",
            "C partial source receipt changed")
    old_rows = {row["root_id"]: row for row in selected(prior.decode().splitlines(), "TRAIN_ROOT_DONE ")}
    roots = selected(training, "TRAIN_ROOT_DONE ")
    plan, = selected(training, "TRAIN_PLAN ")
    require(len(roots) == len({row["root_id"] for row in roots}) == plan["registered_candidate_roots"],
            "training root coverage differs")
    reused = [row for row in roots if row["source"] == "bound_prior_counts_with_fresh_recording_witnesses"]
    require(len(reused) == len(old_rows) == plan["reusing_completed_roots"] == 11, "C reused-root count")
    for row in roots:
        require(sum(sum(c.values()) for c in row["status"].values()) == row["candidate_windows"], "root window basis")
    for row in reused:
        old = old_rows[row["root_id"]]
        require(row["candidate_windows"] == old["candidate_windows"] and row["status"] == old["status"],
                "saved C root count differs")
    counts = selected(training, "C_COVERAGE ")
    require(len(counts) == 2 and [row["block"] for row in counts] == ["X", "Y"]
            and any(line.startswith("RESULT COUNT_ONLY_PASS ") for line in training), "training counts incomplete")
    for row, expected in zip(counts, ((19, 57), (20, 69))):
        block = row["block"]
        total = Counter()
        for root in roots:
            total.update(root["status"].get(block, {}))
        days = {day for root in roots for day in root["eligible_day_hashes"][block]}
        recordings = sum(root["eligible_recordings"][block] for root in roots)
        require((row["candidate_days"], row["candidate_recordings"]) == expected and
                row["eligible_windows"] == total["qualified"] and row["statuses"] == total and
                (row["eligible_vehicle_days"], row["eligible_recordings"]) == (len(days), recordings),
                "training support aggregation")
        scale = row["eligible_windows"] / 2915
        require(row["estimated_actions_per_arm"] == round(scale * 1688922) and
                row["dual_arm_estimated_disk_bytes"] == round(2 * scale * 12452154388) and
                row["dual_arm_estimated_gpu_minutes_historical"] == round(2 * scale * (35 + 47 / 60), 2),
                "training workload estimate")
    print("PASS positive control training-only coverage receipt")


def main():
    a0, before = read_receipt(3132, "10.4.42.241")
    b6, after = read_receipt(3216, "10.4.42.241")
    require(a0["request_sha256"] == b6["request_sha256"] and roots_a0(before) == roots_a0(after),
            "P6 before/after 241 formal input delta")
    require(len(roots_a0(after)[0]) == 11 and roots_a0(after)[2][0]["contents_read"] is False, "P6 evidence scope")
    require(sha((HERE / "A0_CL237_BASELINE.json").read_bytes()) ==
            sha((HERE / "B6_CL237_BASELINE_AFTER.json").read_bytes()), "P6 local baseline delta")
    _, logs = read_receipt(3215, "10.4.42.241")
    status, = selected(logs, "CL770_B7_STATUS ")
    require(status["rc"] == 0 and tuple(row["stage"] for row in status["public"]) == STAGES
            and all(row["status"] == "pass" for row in status["public"]), "B7 terminal stage order/status")
    ids = [status["steps"][stage]["pid"] for stage in STAGES]
    require(len(set(ids)) == len(STAGES) and all(status["steps"][stage]["rc"] == 0 for stage in STAGES),
            "B7 separate process/rc verification")
    for row in status["public"]:
        counts = row["counts"]
        require(all(type(value) is int and value >= 0 for value in counts.values()), "public numeric disclosure")
    first = status["public"][0]["counts"]
    require(first == {"actions": 1688922, "invalid_windows": 27, "missing_days": 1, "windows": 2915},
            "unexpected synthetic integrity counts")
    require(status["steps"]["edge_f3"]["status"] == "pass" and status["steps"]["edge_f3"]["rc"] != 0,
            "F3 ineligible fixture did not reach the refusal branch")
    print("PASS B7 stage order, separate processes, fixture coverage, sealed output and unchanged baseline")
    if len(sys.argv) > 1:
        check_c(int(sys.argv[1]))


if __name__ == "__main__":
    main()
