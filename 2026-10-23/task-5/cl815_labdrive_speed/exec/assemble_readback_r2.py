import ast
import hashlib
import json
import re
from pathlib import Path


EXEC = Path(__file__).resolve().parent
RECORDS = EXEC / "records"
WRITE_EVENTS = {"directory_created", "write_start", "write_file", "write_total"}
FIRST_SHA = "a0e419717ec82bdea5a5b7f4614391b1836cf55e3c796365b21ffc1637b96559"
INTERMEDIATE_SHA = "c49a8c2cecffcaf31ec884f85a012bfc4b250ad1e0b134390722d25545bafb8c"
RETRY_SHA = "5e18a574f34e051f086a6fb50595795e4967fc017512aa316fc548e6011b4fc2"


def check(name, actual, reference):
    print(f"{name} expected={reference!r} observed={actual!r} match={actual == reference}")
    if actual != reference:
        raise ValueError(name)


def read_log(name):
    path = RECORDS / name
    data = path.read_bytes()
    lines = data.decode("utf-8").splitlines()
    entries = [(line, json.loads(line)) for line in lines if line.startswith("{")]
    return hashlib.sha256(data).hexdigest(), lines, entries


def key(event):
    return event["round"], event["mode"], event["workers"]


first_sha, first_lines, first = read_log("benchmark_118.txt")
intermediate_sha, intermediate_lines, _ = read_log("benchmark_read_only_r2_118.txt")
retry_hash, retry_lines, retry = read_log("benchmark_read_only_r3_118.txt")
check("first SSH log SHA-256", first_sha, FIRST_SHA)
check("first SSH exit", first_lines[-1], "SSH_EXIT=1")
check("r2 SSH log SHA-256", intermediate_sha, INTERMEDIATE_SHA)
check("r2 SSH exit", intermediate_lines[-1], "SSH_EXIT=1")
check("r3 SSH exit", retry_lines[-1], "SSH_EXIT=0")
check("r3 producer digest in SSH receipt", RETRY_SHA in retry_lines[1], True)
retry_script = (EXEC / "benchmark_read_only_r3.py").read_text(encoding="utf-8")
check("r3 producer current digest", hashlib.sha256((EXEC / "benchmark_read_only_r3.py").read_bytes()).hexdigest(), RETRY_SHA)
tree = ast.parse(retry_script)
file_mutations = {"mkdir", "write", "pwrite", "remove", "unlink", "ftruncate", "truncate", "rename", "replace", "chmod", "chown", "fsync"}
calls = {
    n.func.attr
    for n in ast.walk(tree)
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
    # The pinned source assigns pending to an in-memory set of pipe readers.
    and not (n.func.attr == "remove" and isinstance(n.func.value, ast.Name) and n.func.value.id == "pending")
}
check("r3 file-mutation call set", sorted(calls.intersection(file_mutations)), [])
check("r3 raw write event count", sum(e["event"] in WRITE_EVENTS for _, e in retry), 0)
check("r3 raw completion count", sum(e["event"] == "benchmark_complete" for _, e in retry), 1)
check("r3 confirmed reused file set", sorted(e["path"] for _, e in retry if e["event"] == "retry_file"),
      sorted(e["path"] for _, e in first if e["event"] == "write_file"))
check("r3 phases", sum(e["event"] == "phase_end" for _, e in retry), 8)
auxiliary = []
for _, start in (row for row in retry if row[1]["event"] == "phase_start"):
    pattern = key(start)
    phase = [event for _, event in retry if "workers" in event and key(event) == pattern]
    stop = sorted((e for e in phase if e["event"] == "reader_io_stopped"), key=lambda e: e["worker"])
    cap = start["started_ns"] + 60 * 10**9
    check(f"{pattern} hard read cap", start["hard_cap_ns"], cap)
    check(f"{pattern} I/O request issue window", start["deadline_ns"] - start["started_ns"], 55 * 10**9)
    check(f"{pattern} reader physical stop rows", [e["worker"] for e in stop], list(range(pattern[2])))
    check(f"{pattern} readers past hard cap", sum(e["io_stopped_ns"] > cap for e in stop), 0)
    ping = next(e for e in phase if e["event"] == "phase_ping")
    packets = re.search(r"(\d+) packets transmitted", ping["stdout"])
    check(f"{pattern} observed ping count", int(packets[1]) if packets else None, 10)
    check(f"{pattern} packet count recorded by producer", ping["transmitted"], 10)
    end = next(e for e in phase if e["event"] == "phase_end")
    check(f"{pattern} phase bound to I/O stop evidence", end["ended_ns"], max(e["io_stopped_ns"] for e in stop))
    before, after = end["meter_before"], end["meter_after"]
    packets_received = after["rx_packets"] - before["rx_packets"]
    elapsed_ns = after["clock_ns"] - before["clock_ns"]
    check(f"{pattern} telemetry interval and RX packet delta valid", elapsed_ns > 0 and packets_received >= 0, True)
    auxiliary.append(dict(round=pattern[0], mode=pattern[1], workers=pattern[2],
                          rx_packets=packets_received, meter_elapsed_ns=elapsed_ns,
                          rx_packets_s=packets_received / (elapsed_ns / 1e9)))

with (RECORDS / "combined_acceptance_input.txt").open("x", encoding="utf-8") as output:
    print(f"DERIVED INPUT write events benchmark_118.txt sha256={first_sha}", file=output)
    print(f"DERIVED INPUT read-only telemetry benchmark_read_only_r3_118.txt sha256={retry_hash}", file=output)
    for line, event in first:
        if event["event"] in WRITE_EVENTS:
            print(line, file=output)
    for line, _ in retry:
        print(line, file=output)
    print(retry_lines[-1], file=output)
with (RECORDS / "retry_auxiliary.json").open("x", encoding="utf-8") as output:
    json.dump(auxiliary, output, indent=2)
print("RETRY_ASSEMBLY=PASS")
