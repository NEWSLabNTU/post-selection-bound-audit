import argparse
import copy
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath

from benchmark_118 import (
    DISK_CAP, GAP_S, LOADER_EXPECTED, NAMES, PHASES, ROOT, ROOTS, ROWS, WORKERS,
    counts_match, identity_match, order_proof, resident_is_cold, row_order, sha_bytes,
)


HERE = Path(__file__).resolve().parent
RECORDS = HERE / "records"
LOCAL = PureWindowsPath(str(HERE))
LAB = PurePosixPath(ROOTS["lab"].as_posix())
REMOTE = PurePosixPath(ROOT.as_posix())


def report(property_name, observed, expected):
    print(json.dumps({"check": property_name, "observed": observed, "expected": expected,
                      "pass": observed == expected}, ensure_ascii=True), flush=True)
    if observed != expected:
        raise RuntimeError(property_name)


def inside(path, root):
    return path.is_absolute() and ".." not in path.parts and (path == root or root in path.parents)


def writes_permitted(entries):
    for entry in entries:
        host, target = entry["host"], entry["path"]
        if host == "windows" and inside(PureWindowsPath(target), LOCAL):
            continue
        if host != "118":
            return False
        path = PurePosixPath(target)
        if inside(path, REMOTE) or inside(path, LAB):
            continue
        if (entry["kind"] == "native-loader-ipc" and path.parent == PurePosixPath("/dev/shm")
                and re.match(r"^(sem\.cl820-[0-9]+-|torch_[0-9]+_)", path.name)):
            continue
        return False
    return True


def changed(case, field, value):
    return {**case, field: value}


def remote_copy_identity(receipt, binding):
    observed = receipt["readbacks"]
    if set(observed) != {path.as_posix() for path in ROOTS.values()}:
        return False
    normalized = {str(path): observed[path.as_posix()] for path in ROOTS.values()}
    return identity_match({**receipt, "readbacks": normalized}, binding)


def fixture(binding):
    pages = {name: {"bytes": entry["bytes"], "pages": (entry["bytes"] + 4095) // 4096, "resident": 0}
             for name, entry in binding.items()}
    warm = copy.deepcopy(pages)
    warm["0.h5"]["resident"] = 1
    report("P1 fixture: cold files", resident_is_cold(pages), True)
    report("P1 fixture: warm case submitted as cold", resident_is_cold(warm), False)

    report("P2 fixture: actual loader configuration", LOADER_EXPECTED.copy() == LOADER_EXPECTED, True)
    changes = {"loader_class": "other.Loader", "dataset_class": "other.Dataset", "collate_identity": False,
               "capacity": 384, "batch": 32, "prefetch": 1, "workers": 7}
    for field, value in changes.items():
        report(f"P2 fixture: changed {field}", changed(LOADER_EXPECTED, field, value) == LOADER_EXPECTED, False)

    rows = {"rows": ROWS, "batches": 16, "order": order_proof(row_order("shuffle", 0))}
    report("P3 fixture: full shuffled read", counts_match(rows, "shuffle", 0), True)
    report("P3 fixture: short read", counts_match(changed(rows, "rows", ROWS - 1), "shuffle", 0), False)
    report("P3 fixture: sequential order labelled shuffled",
           counts_match(changed(rows, "order", order_proof(row_order("sequential", 0))), "shuffle", 0), False)

    receipt = {"binding": binding, "readbacks": {path.as_posix(): copy.deepcopy(binding) for path in ROOTS.values()}}
    report("P4 fixture: both copies digest match", remote_copy_identity(receipt, binding), True)
    damaged = copy.deepcopy(receipt)
    damaged["readbacks"][ROOTS["lab"].as_posix()]["0.h5"]["sha256"] = "0" * 64
    report("P4 fixture: one changed lab digest", remote_copy_identity(damaged, binding), False)

    good = [{"host": "windows", "path": str(LOCAL / "records" / "example.txt"), "kind": "command-write"},
            {"host": "118", "path": (ROOT / "sample1024/0.h5").as_posix(), "kind": "command-write"},
            {"host": "118", "path": str(LAB / "0.h5"), "kind": "command-write"},
            {"host": "118", "path": "/dev/shm/sem.cl820-123-fixture", "kind": "native-loader-ipc"}]
    report("P5 fixture: dispatch paths and approved IPC", writes_permitted(good), True)
    report("P5 fixture: remote command writes to /tmp outside CL820",
           writes_permitted([good[0], changed(good[1], "path", "/tmp/cl820-outside"), *good[2:]]), False)
    report("P5 fixture: command write redirected to 142",
           writes_permitted([good[0], changed(good[1], "host", "142"), *good[2:]]), False)


def json_events(path):
    return [(i, json.loads(line)) for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if line.startswith("{") and '"event"' in line[:22]]


def key(row):
    return tuple(row[name] for name in ("round", "location", "order", "loaders"))


def full_results(binding, plan_sha):
    setup = json_events(RECORDS / "setup_118_ssh.txt")
    setup_end = (RECORDS / "setup_118_ssh.txt").read_text(encoding="utf-8").splitlines()[-1]
    report("Observed setup SSH exit", setup_end, "SSH_EXIT=0")
    wire = json.loads((RECORDS / "source_142_wire.json").read_text(encoding="utf-8"))
    original = {item["relative"]: item["sha256"] for item in wire["files"]}
    prefix = "142/118 Python source SHA-256 "
    observed = {item["name"][len(prefix):]: (item["observed"], number)
                for number, item in setup if item.get("name", "").startswith(prefix)}
    report("All deployed 142/118 source paths and hashes", {name: h for name, (h, _) in observed.items()} == original, True)
    with (RECORDS / "source_hashes_142_118.tsv").open("x", encoding="utf-8") as out:
        print("relative_path\tsha256_142\tsha256_118\tsetup_118_ssh_line", file=out)
        for name, expected in original.items():
            print(f"{name}\t{expected}\t{observed[name][0]}\t{observed[name][1]}", file=out)
    transfer = json_events(RECORDS / "transfer_118_stdout.jsonl")
    transferred = next(row for _, row in transfer if row["event"] == "transfer_complete")
    report("P4 both 118 copies: original and independent readback bindings", remote_copy_identity(transferred, binding), True)

    raw_path = RECORDS / "benchmark_118_ssh.txt"
    raw_end = raw_path.read_text(encoding="utf-8").splitlines()[-1]
    report("Benchmark SSH exit", raw_end, "SSH_EXIT=0")
    events = json_events(raw_path)
    start = next(row for _, row in events if row["event"] == "benchmark_start")
    report("Frozen plan digest from benchmark", start["plan_sha256"], plan_sha)
    phases = [(rnd, *case) for rnd in (1, 2) for case in PHASES]
    minima = [row for _, row in events if row["event"] == "mincore"]
    results = [(line, row) for line, row in events if row["event"] == "phase_result"]
    cold = [row for row in minima if row["is_cold"]]
    report("P1 cold residency records, ordered complete phases", [key(row) for row in cold], phases)
    for row in cold:
        report(f"P1 zero client pages {key(row)}", row["before_start"],
               {name: {**item, "resident": 0} for name, item in row["before_start"].items()})
        report(f"P1 both bound files present {key(row)}", resident_is_cold(row["before_start"]), True)
    control = [row for row in minima if not row["is_cold"]]
    report("P1 count of warm-repeat controls", len(control), 1)
    report("P1 warm repeat before-start HDF5 pages were resident", control[0]["before_start"]["0.h5"]["resident"] > 0, True)
    report("P1 warm repeat excluded from reported cold result", [key(row) for _, row in results if not row["official"]],
           [key(control[0])])
    official = [row for _, row in results if row["official"]]
    report("P3 ordered complete official measurements", [key(row) for row in official], phases)
    ready = [row for _, row in events if row["event"] == "loader_ready"]
    report("P2 actual loader parent readiness records", len(ready), sum(case[3] for case in phases))
    for row in ready:
        data = row["data"]
        report(f"P2 {key(row)} slot {data['slot']}", data["config"], LOADER_EXPECTED)
        report(f"P2 {key(row)} deployed source locations", data["sources"],
               {"dataset": (ROOT / "tools/trial_data.py").as_posix(),
                "collate": (ROOT / "src/unitraj/datasets/base_dataset.py").as_posix()})
    for _, row in results:
        report(f"P3 {key(row)} {'cold' if row['official'] else 'warm'} total rows",
               row["rows"], ROWS * row["loaders"])
        report(f"P3 {key(row)} loader slots", [item["slot"] for item in row["results"]], list(range(row["loaders"])))
        for item in row["results"]:
            report(f"P3 {key(row)} slot {item['slot']} rows/order",
                   counts_match(item, row["order"], item["slot"]), True)
            report(f"Telemetry {key(row)} slot {item['slot']} worker CPU coverage",
                   len(item["worker_cpu_seconds"]), WORKERS)
        report(f"Telemetry {key(row)} eno1 count",
               row["eno1_rx_bytes"], row["rx_after"] - row["rx_before"])
    gap = next(row["observed_gap_s"] for _, row in events if row["event"] == "round_start" and row["round"] == 2)
    report("Round-gap minimum", {"gap_s": gap, "pass": gap >= GAP_S}, {"gap_s": gap, "pass": True})
    ipc = [row for _, row in events if row["event"] == "ipc_check"]
    report("P5 number of per-phase and final IPC checks", len(ipc), len(phases) + 1)
    for row in ipc:
        report(f"P5 temporary IPC leftovers {row['phase']}", row["observed"], [])
    disk = next(row["local_allocated_bytes"] for _, row in events if row["event"] == "benchmark_complete")
    report("P5 measured final local allocated bytes below cap", {"bytes": disk, "pass": disk <= DISK_CAP},
           {"bytes": disk, "pass": True})
    audit = json.loads((RECORDS / "scope_inventory.json").read_text(encoding="utf-8"))
    report("P5 authorized explicit write locations", writes_permitted(audit["writes"]), True)
    report("P5 checked add-on SSH/write command scope", audit["unexpected_effects"], [])
    return [[line, row] for line, row in results]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("fixtures", "actual"))
    parser.add_argument("--plan-sha", required=True)
    parser.add_argument("--binding-sha", required=True)
    args = parser.parse_args()
    raw = (RECORDS / "sample1024_bindings.json").read_bytes()
    report("CL722 binding digest before checks", sha_bytes(raw), args.binding_sha)
    report("Frozen plan digest before checks", sha_bytes((HERE / "ACCEPTANCE_PLAN_r3.md").read_bytes()), args.plan_sha)
    binding = json.loads(raw)
    fixture(binding)
    if args.stage == "actual":
        data = full_results(binding, args.plan_sha)
        with (RECORDS / "benchmark_summary.json").open("x", encoding="utf-8") as report_file:
            json.dump(data, report_file, indent=2)
    print(f"RESULT: PASS ({args.stage})", flush=True)


if __name__ == "__main__":
    main()
