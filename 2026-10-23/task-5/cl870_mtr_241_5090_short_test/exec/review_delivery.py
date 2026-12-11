import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics


here = Path(__file__).resolve().parent
t5 = here.parent.parent
report_name = "DELIVERY_CL870_241_5090.md"
label = "与他人共卡时的实测"
ssh = here / "ssh_log"
run = ssh / "0004_10.4.42.241/stdout.txt"
build = ssh / "0003_10.4.42.241/stdout.txt"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def by_prefix(path, prefix):
    return [(index, json.loads(line.split(" ", 1)[1])) for index, line in
            enumerate(path.read_text(encoding="utf-8").splitlines(), 1) if line.startswith("CL870_" + prefix + " ")]


def single(path, prefix):
    row, = by_prefix(path, prefix)
    return row


def require(name, actual, expected):
    print(json.dumps({"check": name, "observed": actual, "expected": expected, "pass": actual == expected}))
    if actual != expected:
        raise ValueError(name)


def summary(raw):
    values = sorted(raw)
    if not values or any(not math.isfinite(value) or value < 0 for value in values):
        raise ValueError("Invalid timing values")

    def pct(proportion):
        position = proportion * (len(values) - 1)
        left = int(position)
        return values[left] + (position - left) * (values[min(left + 1, len(values) - 1)] - values[left])

    return {"mean": statistics.mean(values), "p50": pct(0.5), "p90": pct(0.9), "p95": pct(0.95), "n": len(values)}


def write_tsv(name, headings, rows):
    with (here / name).open("x", encoding="utf-8", newline="") as stream:
        out = csv.writer(stream, delimiter="\t", lineterminator="\n")
        out.writerow(headings)
        out.writerows(rows)


def link(path, title, row=None):
    return f"[{title}](/" + path.as_posix() + (f":{row}" if row else "") + ")"


def tab(headers, rows):
    def line(values):
        return "| " + " | ".join(map(str, values)) + " |"
    return "\n".join([line(headers), line(["---"] * len(headers)), *(line(item) for item in rows)])


def verify():
    manifest = json.loads((here / "frozen.json").read_bytes())
    for path, expected in manifest["run_files"].items():
        require(f"P1 frozen {path}", digest(here / path), expected)
    terminal = json.loads((run.parent / "meta.json").read_bytes())
    require("SSH status", terminal["rc"], 0)
    require("Terminal receipt stdout", digest(run), terminal["stdout_sha256"])
    single(run, "COMPLETE")
    _, op = single(run, "OPERATOR")
    require("P4 single mutated attention index rejected", op["changed_index_rejected"], True)
    require("P4 KNN", op["knn"], op["expected_knn"])
    require("P4 forward and four-gradient fields", sorted(op["errors"]), sorted(
        ("weight_forward", "value_forward", "query_grad", "key_grad", "weight_grad", "value_grad")))
    posts = {row["mode"]: row for _, row in by_prefix(run, "PHASE_POST")}
    telemetry = [row for _, row in by_prefix(run, "TELEMETRY")]
    for _, part in by_prefix(run, "PHASE_PRE"):
        require(f"P2 {part['mode']} available-memory floor", part["gpu"]["free_mib"] >= part["required_free_mib"], True)
        post = posts[part["mode"]]
        require(f"P2 {part['mode']} exits", [post["child_exit"], post["remaining"], post["shm"],
                                            any(item["own"] for item in post["apps"])], [0, [], [], False])
        require(f"{part['mode']} complete telemetry stream", sum(row["mode"] == part["mode"] for row in telemetry),
                post["samples"])
    compute_line, compute = single(run, "COMPUTE_RESULT")
    supply_line, supply = single(run, "SUPPLY_RESULT")
    require("P1 24-step native workload settings",
            [compute[key] for key in ("batch_size", "polylines", "workers", "requested_steps", "warmup_steps")],
            [64, 768, 8, 24, 4])
    require("P1 and P3 compute indices", [item["step"] for item in compute["rows"]], list(range(4, 24)))
    require("P3 streamed and final supply rows", [row for _, row in by_prefix(run, "SUPPLY_STEP")], supply["rows"])
    count = len(supply["rows"]) + 4
    require("P3 supply indices", [item["step"] for item in supply["rows"]], list(range(4, count)))
    if supply["status"] == "complete":
        require("P1 128,000 ordered row cap", count * 64, 128_000)
    else:
        require("P1 bounded supply clock mode", supply["status"], "wall_limit")
        require("P1 wall mode consumption below row cap", count * 64 < 128_000, True)
    for result in (compute, supply):
        require("P3 measurement scope", result["measurement_label"], label)
        for key in ("wait_s", "compute_s"):
            observed = summary([row[key] for row in result["rows"]])
            if key in result:
                require("P3 recomputed original summary " + key, observed, result[key])
    require("Clean command scan", (here / "command_scan_r2.txt").read_text(encoding="utf-8").splitlines()[-1],
            "Unexpected shell effects []")
    return terminal, op, compute_line, compute, supply_line, supply, posts


def render():
    terminal, op, line_c, compute, line_s, supply, posts = verify()
    observed = []
    for phase, result in (("compute", compute), ("supply", supply)):
        for row in result["rows"]:
            observed.append((phase, row["step"], row["wait_s"], row["compute_s"], result["measurement_label"]))
    write_tsv("steps.tsv", ("test", "zero_based_step", "wait_s", "compute_s", "measurement"), observed)
    telemetry = [row for _, row in by_prefix(run, "TELEMETRY")]
    cadence = []
    for mode in ("compute", "supply"):
        stamps = [row["since_start"] for row in telemetry if row["mode"] == mode]
        gaps = [b - a for a, b in zip(stamps, stamps[1:])]
        shared = sum(row["mode"] == mode and any(not app["own"] for app in row["apps"]) for row in telemetry)
        cadence.append((mode, len(stamps), shared, f"{min(gaps):.3f}" if gaps else "—",
                        f"{max(gaps):.3f}" if gaps else "—"))
    summary_rows = []
    for row in telemetry:
        gpu = row["gpu"]
        disk = row["disk"]
        peers = [(item["pid"], item["used_mib"]) for item in row["apps"] if not item["own"]]
        summary_rows.append((row["mode"], row["time"], row["since_start"], gpu["index"], gpu["utilization_pct"],
                             gpu["used_mib"], json.dumps(peers), json.dumps(disk)))
    write_tsv("gpu_and_disk_telemetry.tsv",
              ("test", "taipei_time", "elapsed_seconds", "gpu", "utilization_pct", "gpu_memory_used_mib",
               "other_pid_and_gpu_mib", "disk_json"), summary_rows)
    own_scripts = sorted(set(here.glob("*.py")) | set(here.glob("*.sh")))
    prior = t5 / "cl722_mtr_trial_dispatch"
    bound = [prior/name for name in ("supp04_train_241.py", "trial_train_r5.py", "trial_data.py", "trial_stats.py",
                                      "trial_import_route_r4.py")]
    bound += [t5 / "cl131_post_seed2_tools/phase_b/ssh_log.py", t5 / "cl801_reviewer_tools_v5/commit_gate.py"]
    write_tsv("script_sha256.tsv", ("absolute_path", "sha256"), [(path, digest(path)) for path in own_scripts + bound])
    _, inputs = single(run, "SUPPLY_INPUTS")
    used = [part for part in inputs["selected"] if part["start"] < (len(supply["rows"]) + 4) * 64]
    files = sum(fact["bytes"] for part in used for fact in part["files"].values())
    h5_recent = sum(part["files"]["0.h5"]["access_timestamp_within_day"] for part in used)
    manifests_recent = sum(part["files"]["file_list.pkl"]["access_timestamp_within_day"] for part in used)
    cw, cc = (summary([row[key] for row in compute["rows"]]) for key in ("wait_s", "compute_s"))
    sw, sc = (summary([row[key] for row in supply["rows"]]) for key in ("wait_s", "compute_s"))
    brackets = ("供数快于计算" if sw["p50"] < sc["p50"] else "供数慢于计算")
    p90_agrees = (sw["p90"] < sc["p90"]) == (sw["p50"] < sc["p50"])
    if not p90_agrees:
        interpretation = "The direction above uses the median. The direction at P90 differs."
    else:
        interpretation = "Median and P90 give the same direction."
    _, card = single(run, "CHOSEN")
    total = compute["gpu_total_bytes"]
    readable = [row["disk"]["visible_process_delta"] for row in telemetry if row["mode"] == "supply"]
    other_r = sum(row["other_read_bytes"] for row in readable)
    other_w = sum(row["other_write_bytes"] for row in readable)
    disk_ft = [row["disk"]["device_bytes"] for row in telemetry if row["mode"] == "supply"]
    device_reads = disk_ft[-1]["read_bytes"] - disk_ft[0]["read_bytes"]
    device_writes = disk_ft[-1]["write_bytes"] - disk_ft[0]["write_bytes"]
    times = tab(("Test", "Measured steps", "Wait median ms", "Wait P90 ms", "Compute median ms", "Compute P90 ms"),
                [("24-step compute", cw["n"], f"{1000*cw['p50']:.3f}", f"{1000*cw['p90']:.3f}",
                  f"{1000*cc['p50']:.3f}", f"{1000*cc['p90']:.3f}"),
                 ("Continuous WOMD", sw["n"], f"{1000*sw['p50']:.3f}", f"{1000*sw['p90']:.3f}",
                  f"{1000*sc['p50']:.3f}", f"{1000*sc['p90']:.3f}")])
    steps = tab(("Original step index", "Wait ms", "Compute ms", "Measurement"),
                [(row["step"], f"{1000*row['wait_s']:.6f}", f"{1000*row['compute_s']:.6f}", label)
                 for row in compute["rows"]])
    first_shot = ssh / "0001_10.4.42.241/stdout.txt"
    evidence = [here.parent / "DISPATCH_CL870_MTR_241_5090_SHORT_TEST.md", here / "OWNER_CLARIFICATION.md",
                first_shot, ssh / "0002_10.4.42.241/stdout.txt", build, run, here / "frozen.json",
                here / "ACCEPTANCE_PLAN.md", here / "command_scan_r2.txt", here / "steps.tsv",
                here / "gpu_and_disk_telemetry.tsv", here / "script_sha256.tsv", here / "freeze_receipt.txt",
                here / "freeze_r1_r2.diff", t5 / "cl823_118_mtr_short_test/GATE_CL823_118_MTR_STEP_TIME_r2.md",
                here / "freeze_r2_receipt.txt", here / "freeze_encoding_diagnosis.json",
                ssh / "0006_10.4.42.241/meta.json", ssh / "0011_10.4.42.241/stdout.txt",
                ssh / "0008_10.4.42.241/stdout.txt", here / "recovered_full.diff",
                here / "recovery_console_display.txt", here / "command_scan.txt", here / "audit_r1_r2.diff"]
    with (here / report_name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(f"""# CL870 delivery · 241 RTX 5090 short engineering test

Tier 1
Action: none

The shared-card run completed on RTX 5090 GPU {card['gpu']['index']}. The observation window for SSH request {terminal['n']} was {terminal['start']} to {terminal['end']} (Taipei). The numerical checks passed on the replacement run. [C02][C06][C07]

## 1. Build and operator correctness

The build copied the bound operator source and configuration into the new CL870 root, created a task Python overlay over the existing runtime, and used the installed CUDA 12.8 toolchain read-only. KNN and Attention produced native sm_120 cubins and passed the import check. [C05]

The CUDA fixture compared native Float32 results against a Float64 CPU oracle and rejected a one-index mutation with the oracle held fixed. KNN returned {op['knn']}, matching the independent reference. [C06]

{tab(('Attention metric', 'Maximum absolute difference'), [(name, f'{error:.9g}') for name, error in op['errors'].items()])}

## 2. Compute and VRAM

The original CL722 trainer and cache reader processed the same verified 1,024-row subset used on 118, in cyclic order. The run used 768 polylines, batch 64, eight workers and 24 steps including four warm-ups. Every displayed row carries the owner's shared-card label. [C02][C06][C07][C10][C16]

Mean compute was **{1000*cc['mean']:.3f} ms/step**, or **{1000*cc['mean']/64:.3f} ms/sample** on 241 with card sharing. The 118 CL823 reference was **5.752 ms/sample**. [C06][C10][C15]

{steps}

{tab(('PyTorch peak', 'Bytes', 'GiB', 'Share of CUDA device total'),
      [(name, f'{compute[key]:,}', f'{compute[key]/2**30:.3f}', f'{100*compute[key]/total:.2f}%')
       for name,key in (('Allocated','peak_allocated_bytes'),('Reserved','peak_reserved_bytes'))])}

CUDA device total was **{total:,} B**. The peaks include warm-up. The process and shared-memory closeout left zero task GPU PIDs, zero surviving task PIDs and zero matching IPC objects. [C06]

## 3. Continuous WOMD and concurrent load

**{brackets}** under the observed shared-card conditions. {interpretation} The wait measures time blocked at the prefetching iterator, and the compute timer begins after Lightning device transfer. Physical storage throughput remains a separate quantity. [C06][C10]

{times}

Test 3 ended with status **{supply['status']}**, after **{(len(supply['rows'])+4)*64:,} samples** including warm-up, in **{posts['supply']['elapsed_s']:.2f} s** including process setup and teardown. It used an ordered, continuous prefix across {len(used)} LZF training shards. Files covering completed rows total **{files:,} B** including manifests. The candidate prefix occupies **{inputs['total_selected_file_bytes']:,} B** including any files opened for prefetch beyond the completed rows. [C04][C06]

Before the read, the host reported {inputs['meminfo']['MemTotal']:,} B RAM, {inputs['meminfo']['MemFree']:,} B free and {inputs['meminfo']['MemAvailable']:,} B available. The pre-read atime was within one day for {h5_recent}/{len(used)} HDF5 files and {manifests_recent}/{len(used)} manifests. Those timestamps can include the interrupted CL870 read and cannot attribute others' earlier access. Cache behavior during the replacement run reflects that earlier read. [C06][C19]

Ten-second telemetry records the GPU utilization, incumbent PID VRAM and disk counters during the bounded run. In the recorded supply interval the target device counters rose by {device_reads:,} B read and {device_writes:,} B written. Visible non-task per-process counters rose by {other_r:,} B read and {other_w:,} B written across devices. The table retains sample-by-sample visibility counts. Process counters cover the readable process set; device counters include unobservable processes and the task itself. [C06][C11] {link(here/'gpu_and_disk_telemetry.tsv','GPU sharing and disk telemetry')} · {link(here/'steps.tsv','Per-step data')}

{tab(('Stage','Telemetry samples','Samples with another compute PID','Minimum gap s','Maximum gap s'), cadence)}

## 4. Acceptance

The acceptance plan and hashes were frozen before GPU launch. P1 retained the native trainer, configuration and cache identity and launch parameters. P2 applied the user's amended shared-card memory condition to opening each phase and verified cleanup after exit. P3 compared the streamed supply rows against the final raw output and recomputed the timing summaries and VRAM ratios. P4 passed the forward and four-gradient comparisons and rejected the one-index mutation. [C02][C05][C06][C07][C08][C16]

## 5. Premises and scope scan

{tab(('Class','Source','Dependent statement'), [
    ('Premise',link(evidence[0],'CL870 dispatch'),'Scope, workload and checks [C01]'),
    ('Premise',link(evidence[1],'Owner clarification'),'Shared card, ten-second samples and temporary IPC [C02]'),
    ('Premise',link(first_shot,'First nvidia-smi'),'Initial two-card occupancy [C03]'),
    ('Premise',link(evidence[3],'Read-only preflight'),'Reference dataset present, new target absent, 100 WOMD products [C04]'),
    ('Premise',link(build,'Build receipt'),'Bound sources, compiler and sm_120 outputs [C05]'),
    ('Premise',link(run,'Native compute',line_c)+' · '+link(run,'Native supply',line_s),'Raw time, card and exit data [C06]'),
    ('Premise',link(evidence[7],'Acceptance plan'),'Frozen P1–P4 definition [C08]'),
    ('Background',link(evidence[14],'CL823 review'),'118 comparison [C15]'),
    ('Tool',link(evidence[8],'Session and SSH scan'),'Premise path and command coverage [C09]'),
    ('Tool',link(evidence[11],'Script digest ledger'),'Open, run and build identities [C12]'),
])}

The destination was absent at read-only preflight. Its new root was created exclusively by the bound builder. The scan covers local shell tokens and recorded SSH envelopes. Manual inspection of the bound payloads covers task-local copies, output and cache locations, the session-scoped failure cleanup, and owner-approved native IPC. [C02][C04][C05][C06][C09][C12]

## 6. Local tooling correction

The first acceptance-freeze invocation interpreted a UTF-8 build log using the Windows GBK default and stopped locally. The revised tool reads the same receipts as UTF-8 with the same comparisons. The first diagnostic and script diff are preserved. [C13][C14][C16][C17] {link(evidence[12],'First failure')} · {link(evidence[13],'Checker diff')}

A supplementary status query timed out locally at 25 seconds. A later network interruption left the first foreground console locally zero-filled. The original 24-step result lived on 241, and the original supply process eventually exited with its result file absent. Reconnect telemetry from that attempt covers only part of the run. The replacement used the same workload, bounded GPU guard and GPU 0, a fresh output subdirectory, and a server-local console file. The numbers in this delivery come from the replacement run. [C05][C06][C18][C19][C20][C21] {link(evidence[17],'Supplementary status timeout')} · {link(evidence[20],'Recovery diff')}

The local terminal display failed to encode a UTF-8 character after the SSH wrapper saved the replacement receipt. The raw receipt recorded remote exit zero and matched its stored stdout SHA-256. [C06][C22]

The initial shell audit counted the wrapper's index file as a command directory. Revision 2 restricts enumeration to directories and retains the same command and receipt comparisons. [C09][C23][C24] {link(evidence[22],'First scan')} · {link(evidence[23],'Audit diff')}

```claims
""")
        for index, file in enumerate(evidence, 1):
            stream.write(f"C{index:02d} | sha | {file.relative_to(t5)} | {digest(file)}\n")
        stream.write("```\n")
    print("RESULT: PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", type=int, required=True)
    args = parser.parse_args()
    run = ssh / f"{args.run:04d}_10.4.42.241/stdout.txt"
    render()
