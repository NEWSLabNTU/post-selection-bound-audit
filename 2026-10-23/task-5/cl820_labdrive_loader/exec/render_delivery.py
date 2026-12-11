import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECORDS = HERE / "records"
T5 = HERE.parent.parent
CL = HERE.parent
DESTINATION = HERE / "DELIVERY_CL820_LABDRIVE_LOADER_20261201.md"


def read_json(name):
    return json.loads((RECORDS / name).read_text(encoding="utf-8"))


def lines(name):
    return (RECORDS / name).read_text(encoding="utf-8").splitlines()


def events(name):
    return [(number, json.loads(line)) for number, line in enumerate(lines(name), 1)
            if line.startswith("{") and '"event"' in line[:22]]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tables(name, columns, content):
    with (RECORDS / name).open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(content)


def link(path, label=None, line=None):
    end = f":{line}" if line is not None else ""
    return f"[{label or path.name}](/" + path.as_posix() + end + ")"


def evidence(name, label=None, line=None):
    return link(RECORDS / name, label, line)


def md_table(columns, body):
    fmt = lambda row: "| " + " | ".join(str(field) for field in row) + " |"
    return "\n".join([fmt(columns), fmt(["---"] * len(columns)), *[fmt(row) for row in body]])


def gib(size):
    return f"{size / 2**30:.3f} GiB ({size:,} B)"


def generate_ledgers(measurements, snapshots, source):
    cpu = []
    for number, mode in measurements:
        for item in mode["results"]:
            for pid, seconds in item["worker_cpu_seconds"].items():
                cpu.append((mode["round"], mode["location"], mode["order"], mode["loaders"], mode["official"],
                            item["slot"], pid, seconds, number))
    tables("worker_cpu_seconds.tsv",
           ("round", "location", "order", "loaders", "official", "slot", "pid", "cpu_seconds", "benchmark_ssh_line"), cpu)
    residency = []
    for number, mode in snapshots:
        for name, data in mode["before_start"].items():
            prior = mode["before_advice"]
            residency.append((mode["round"], mode["location"], mode["order"], mode["loaders"], mode["is_cold"], name,
                              data["bytes"], data["pages"], None if prior is None else prior[name]["resident"],
                              data["resident"], number, mode["time"]))
    tables("mincore_before_start.tsv",
           ("round", "location", "order", "loaders", "official", "file", "bytes", "pages",
            "resident_before_advice", "resident_before_start", "benchmark_ssh_line", "recorded_taipei"), residency)
    tables("packages_142.tsv", ("distribution", "version"), sorted(source["packages"].items()))


def make_script_ledger():
    originals = (T5 / "cl722_mtr_trial_dispatch/trial_data.py", T5 / "cl722_mtr_trial_dispatch/trial_import_route_r4.py",
                 T5 / "cl722_mtr_trial_dispatch/supp04_decode_142.py", T5 / "cl801_reviewer_tools_v5/commit_gate.py")
    local = sorted([*HERE.glob("*.py"), *HERE.glob("*.ps1")], key=lambda path: path.name)
    tables("script_sha256.tsv", ("path", "sha256"), [(path, sha(path)) for path in (*local, *originals)])


def claims(items, outputs):
    rows = [f"{tag} | sha | {path.relative_to(T5)} | {sha(path)}" for tag, path in items]
    rows.extend(f"{tag} | output | {(RECORDS / name).relative_to(T5)} | regex {pattern} | exactly {hits}"
                for tag, name, pattern, hits in outputs)
    return "\n".join(["```claims", *rows, "```", ""])


def main():
    if lines("acceptance_actual.txt")[-1] != "RESULT: PASS (actual)":
        raise ValueError("Valid final acceptance receipt is required")
    source = read_json("source_142_wire.json")
    frozen = read_json("benchmark_inputs.json")
    measurements = read_json("benchmark_summary.json")
    benchmark = events("benchmark_118_ssh.txt")
    snapshots = [(line, event) for line, event in benchmark if event["event"] == "mincore"]
    source_files = len(source["files"])
    generate_ledgers(measurements, snapshots, source)
    make_script_ledger()
    terminal = next(event for _, event in benchmark if event["event"] == "benchmark_complete")
    gap = next(event["observed_gap_s"] for _, event in benchmark if event["event"] == "round_start" and event["round"] == 2)
    start = next(event["time"] for _, event in benchmark if event["event"] == "round_start" and event["round"] == 1)
    end = next(event["time"] for _, event in benchmark if event["event"] == "round_end" and event["round"] == 2)
    ipc_line, ipc = next((line, event) for line, event in benchmark if event["event"] == "ipc_check" and event["phase"] == "entire benchmark")
    setup = events("setup_118_ssh.txt")
    setup_end = next(event for _, event in setup if event["event"] == "setup_complete")
    runtime = json.loads(next(line.split(" ", 1)[1] for line in lines("setup_118_ssh.txt") if line.startswith("SETUP_RUNTIME ")))
    install_peak = max(event["observed_peak_bytes"] for _, event in setup if event["event"] == "setup_footprint")
    _, cold = next((line, event) for line, event in measurements if event["round"] == 1 and event["location"] == "lab"
                   and event["order"] == "sequential" and event["loaders"] == 1 and event["official"])
    _, warm = next((line, event) for line, event in measurements if not event["official"])
    warm_pages = next(event["before_start"]["0.h5"] for _, event in snapshots if not event["is_cold"])
    perf = []
    dual = []
    for line, row in measurements:
        if not row["official"]:
            continue
        perf.append((row["round"], row["location"], row["order"], row["loaders"], row["rows"], f"{row['elapsed_s']:.3f}",
                     f"{row['samples_s']:.2f}", f"{row['ms_per_sample']:.3f}", f"{row['eno1_rx_bytes']:,}",
                     evidence("benchmark_118_ssh.txt", f"line {line}", line) + " [C08]"))
        if row["loaders"] == 2:
            dual.append((row["round"], row["order"], *[f"{item['samples_s']:.2f} / {item['ms_per_sample']:.3f}"
                         for item in row["results"]], f"{row['start_skew_ms']:.3f}", f"[C08]"))
    register = [
        ("Premise", link(CL / "DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md"), "§§1–4 scope and metrics [C01]"),
        ("Premise", evidence("step0_dispatch.txt"), "§1 dispatch, receipt, CL722 original bindings [C02]"),
        ("Premise", link(HERE / "OWNER_CLARIFICATIONS.md"), "§§1, 3, 4 source scope, cold-start and IPC [C03]"),
        ("Premise", evidence("preflight_118.txt"), "§1 live host, owned mount, free space and target absence [C04]"),
        ("Premise", evidence("source_142_wire.json"), "§1 original 142 package and Python source identities [C05]"),
        ("Premise", evidence("setup_118_ssh.txt"), "§1 install, source verification, versions and footprint [C06]"),
        ("Premise", evidence("transfer_142_to_118.txt"), "§1 single relay, destination digest evidence [C07]"),
        ("Premise", evidence("benchmark_118_ssh.txt"), "§§2–4 measured modes, wake gap and IPC [C08]"),
        ("Premise", link(HERE / "ACCEPTANCE_PLAN_r4.md"), "§4 frozen expectations and fixture definitions [C09]"),
        ("Premise", evidence("acceptance_actual.txt"), "§4 observed P1–P5 acceptance [C10]"),
        ("Premise", evidence("transfer_118_stdout.jsonl"), "§1 independent destination readbacks [C13]"),
        ("Premise", evidence("source_hashes_142_118.tsv"), "§1 per-file two-host SHA comparison [C14]"),
        ("Background", link(T5 / "cl815_labdrive_speed/exec/DELIVERY_CL815_LABDRIVE_SPEED_20261201.md"),
         "Prior synthetic read framing and CL820 dispatch rationale [C02]"),
        ("Background", link(HERE / "LOCAL_PREFLIGHT_CORRECTIONS.md"), "§5 local revision context [C12]"),
        ("Tool", evidence("codex_session_scan.txt"), "§6 Codex call inventory and original SSH record ranges [C11]"),
        ("Tool", evidence("scope_inventory.json"), "§4 classified paths supplied to P5 check [C16]"),
        ("Tool", evidence("script_sha256.tsv"), "§7 script paths and frozen digests [C15]"),
    ]
    binding_claims = [
        ("C01", CL / "DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md"), ("C02", RECORDS / "step0_dispatch.txt"),
        ("C03", HERE / "OWNER_CLARIFICATIONS.md"), ("C04", RECORDS / "preflight_118.txt"),
        ("C05", RECORDS / "source_142_wire.json"), ("C06", RECORDS / "setup_118_ssh.txt"),
        ("C07", RECORDS / "transfer_142_to_118.txt"), ("C08", RECORDS / "benchmark_118_ssh.txt"),
        ("C09", HERE / "ACCEPTANCE_PLAN_r4.md"), ("C10", RECORDS / "acceptance_actual.txt"),
        ("C11", RECORDS / "codex_session_scan.txt"), ("C12", HERE / "LOCAL_PREFLIGHT_CORRECTIONS.md"),
        ("C13", RECORDS / "transfer_118_stdout.jsonl"), ("C14", RECORDS / "source_hashes_142_118.tsv"),
        ("C15", RECORDS / "script_sha256.tsv"), ("C16", RECORDS / "scope_inventory.json"),
        ("C17", RECORDS / "worker_cpu_seconds.tsv"), ("C18", RECORDS / "mincore_before_start.tsv"),
        ("C19", RECORDS / "local_preflight_failures.txt"), ("C20", RECORDS / "benchmark_inputs.json"),
        ("C21", RECORDS / "step1_nvidia_smi.txt"),
    ]
    output_claims = [
        ("C22", "acceptance_actual.txt", r"^RESULT: PASS \(actual\)$", 1),
        ("C23", "benchmark_118_ssh.txt", r'"event": "phase_result".*"official": true', len(perf)),
        ("C24", "benchmark_118_ssh.txt", r"^SSH_EXIT=0$", 1),
    ]
    with DESTINATION.open("x", encoding="utf-8", newline="\n") as out:
        out.write(f"""# CL820 delivery · Native MTR loader read speed on 118

Tier 1
Action: read-only

Two cold-start rounds completed across six configurations. The second round began {gap:.3f} seconds after the first round ended. The measurement window ran from {start} to {end} (Taipei). The acceptance check passed. [C08][C10][C22][C23][C24]

## 1. Prerequisites, environment and copies

The dispatch digest and adjacent PASS receipt matched. The Step 0 verifier checked the 13 dispatch assertions and derived the two subset bindings from the CL722 recorded decode arguments and relay readback. The first 118 command was nvidia-smi. The 118 preflight confirmed its hostname and the owner's SSHFS mount. [C01][C02][C04][C21]

The 118 task environment has Python {runtime['python']}, PyTorch {runtime['torch']}, h5py {runtime['h5py']} and HDF5 {runtime['hdf5']}. PyTorch and h5py match the recorded 142 deployment versions. The CPU import check reported zero visible CUDA devices and available LZF support. The setup footprint was {gib(setup_end['allocated_bytes'])}. The largest sampled install footprint was {gib(install_peak)}. The final 118 local task root, with the data copy, used {gib(terminal['local_allocated_bytes'])} against the 15 GiB cap. MetaDrive resolved to {runtime['metadrive']}. ScenarioNet {runtime['scenarionet']} used the published source revision named by the setup script. The 142 receipt binds distribution versions. [C05][C06][C08] {evidence('packages_142.tsv', '142 package versions')}

The extra 142 read retrieved version metadata plus {source_files} Python source files. The 118 setup recomputed the digest of each file and matched its 142 receipt. The comparison lists both SHA-256 values and the setup log line for each file. [C03][C05][C06][C14] {evidence('source_hashes_142_118.tsv', 'Per-file source SHA-256 comparison')}

142 streamed the {read_json('sample1024_bindings.json')['0.h5']['bytes']:,} B HDF5 file and {read_json('sample1024_bindings.json')['file_list.pkl']['bytes']:,} B manifest once each to a temporary Windows spool. 118 persisted the copies under /home/thsxw/cl820/sample1024 and /home/thsxw/labdrive_home/cl820_sample1024. Sizes and SHA-256 values matched the CL722 bindings at the Windows relay and for the independent readback of each 118 destination. [C02][C07][C13] {evidence('transfer_142_stderr.txt', '142 streaming receipt')} · {evidence('transfer_118_stdout.jsonl', '118 input locations and digests')}

## 2. Two cold-start rounds

Each loader used eight native workers, 768 polylines, batch size 64, prefetch factor 2 and the deployed collate function. Each consumed 1,024 rows. The dual modes ran concurrent loaders against the same task file. Aggregate rate uses elapsed time between the earliest loader start and the last loader finish. The ms/sample figure is computed at that same aggregate scope. eno1 records the host-wide receive-byte delta over the phase. [C08][C09][C10]

{md_table(('Round', 'Target', 'Order', 'Loaders', 'Rows', 'Wall s', 'Samples/s', 'ms/sample', 'eno1 RX bytes', 'Raw record'), perf)}

### Per-loader rates in the concurrent modes

Each slot shows samples/s and ms/sample, respectively. The independent start and stop times and worker CPU values are in the phase logs. [C08][C17] {evidence('worker_cpu_seconds.tsv', 'CPU seconds for each worker in every measured phase')}

{md_table(('Round', 'Lab order', 'Slot 0', 'Slot 1', 'Start skew ms', 'Evidence'), dual)}

## 3. Client page-cache verification

For each official phase the coordinator advised the kernel to evict the two task files with posix_fadvise DONTNEED, then sampled both files with mincore before releasing the loaders. The HDF5 and manifest each showed zero resident pages in the 118 client cache at the start of every official phase. Timing covered iterator creation through exhaustion. Manifest binding and initialization preceded timing. Native page caching and readahead could develop during timing. [C08][C09][C10][C18] {evidence('mincore_before_start.tsv', 'Per-file mincore readings for every start')} · [Linux posix_fadvise](https://man7.org/linux/man-pages/man2/posix_fadvise.2.html) · [Linux mincore](https://man7.org/linux/man-pages/man2/mincore.2.html)

The round-1 lab sequential warm replay reused the loader and skipped eviction. The HDF5 file started with {warm_pages['resident']:,} of {warm_pages['pages']:,} pages resident. The cold run measured {cold['samples_s']:.2f} samples/s ({cold['ms_per_sample']:.3f} ms/sample) and {cold['eno1_rx_bytes']:,} eno1 RX bytes. The replay measured {warm['samples_s']:.2f} samples/s ({warm['ms_per_sample']:.3f} ms/sample) and {warm['eno1_rx_bytes']:,} eno1 RX bytes. The warm replay serves as the cache control. [C08][C18]

The 1,024-row nuPlan training subset is far smaller than the full dataset. Shuffled reads can benefit from readahead, making those rates optimistic. The concurrent loaders opened the same file and could share pages during each phase. Client cache verification covers 118. Storage-side cache residency remains outside the measurement scope. [C03][C08][C09]

## 4. Acceptance

The r4 plan was frozen at {frozen['frozen_at']} before the first SSH benchmark start. The local fixture receipt records the positive cases and the one-field rejections. The actual check was bound to the frozen input manifest. [C09][C10][C20] {evidence('acceptance_preflight_r4.txt', 'Fixture results')}

{md_table(('Property', 'Result', 'Observed check'), [
    ('P1', 'PASS', 'Both files had zero resident pages at all 12 official starts. The warm control demonstrated resident HDF5 pages. [C08][C10][C18]'),
    ('P2', 'PASS', 'The 16 loader readiness records confirmed native DataLoader, class and collate identities, 768 / 64 / 2 / 8, and CPU execution. [C08][C10]'),
    ('P3', 'PASS', 'Each loader completed 1,024 rows in 16 batches. Each shuffled sampler matched its full fixed-seed permutation and differed from sequential order. [C08][C10]'),
    ('P4', 'PASS', 'The four separate destination file readbacks matched their two original CL722 bindings. [C02][C10][C13]'),
    ('P5', 'PASS', 'The recorded command destinations matched the authorized roots and the native temporary IPC exception. The final PID-scoped IPC check observed an empty residual set. [C08][C10][C11][C16]'),
])}

After the loaders shut down, the final /dev/shm sweep matched {len(ipc['observed'])} names for {len(ipc['task_pids'])} task parent and worker PIDs, using the task semaphore prefix and native Torch PID prefixes. Each phase also recorded its own check. [C03][C08][C10] {evidence('benchmark_118_ssh.txt', 'Final IPC check', ipc_line)}

## 5. Local preflight corrections

The initial Windows fixture misclassified its positive P5 example because the local checker passed WindowsPath strings into a POSIX comparison. The revised checker serializes the declared remote paths in POSIX form. The validation fields and test cases carry forward. [C12][C19] {evidence('acceptance_preflight.txt', 'First fixture stdout')} · {evidence('local_preflight_diagnosis.jsonl', 'Path and source-digest diagnosis')} · {evidence('acceptance_checker_r1_r2.diff', 'Checker diff')}

The first two relay invocations supplied one short digest apiece and stopped in the local check before SSH. After the owner approved continuing, the verified launcher checked the four bound local files and passed their digests directly into the original relay. The initial benchmark freeze likewise caught a short script digest citation. The r4 plan embeds digests calculated from the saved scripts. [C03][C07][C12][C19][C20] {evidence('local_preflight_failures.txt', 'First raw rejection outputs')} · {evidence('relay_verified_preflight.jsonl', 'Four-file relay preflight')} · {evidence('benchmark_plan_binding_diagnosis.jsonl', 'Benchmark-plan digest diagnosis')} · {evidence('acceptance_plan_r3_r4.diff', 'Plan diff')} · {evidence('benchmark_launch_r1_r2.diff', 'Launcher diff')}

## 6. Premises and destructive-command scan

{md_table(('Class', 'File or observation', 'Dependent delivery statement'), register)}

The 118 local root and lab copy target were absent at preflight. The preflight script captured each target's lstat result and the live SSHFS user and source. The session scan indexes the SSH records with their observed times and command line ranges. Its scan range starts at the user's CL820 dispatch marker and ends at the recorded local audit snapshot. [C04][C11]

The raw Codex scan expands the SSH command records and checks destructive tokens in local shell calls. Manual source review covers the Python file destinations, setup cache and temporary directories, the transient Windows spool, and native loader cleanup. On a loader failure the supervisor's cleanup branch is limited to the child session it created. Audit coverage is at the command and declared-effect level. Dependency-install system calls are outside that coverage. [C06][C08][C11][C16] {evidence('codex_session_scan.txt', 'Raw destructive-command and scope scan')}

## 7. Script identities

The SHA-256 ledger lists the local execution and checking scripts, the unchanged CL722 reader and import helpers, and the delivery gate. The source comparison lists the copied deployment's individual Python files. The frozen launch manifest binds the official benchmark to the r4 plan and fixture receipt. [C14][C15][C20] {evidence('script_sha256.tsv', 'Script paths and SHA-256')} · {evidence('benchmark_inputs.json', 'Frozen benchmark input manifest')}

""")
        out.write(claims(binding_claims, output_claims))
    print(DESTINATION)


if __name__ == "__main__":
    main()
