import argparse
from datetime import datetime
import json
from pathlib import Path
import re

from review_delivery import by_prefix, digest, here, label, link, require, ssh, summary, tab, t5, write_tsv


def record(number):
    return ssh / f"{number:04d}_10.4.42.241/stdout.txt"


def events(number, prefix):
    path = record(number)
    proof = json.loads((path.parent / "meta.json").read_bytes())
    require(f"receipt {number} rc", proof["rc"], 0)
    require(f"receipt {number} stdout", digest(path), proof["stdout_sha256"])
    return by_prefix(path, prefix)


def one(number, prefix):
    row, = events(number, prefix)
    return row[1]


def figures(result, phase, expected_end):
    rows = result["rows"]
    require(phase + " raw step sequence", [r["step"] for r in rows], list(range(4, expected_end)))
    require(phase + " shared-card label", result["measurement_label"], label)
    values = [summary([r[key] for r in rows]) for key in ("wait_s", "compute_s")]
    for index, key in enumerate(("wait_s", "compute_s")):
        if key in result:
            require(phase + " raw recomputation " + key, values[index], result[key])
    return values


def timing_table(result):
    return tab(("Original step index", "Wait ms", "Compute ms", "Measurement"),
               [(row["step"], f"{1000*row['wait_s']:.6f}", f"{1000*row['compute_s']:.6f}", label)
                for row in result["rows"]])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--final", type=int, required=True)
    parser.add_argument("--short", type=int)
    args = parser.parse_args()

    require("original front-end log was zero-filled", any(record(4).read_bytes()), False)
    state = one(args.final, "RECOVERY_STATE")
    require("final original processes", state["live_task_pids"], [])
    require("final original IPC", one(args.final, "RECOVERY_SHM"), [])
    compute_orig = one(args.final, "RECOVERY_COMPUTE")
    supply = one(args.final, "RECOVERY_SUPPLY")
    seen_live = one(9, "RECOVERY_STATE")
    before = datetime.fromisoformat(seen_live["child_started"])
    out_time = datetime.fromisoformat(supply["mtime"])
    duration = (out_time - before).total_seconds()
    native = compute_orig["result"]
    original_wait, original_compute = figures(native, "original compute", 24)
    data = supply["result"]
    supplied = (len(data["rows"]) + 4) * 64
    require("original supply termination kind", data["status"] in ("wall_limit", "complete"), True)
    if data["status"] == "complete":
        require("original supply row cap", supplied, 128_000)
    else:
        require("original supply below row cap", supplied < 128_000, True)
    sw, sc = figures(data, "original supply", supplied // 64)
    clocks = [row for _, row in events(args.final, "RECOVERY_TELEMETRY")]
    require("readback backup rows", len(clocks), state["recent_backup_rows"])
    require("backup sampling at least twice", len(clocks) >= 2, True)
    require("backup card index", sorted({row["gpu"]["index"] for row in clocks}), [0])
    if args.short:
        compute = one(args.short, "COMPUTE_RESULT")
        fixture = one(args.short, "OPERATOR")
        require("native fixture one-index rejection", fixture["changed_index_rejected"], True)
        require("native fixture KNN indices", fixture["knn"], fixture["expected_knn"])
        final_short = [row for _, row in events(args.short, "PHASE_POST")]
        require("fixture and compute completion order", [row["mode"] for row in final_short], ["operator", "compute"])
        for row in final_short:
            require(f"short confirmation closeout {row['mode']}",
                    [row["remaining"], row["shm"], row["child_exit"], any(item["own"] for item in row["apps"])],
                    [[], [], 0, False])
        short_clocks = [row for _, row in events(args.short, "TELEMETRY")]
        short_clause = (f"The original 24-step result was recovered. A second 24-step run on GPU 0 preserved the "
                        f"ten-second series under the same workload. The rows below are from that repeat. [C06][C07]")
        fixture_clause = "The recovery fixture verified KNN, both Attention forward outputs, four gradients and rejection of a changed index. [C07]"
        fixture_table = tab(("Attention check", "Max absolute error"),
                            [(key, f"{error:.9g}") for key, error in fixture["errors"].items()])
    else:
        compute = native
        short_clocks = []
        short_clause = "The original 24-step result was recovered. The foreground trace and its ten-second compute series are unavailable. [C05][C06]"
        fixture_clause = "The original supervisor progressed through the operator stage to the compute stage. The operator fixture's numeric output was part of the lost console. [C05][C06]"
        fixture_table = ""
    cw, cc = figures(compute, "reported compute", 24)
    require("P1 reported compute settings", [compute[key] for key in
            ("batch_size", "polylines", "workers", "requested_steps", "warmup_steps")], [64, 768, 8, 24, 4])
    recent = one(args.final, "RECOVERY_SUPPLY_FILES")
    amount = sum(item["bytes"] for shard in recent for item in shard["files"].values())
    start_ns = round(before.timestamp() * 1e9)
    cutoff = start_ns - 86_400 * 10**9
    earlier = [item for shard in recent for item in shard["files"].values() if cutoff <= item["atime_ns"] < start_ns]
    latter = [item for shard in recent for item in shard["files"].values() if item["atime_ns"] >= start_ns]
    preflight = record(2)
    mm = next(line for line in preflight.read_text(encoding="utf-8").splitlines() if line.startswith("MEMINFO "))
    meminfo = {key: int(value) * 1024 for key, value in re.findall(r"(Mem\w+):\s+(\d+) kB", mm)}
    whole = [("original_compute", native), ("original_supply", data)]
    if args.short:
        whole.append(("repeated_compute", compute))
    write_tsv("steps.tsv", ("phase", "step", "wait_s", "compute_s", "measurement"),
              [(phase, row["step"], row["wait_s"], row["compute_s"], result["measurement_label"])
               for phase, result in whole for row in result["rows"]])
    write_tsv("gpu_and_disk_telemetry.tsv", ("phase", "taipei", "gpu", "utilization_pct", "used_mib",
              "other_pid_mib", "disk_stats", "seconds_in_capture"),
              [(band, row["time"], row["gpu"]["index"], row["gpu"]["utilization_pct"], row["gpu"]["used_mib"],
                json.dumps([(item["pid"], item["used_mib"]) for item in row["apps"] if not item["own"]]),
                json.dumps(row["disk"]), row.get("elapsed_after_reconnect_s", row.get("since_start")))
               for band, values in (("supply_after_reconnect", clocks), ("compute_repeat", short_clocks)) for row in values])
    write_tsv("script_sha256.tsv", ("path", "sha256"), [(file, digest(file)) for file in
              sorted([*here.glob("*.py"), *here.glob("*.sh")]) + [
                  t5 / "cl131_post_seed2_tools/phase_b/ssh_log.py",
                  t5 / "cl722_mtr_trial_dispatch/supp04_train_241.py",
                  t5 / "cl722_mtr_trial_dispatch/trial_train_r5.py",
                  t5 / "cl722_mtr_trial_dispatch/trial_data.py"]])
    write_tsv("supply_files.tsv", ("shard", "file", "bytes", "atime_ns"),
              [(shard["label"], name, f["bytes"], f["atime_ns"]) for shard in recent for name, f in shard["files"].items()])
    disk = [row["disk"]["device_bytes"] for row in clocks]
    peer = [row["disk"]["visible_process_delta"] for row in clocks]
    device_r, device_w = (disk[-1][name] - disk[0][name] for name in ("read_bytes", "write_bytes"))
    others_r, others_w = (sum(value[name] for value in peer) for name in ("other_read_bytes", "other_write_bytes"))
    comparison = "供数快于计算" if sw["p50"] < sc["p50"] else "供数慢于计算"
    p90 = "同向" if (sw["p50"] < sc["p50"]) == (sw["p90"] < sc["p90"]) else "反向"
    evidence = [
        here.parent / "DISPATCH_CL870_MTR_241_5090_SHORT_TEST.md", here / "OWNER_CLARIFICATION.md",
        record(1), record(3), here / "command_scan.txt", record(args.final),
        record(args.short) if args.short else record(7), here / "ACCEPTANCE_PLAN.md", here / "frozen.json",
        here / "steps.tsv", here / "gpu_and_disk_telemetry.tsv", record(9), preflight, here / "supply_files.tsv",
        t5 / "cl823_118_mtr_short_test/GATE_CL823_118_MTR_STEP_TIME_r2.md", here / "script_sha256.tsv",
        here / "freeze_receipt.txt", here / "freeze_r1_r2.diff", here / "recovered_short.diff",
    ]
    with (here / "DELIVERY_CL870_241_5090.md").open("x", encoding="utf-8", newline="\n") as out:
        out.write(f"""# CL870 delivery · 241 RTX 5090 engineering short test

Tier 1
Action: none

Both training results were recovered from task-local files after a network interruption. The original WOMD measurement ran to its bounded endpoint. The original console receipt is zero-filled. The supply telemetry covers the interval after reconnection. [C05][C06][C11][C12]

## 1. Build and numerical fixture

The private 241 build produced sm_120 cubins for KNN and Attention using installed CUDA 12.8 tools read-only and task-local source copies and Python overlay. The preserved build log shows successful native imports. [C04]

{fixture_clause}

{fixture_table}

## 2. Compute and VRAM

{short_clause}

The bound comparison uses the original 1,024-row subset, 24 steps with four warm-ups, batch 64, 768 polylines, eight workers and expandable segments. The GPU 0 result used for comparison averaged **{1000*cc['mean']:.3f} ms/step**, or **{1000*cc['mean']/64:.3f} ms/sample** with card sharing. The original recovered compute run averaged **{1000*original_compute['mean']/64:.3f} ms/sample**. The CL823 118 baseline was **5.752 ms/sample** under its own occupancy conditions. [C01][C02][C06][C07][C09][C10][C15]

{timing_table(compute)}

{tab(('PyTorch peak','Bytes','GiB','% of CUDA total'), [
    (name, f'{compute[field]:,}', f'{compute[field]/2**30:.3f}', f"{100*compute[field]/compute['gpu_total_bytes']:.2f}%")
    for name,field in (('Allocated','peak_allocated_bytes'),('Reserved','peak_reserved_bytes'))
])}

CUDA device total was {compute['gpu_total_bytes']:,} B. [C06][C07]

## 3. Continuous WOMD training input

**{comparison}** at the median under these shared-card conditions. P90 is **{p90}**. The observation compares loader stalls at the prefetching iterator with the unchanged compute timer after device transfer. [C06][C10]

{tab(('Measurement','Wait median ms','Wait P90 ms','Compute median ms','Compute P90 ms'), [
    (label, f"{1000*sw['p50']:.3f}", f"{1000*sw['p90']:.3f}", f"{1000*sc['p50']:.3f}", f"{1000*sc['p90']:.3f}")
])}

The original supply stage produced **{supplied:,} samples** over a bounded run with status **{data['status']}**, approximately {duration:.1f} s from observed child birth to result mtime. The completed rows cover {len(recent)} ordered LZF shards, totaling **{amount:,} B** including manifests. The input prefix and original cached reader preserve manifest order. [C01][C06][C09][C12][C14]

The 11:17 Taipei preflight recorded {meminfo['MemTotal']:,} B RAM, {meminfo['MemFree']:,} B free and {meminfo['MemAvailable']:,} B available. Of the {2*len(recent)} files statted after exit, {len(earlier)} retained an atime from the day before launch and {len(latter)} showed an atime at or after launch. These timestamps cannot identify readers, and the lost pre-run timestamps leave prior reads by others undetermined. No cache purge was performed. [C05][C06][C13][C14]

The {len(clocks)} backup samples, one every ten seconds after reconnection, cover {clocks[0]['time']} to {clocks[-1]['time']}. They include GPU utilization and incumbent process VRAM. On that interval, the product device recorded {device_r:,} B read and {device_w:,} B written. Visible other-process counters increased by {others_r:,} B read and {others_w:,} B written across devices. The TSV includes process-visibility counts. [C06][C11] {link(here/'gpu_and_disk_telemetry.tsv','GPU and disk telemetry')} · {link(here/'steps.tsv','Exact step records')}

## 4. Acceptance and recovery limits

P1 binds the original trainer, reader, configuration and parameter settings with the frozen manifest. P2 has the initial GPU inventory, observed shared execution and final readback of zero task processes and zero matching IPC entries. The first run's exact launch-time occupancy row was part of the lost console. P3 independently recomputes the completed timing vectors from the recovered native result files. The missing first-run sampling interval remains a telemetry gap. [C02][C03][C05][C06][C08][C09][C10][C11]

{fixture_clause}

## 5. Premises, scope and first errors

{tab(('Class','Source','Dependent statement'), [
    ('Premise',link(evidence[0],'Dispatch'),'Workload and filesystem scope [C01]'),
    ('Premise',link(evidence[1],'Owner clarification'),'Shared GPU and native IPC [C02]'),
    ('Premise',link(evidence[2],'First GPU snapshot'),'Occupancy initially present [C03]'),
    ('Premise',link(evidence[3],'Build log'),'Compiled cubins and import evidence [C04]'),
    ('Premise',link(evidence[5],'Final task-local readback'),'Original raw results and no remaining task process [C06]'),
    ('Premise',link(evidence[11],'Live recovery check'),'Original child identity and clock [C12]'),
    ('Premise',link(evidence[7],'Frozen plan'),'Acceptance conditions [C08]'),
    ('Background',link(evidence[14],'118 review'),'Reference compute rate [C15]'),
    ('Tool',link(evidence[4],'Destructive-command scan'),'Transcript range, lost receipt and other SSH receipts [C05]'),
    ('Tool',link(evidence[15],'Paths and digests'),'Actual and reference scripts [C16]'),
])}

An initial local acceptance-plan check misread the UTF-8 build log under Windows GBK. The revised check reads the same receipt as UTF-8. The original failure and diff are preserved. The network interruption then left the original console locally zero-filled. The original supply process was allowed to finish and its result was read back after exit. [C05][C06][C12][C17][C18]

```claims
""")
        for index, file in enumerate(evidence, 1):
            out.write(f"C{index:02d} | sha | {file.relative_to(t5)} | {digest(file)}\n")
        out.write("```\n")
    print("RESULT: PASS (recovered evidence and disclosed coverage)")


if __name__ == "__main__":
    main()
