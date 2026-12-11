import csv
import json
from pathlib import Path

from remote_io_r2 import HERE, RECORDS, T5, sha


TOP = HERE.parent
NAME = "DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md"


def read(name):
    return json.loads((RECORDS / name).read_bytes())


def rows(name):
    return (RECORDS / name).read_text(encoding="utf-8").splitlines()


def objects(name):
    return [(index, json.loads(line)) for index, line in enumerate(rows(name), 1)
            if line.startswith("{") and '"event"' in line]


def link(path, label=None, row=None):
    return f"[{label or path.name}](/" + path.as_posix() + (f":{row}" if row else "") + ")"


def record(name, label=None, row=None):
    return link(RECORDS / name, label, row)


def table(header, values):
    def row(seq):
        return "| " + " | ".join(str(value) for value in seq) + " |"
    return "\n".join([row(header), row(["---"] * len(header)), *[row(line) for line in values]])


def write_tsv(name, header, values):
    with (RECORDS / name).open("x", encoding="utf-8", newline="") as stream:
        output = csv.writer(stream, delimiter="\t", lineterminator="\n")
        output.writerow(header)
        output.writerows(values)


def script_ledger():
    bound = T5 / "cl722_mtr_trial_dispatch"
    history = [bound / name for name in
               ("supp04_train_241.py", "trial_data.py", "trial_train_r5.py", "trial_stats.py", "trial_import_route_r4.py")]
    history += [T5 / "cl820_labdrive_loader/exec/transport.py", T5 / "cl801_reviewer_tools_v5/commit_gate.py"]
    write_tsv("script_sha256.tsv", ("path", "sha256"),
              [(path, sha(path)) for path in [*sorted(HERE.glob("*.py")), *history]])


def claim_lines(bindings):
    for number, path in enumerate(bindings, 1):
        yield f"C{number:02d} | sha | {path.relative_to(T5)} | {sha(path)}"
    for tag, name, regex, count in (
        ("C21", "acceptance_actual.txt", r"^RESULT: PASS \(actual\)$", 1),
        ("C22", "short_test_118_ssh.txt", r"^SSH_EXIT=0$", 1),
        ("C23", "build_118_ssh.txt", r'"event": "cuda_images"', 2),
    ):
        yield f"{tag} | output | {(RECORDS / name).relative_to(T5)} | regex {regex} | exactly {count}"


def main():
    if rows("acceptance_actual.txt")[-1] != "RESULT: PASS (actual)":
        raise ValueError("Completed actual acceptance is required")
    script_ledger()
    checked = read("checked_result.json")
    result, computed, closeout = checked["result"], checked["computed"], checked["closeout"]
    measured = computed["rows"]
    write_tsv("steps.tsv", ("zero_based_step", "wait_s", "compute_s"),
              [(item["step"], repr(item["wait_s"]), repr(item["compute_s"])) for item in measured])
    artifacts = read("build_142_wire.json")["files"]
    buildlog = objects("build_118_ssh.txt")
    written = {obj["label"][len("written sha256 /home/thsxw/cl820/cl823/src/"):]: (row, obj["observed"])
               for row, obj in buildlog if obj.get("label", "").startswith("written sha256 /home/thsxw/cl820/cl823/src/")}
    for item in artifacts:
        if written[item["path"]][1] != item["sha256"]:
            raise ValueError(f"142/118 source staging checks disagree: {item['path']}")
    write_tsv("cuda_and_config_source_sha256.tsv", ("path", "bytes", "sha256_142", "sha256_118", "build_log_line"),
              [(a["path"], a["bytes"], a["sha256"], written[a["path"]][1], written[a["path"]][0]) for a in artifacts])
    prepared = next(item for _, item in buildlog if item["event"] == "build_complete")
    tool_version = next(line.strip() for line in rows("build_118_ssh.txt") if "Cuda compilation tools, release" in line)
    image_records = [(index, item) for index, item in buildlog if item["event"] == "cuda_images"]
    model = json.loads(next(line.partition(" ")[2] for line in rows("build_118_ssh.txt") if line.startswith("BUILD_IMPORT ")))
    started = next(item for _, item in objects("short_test_118_ssh.txt") if item["event"] == "launch")
    raw_line = checked["record_lines"]["result_file"]
    cleanup_line = checked["record_lines"]["closeout"]
    frozen = read("frozen_run.json")
    selected = closeout["selected"]
    board_mib = int(selected["total_mib"])
    board = board_mib * 2**20
    peak_a, peak_r, total = [computed[key] for key in ("peak_allocated_bytes", "peak_reserved_bytes", "gpu_total_bytes")]
    statistics = table(("Statistic", "Loader wait (ms/step)", "Compute (ms/step)"),
                       [(field, f"{computed['wait_s'][field]*1000:.6f}", f"{computed['compute_s'][field]*1000:.6f}")
                        for field in ("mean", "p50", "p90", "p95")])
    detail = table(("Raw step index", "Loader wait (ms)", "Compute (ms)"),
                   [(row["step"], f"{1000*row['wait_s']:.6f}", f"{1000*row['compute_s']:.6f}") for row in measured])
    memory = table(("PyTorch peak", "Bytes", "GiB", "% of CUDA total", "% of nvidia-smi total"),
                   [("Allocated to tensors", f"{peak_a:,}", f"{peak_a/2**30:.3f}",
                     f"{computed['allocation_percent']:.2f}%", f"{100*peak_a/board:.2f}%"),
                    ("Reserved by allocator", f"{peak_r:,}", f"{peak_r/2**30:.3f}",
                     f"{computed['reservation_percent']:.2f}%", f"{100*peak_r/board:.2f}%")])
    build_table = table(("Operator", "sm_89 ELF images", "Build log"),
                        [(item["op"], item["image_list"].count(".sm_89.cubin"),
                          record("build_118_ssh.txt", f"line {index}", index) + " [C07][C23]") for index, item in image_records])
    registers = [
        ("Premise", link(TOP / "DISPATCH_CL823_118_MTR_STEP_TIME_r2.md"), "Scope, workload, output [C01]"),
        ("Premise", link(TOP / "RULINGS_2026-12-01_0139_118_mtr_short_test.md"), "Owner's decision and review responsibilities [C02]"),
        ("Premise", record("step0_dispatch.txt"), "Dispatch receipt and source claims [C03]"),
        ("Premise", link(HERE / "OWNER_CLARIFICATIONS.md"), "142 read and IPC authorization [C04]"),
        ("Premise", record("step1_nvidia_smi.txt"), "First host command and GPU occupancy [C05]"),
        ("Premise", record("preflight_118.json"), "GPU identities, mount, absent task root [C06]"),
        ("Premise", record("build_118_ssh.txt"), "PyTorch/CUDA identity, operators, CPU import and build boundary [C07]"),
        ("Premise", record("cuda_and_config_source_sha256.tsv"), "142 acquisition and 118 readback identity [C08]"),
        ("Premise", record("supp04_train_241_to_118.diff"), "Allowed entry differences [C09]"),
        ("Premise", record("short_test_118_ssh.txt"), "Launch, measures, GPU and IPC closeout [C10]"),
        ("Premise", record("checked_result.json"), "Exact raw values and recomputation [C11]"),
        ("Premise", link(HERE / "ACCEPTANCE_PLAN.md"), "Pre-run tests and evidence limits [C12]"),
        ("Premise", record("frozen_run.json"), "Time and digest of launch inputs before execution [C13]"),
        ("Premise", record("acceptance_actual.txt"), "Observed P1–P4 results [C14]"),
        ("Background", link(T5 / "cl820_labdrive_loader/GATE_CL820_LABDRIVE_LOADER.md"), "Prior supply estimate [C03]"),
        ("Tool", record("codex_session_scan.txt"), "Session inputs, SSH record ranges and quantified scope [C15]"),
        ("Tool", record("scope_inventory.json"), "Explicit write targets consumed by P4 [C16]"),
        ("Tool", record("script_sha256.tsv"), "Paths and actual script digests [C17]"),
        ("Background", record("local_first_failures.txt"), "Original local adapter and review outputs [C18]"),
        ("Premise", record("prepare_inputs.txt"), "Original configuration, helper and subset bindings [C19]"),
    ]
    files = [
        TOP / "DISPATCH_CL823_118_MTR_STEP_TIME_r2.md", TOP / "RULINGS_2026-12-01_0139_118_mtr_short_test.md",
        RECORDS / "step0_dispatch.txt", HERE / "OWNER_CLARIFICATIONS.md", RECORDS / "step1_nvidia_smi.txt",
        RECORDS / "preflight_118.json", RECORDS / "build_118_ssh.txt", RECORDS / "cuda_and_config_source_sha256.tsv",
        RECORDS / "supp04_train_241_to_118.diff", RECORDS / "short_test_118_ssh.txt", RECORDS / "checked_result.json",
        HERE / "ACCEPTANCE_PLAN.md", RECORDS / "frozen_run.json", RECORDS / "acceptance_actual.txt",
        RECORDS / "codex_session_scan.txt", RECORDS / "scope_inventory.json", RECORDS / "script_sha256.tsv",
        RECORDS / "local_first_failures.txt", RECORDS / "prepare_inputs.txt", RECORDS / "steps.tsv",
    ]
    destination = HERE / NAME
    with destination.open("x", encoding="utf-8", newline="\n") as deliver:
        deliver.write(f"""# CL823 delivery · Native MTR step timing on 118

Tier 1
Action: none

The bounded run completed 24 steps on RTX 4090 GPU {selected['index']}. The last 20 steps averaged **{computed['compute_s']['mean']*1000:.3f} ms compute** and **{computed['wait_s']['mean']*1000:.3f} ms loader wait**. Peak PyTorch allocation was **{peak_a/2**30:.3f} GiB**, with **{peak_r/2**30:.3f} GiB reserved**. Post-exit GPU, process and temporary IPC checks passed. [C10][C11][C14][C21][C22]

## 1. Step timing

The test used the unchanged CL722 native training step and ExistingTrainingCache, 768 map polylines, microbatch 64, eight data workers, prefetch 2 and a cyclic 1,024-row lab drive training subset. The retained timing rows use the original zero-based indices 4–23, after four warm-up steps. The time divisions below preserve the reference. [C09][C10][C11][C12][C19] {record('short_test_118_ssh.txt', 'Original result', raw_line)}

{statistics}

Mean compute divided by the 64-sample batch is **{computed['compute_s']['mean']*1000/64:.3f} ms/sample**. Compute begins after Lightning's device transfer. Loader wait measures the time the training loop spent waiting for the prefetching iterator. The identity read before training and the cycle through the small subset can warm file pages. These are consumer stalls for this run on the lab drive, with physical NAS throughput outside the measurement scope. [C09][C10][C11][C12]

{detail}

{record('steps.tsv', 'Unrounded step times in seconds')} [C20]

## 2. Peak memory and teardown

The allocator's counters span the fit, including warm-up. CUDA reported {total:,} B ({total/2**30:.3f} GiB) of device memory. Nvidia-smi reported {board_mib:,} MiB ({board/2**30:.3f} GiB) on the selected card. The percentages below name their denominators. [C10][C11] [PyTorch allocation counter](https://docs.pytorch.org/docs/main/generated/torch.cuda.memory.max_memory_allocated.html) · [PyTorch reservation counter](https://docs.pytorch.org/docs/stable/generated/torch.cuda.memory.max_memory_reserved.html)

{memory}

The launch on GPU {selected['index']} occurred at {started['time']} (Taipei) with zero computing applications on the target. The supervisor observed CL823 on the selected UUID, took the final GPU readings after the foreground process exited, and checked {len(closeout['task_pids'])} task PIDs. The final GPU process list, surviving task PID list and task-matched /dev/shm list were each empty. [C05][C06][C10][C14] {record('short_test_118_ssh.txt', 'Final occupancy and IPC record', cleanup_line)}

## 3. Operator build and 118 entry

The 142 connection read {prepared['added_source_files']} explicitly scoped files for the operators, configuration and fixed model anchor. The build on 118 verified the transferred bytes and reused {prepared['reused_python_files']} individually bound Python source files from the local CL820 copy. The saved read settings came from the bound CL722 staging recipe and matched the original reference SHA-256. [C04][C07][C08][C19]

The private environment used the CL820 PyTorch {model['torch']} and h5py {model['h5py']} runtime with Lightning {model['lightning']}. It reused the installed CUDA 12.8 compiler read-only ({tool_version}) and built in the CL823 source directory with CUDA hidden. The build completed, both compiled extensions and the native MTR stack imported, and cuobjdump reported the target cubins. The compiler's CUDA visibility warning occurred during the CPU-only build. [C07][C23]

{build_table}

The generated 118 port changes the task root, lab drive input directory and GPU identity and occupancy guard. The timing, config binding and training call AST matched the 241 reference after normalizing those host-specific parts and their log labels. [C09][C14][C19] {record('supp04_train_241_to_118.diff', '241 to 118 diff')} · {record('cuda_and_config_source_sha256.tsv', 'Per-file copy digests')}

## 4. Acceptance

The plan and launch manifest were frozen at {frozen['freeze_taipei']} (Taipei) before the run. Each property's positive case and single-field rejection case passed the fixture checks. [C12][C13][C14] {record('acceptance_fixtures.txt', 'Fixture output')} · {record('acceptance_actual.txt', 'Actual acceptance output')}

{table(('Property','Result','Observed evidence'), [
    ('P1', 'PASS', 'Equivalent reference training AST, exact helper/config digests and mode 768 / 64 / 8 / 24 / 4 recorded at launch and in the native result. [C09][C10][C14]'),
    ('P2', 'PASS', 'Free RTX 4090 immediately before the run, matching CUDA activity during, and zero task process or IPC names after exit. [C10][C14]'),
    ('P3', 'PASS', 'Persisted and native stdout results agree. Original step indices, time summaries, and peak-memory values validate and can be reproduced from the preserved output. [C10][C11][C14][C20]'),
    ('P4', 'PASS', 'Command-scope inventory matched the two task directories and the approved temporary IPC exception. [C04][C14][C15][C16]'),
])}

## 5. First failures and engineering choices

The first read-only preflight call stopped in the Windows adapter because its reused helper looked up the CL820 script with the same name. The separately saved r2 adapter submitted the already bound CL823 bytes through the same SSH transport. [C06][C18] {record('local_adapter_diagnosis.json', 'Raw path and digest diagnosis')} · {record('remote_io_r1_r2.diff', 'Adapter diff')}

The first 142 acquisition attempt was blocked by automatic review, which applied the earlier CL820 source scope. After the owner explicitly authorized the new CL823 file scope, the same read-only command succeeded. The source acquisition record and build verification bind the actual transfer. [C04][C07][C08][C18] {record('local_first_failures.txt', 'Original local and auto-review outputs')} · {record('read_build_142_ssh.txt', '142 SSH receipt')}

## 6. Premises and destructive-command scan

{table(('Class','Source','Dependent statement'), registers)}

The preflight confirmed that the CL823 directory was absent before its exclusive creation. The scan covers the user's dispatch marker through the recorded Codex snapshot, with separate 118 and 142 SSH line ranges and recorded times. The command and declared-effect scan produced an empty unexpected-effects list. The runtime scope review also checked the dependency-cache paths and the supervisor's signal handling for the session it started. Dependency-install system calls are outside the scan coverage. [C06][C15][C16] {record('codex_session_scan.txt', 'Raw scan')}

## 7. Exact script identities

The local script ledger includes the produced 118 entry, original 241 entry, original CL722 timing and loader helpers, all CL823 wrappers and verification scripts, and the reviewer gate. The owner assigned determinism acceptance to the Wayformer review session and the cross-hardware seed decision and disclosure to the MTR review session. [C02][C17] {record('script_sha256.tsv', 'Script paths and SHA-256')}

""")
        deliver.write("\n".join(["```claims", *claim_lines(files), "```", ""]))
    print(destination)


if __name__ == "__main__":
    main()
