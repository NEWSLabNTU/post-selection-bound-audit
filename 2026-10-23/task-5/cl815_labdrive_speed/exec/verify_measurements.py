import argparse
import json
import math
import random
import re
import statistics
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path, PurePosixPath


TARGET = PurePosixPath("/home/thsxw/labdrive_home/cl815_readtest")
NAMES = tuple(f"payload_{index:02d}.bin" for index in range(1, 9))
FILE_BYTES = 4 * 2**30
RANDOM_BYTES = 431_518
DIRECT_MIN = 0.90
BUFFERED_MAX = 0.20


def check(label, actual, expected):
    print(f"{label} expected={expected!r} observed={actual!r} match={actual == expected}")
    if actual != expected:
        raise ValueError(label)


def cache_status(flags, direct_bit, rx_ratio, hot_ratio, direct_control_ratio):
    return (bool(flags & direct_bit), rx_ratio >= DIRECT_MIN, hot_ratio <= BUFFERED_MAX, direct_control_ratio >= DIRECT_MIN)


def random_status(seed, rows):
    rng = random.Random(seed)
    invalid_size = 0
    invalid_offsets = 0
    for offset, size, _latency in rows:
        invalid_size += size != RANDOM_BYTES
        invalid_offsets += offset != rng.randrange(FILE_BYTES - RANDOM_BYTES + 1)
    return invalid_size, invalid_offsets


def write_status(paths):
    return all(PurePosixPath(path) in (TARGET, *(TARGET / n for n in NAMES)) for path in paths)


def rate_matches(reported, size, elapsed):
    calculated = (Decimal(size * 1000) / Decimal(elapsed)).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    return Decimal(reported) == calculated


def fixtures():
    rng = random.Random(816800)
    rows = [[rng.randrange(FILE_BYTES - RANDOM_BYTES + 1), RANDOM_BYTES, 1] for _ in range(3)]
    cases = (
        ("P1 case direct", cache_status(16384, 16384, 1.01, 0.01, 1.05), (True, True, True, True)),
        ("P1 violation cached FD", cache_status(0, 16384, 1.01, 0.01, 1.05), (False, True, True, True)),
        ("P2 case seeded exact reads", random_status(816800, rows), (0, 0)),
        ("P2 violation length", random_status(816800, [[rows[0][0], RANDOM_BYTES - 1, 1], *rows[1:]]), (1, 0)),
        ("P2 violation offset", random_status(816800, [[rows[0][0] + 1, RANDOM_BYTES, 1], *rows[1:]]), (0, 1)),
        ("P3 case allowed write", write_status([str(TARGET / NAMES[0])]), True),
        ("P3 violation sibling write", write_status([str(TARGET.parent / NAMES[0])]), False),
        ("P4 case correct rate", rate_matches("50.00", 50_000_000, 1_000_000_000), True),
        ("P4 violation edited rate", rate_matches("50.01", 50_000_000, 1_000_000_000), False),
    )
    for label, actual, expected in cases:
        check(label, actual, expected)


def number(size, elapsed):
    return f"{size * 1000 / elapsed:.2f}"


def signal_kind(data):
    return (data["round"], data["mode"], data["workers"])


def single(events, category):
    return next(event for event in events if event["event"] == category)


def rtt(ping):
    counts = re.search(r"(\d+) packets transmitted, (\d+) received", ping["stdout"])
    timing = re.search(r"= ([\d.]+)/([\d.]+)/([\d.]+)/([\d.]+) ms", ping["stdout"])
    check("ping packet count", int(counts[1]) if counts else None, 10)
    return {"sent": int(counts[1]), "received": int(counts[2]), "rtt_ms": list(map(float, timing.groups())) if timing else None}


def analyze(log_path, output_path):
    raw = log_path.read_text(encoding="utf-8").splitlines()
    check("benchmark SSH exit", raw[-1], "SSH_EXIT=0")
    events = [json.loads(line) for line in raw if line.startswith("{")]
    check("benchmark terminal event", single(events, "benchmark_complete")["status"], "PASS")
    constants = single(events, "benchmark_constants")
    check("request byte binding", constants["random_bytes"], RANDOM_BYTES)
    telemetry = single(events, "telemetry_targets")
    cache = {e["label"]: e for e in events if e["event"] == "cache_control"}
    hot, direct = cache["buffered_repeat"], cache["direct_same_offsets"]
    hot_ratio = (hot["rx_after"] - hot["rx_before"]) / hot["bytes"]
    direct_ratio = (direct["rx_after"] - direct["rx_before"]) / direct["bytes"]
    check("P1 control matched payload/request count", (direct["bytes"], direct["requests"]), (hot["bytes"], hot["requests"]))
    check("P1 buffered/direct control", cache_status(direct["flags"], constants["direct_flag"], direct_ratio, hot_ratio, direct_ratio), (True, True, True, True))
    check("P1 buffered control flag", hot["flags"] & constants["direct_flag"], 0)
    creates = [e for e in events if e["event"] in ("directory_created", "write_start")]
    check("P3 write roots", write_status([e["path"] for e in creates]), True)
    check("P3 write set", sorted(e["path"] for e in creates), sorted([str(TARGET), *(str(TARGET / n) for n in NAMES)]))
    check("P3 file creation mode", {e["open_mode"] for e in creates if e["event"] == "write_start"}, {"exclusive_create"})
    writes = [e for e in events if e["event"] == "write_file"]
    retained = [e for e in events if e["event"] == "retained_file"]
    expected_files = [(str(TARGET / n), FILE_BYTES) for n in NAMES]
    for inventory in (writes, retained):
        check("test file inventory", [(e["path"], e["bytes"]) for e in inventory], expected_files)
    write_total = single(events, "write_total")
    check("write total bytes and timed sum", (write_total["bytes"], write_total["elapsed_ns"]),
          (sum(e["bytes"] for e in writes), sum(e["elapsed_ns"] for e in writes)))
    ends = [e for e in events if e["event"] == "phase_end"]
    scheduled = [(r, mode, count) for r in (1, 2) for mode, count in (("sequential", 1), ("sequential", 8), ("random", 8), ("random", 16))]
    check("eight scheduled phases", [signal_kind(e) for e in ends], scheduled)
    round_1 = next(e for e in events if e["event"] == "round_end" and e["round"] == 1)
    round_2 = next(e for e in events if e["event"] == "round_start" and e["round"] == 2)
    gap_ns = round_2["monotonic_ns"] - round_1["monotonic_ns"]
    check("round gap >= 600 seconds", gap_ns >= 600 * 10**9, True)

    phases = []
    for ending in ends:
        key = signal_kind(ending)
        r, mode, workers = key
        related = [e for e in events if "workers" in e and signal_kind(e) == key]
        started = single(related, "phase_start")
        readers = sorted((e for e in related if e["event"] == "reader_ready"), key=lambda event: event["worker"])
        done = {e["worker"]: e for e in related if e["event"] == "reader_done"}
        check(f"{key} reader identities", [e["worker"] for e in readers], list(range(workers)))
        check(f"{key} done identities", sorted(done), list(range(workers)))
        check(f"{key} elapsed bound", 0 < ending["elapsed_ns"] == ending["ended_ns"] - started["started_ns"] <= 60 * 10**9, True)
        before, after = ending["meter_before"], ending["meter_after"]
        received = after["rx_bytes"] - before["rx_bytes"]
        ratio = received / ending["bytes"]
        all_samples = []
        for ready in readers:
            worker = ready["worker"]
            samples = [row for e in related if e["event"] == "sample_batch" and e["worker"] == worker for row in e["rows"]]
            check(f"P1 {key} worker {worker}", cache_status(ready["flags"], constants["direct_flag"], ratio, hot_ratio, direct_ratio), (True, True, True, True))
            check(f"{key} worker {worker} file", ready["file"], NAMES[worker % len(NAMES)])
            check(f"{key} worker {worker} trace", len(samples), done[worker]["count"])
            if mode == "random":
                seed = 815000 + 1000 * r + 100 * workers + worker
                check(f"P2 {key} worker {worker} seed", ready["seed"], seed)
                check(f"P2 {key} worker {worker} size/offset errors", random_status(seed, samples), (0, 0))
            else:
                want = constants["sequential_bytes"]
                check(f"{key} worker {worker} sequence errors", sum((offset, size) != (index * want, want) for index, (offset, size, _) in enumerate(samples)), 0)
            all_samples.extend(samples)
        check(f"{key} phase bytes", sum(row[1] for row in all_samples), ending["bytes"])
        span = after["clock_ns"] - before["clock_ns"]
        cpu = {}
        for pid, base in before["processes"].items():
            end = after["processes"][pid]
            check(f"{key} telemetry PID {pid}", (end["name"], end["start"]), (base["name"], base["start"]))
            user, system = ((end[name] - base[name]) / telemetry["clock_ticks_per_second"] for name in ("user", "system"))
            cpu[pid] = {"name": base["name"], "user_seconds": user, "system_seconds": system,
                        "one_core_pct": (user + system) * 100 / (span / 1e9)}
        latencies = sorted(row[2] / 1e6 for row in all_samples) if mode == "random" else []
        phases.append({"round": r, "mode": mode, "workers": workers, "time_start": started["time"], "time_end": ending["time"],
                       "bytes": ending["bytes"], "elapsed_ns": ending["elapsed_ns"], "mb_s": number(ending["bytes"], ending["elapsed_ns"]),
                       "requests": len(all_samples), "latency_median_ms": statistics.median(latencies) if latencies else None,
                       "latency_p95_ms": latencies[math.ceil(0.95 * len(latencies)) - 1] if latencies else None,
                       "cpu": cpu, "rx_bytes": received, "meter_elapsed_ns": span, "rx_mb_s": number(received, span),
                       "ping": rtt(single(related, "phase_ping"))})
    report = {"control": list(cache.values()), "write_files": writes, "write_total": write_total, "retained": retained,
              "round_gap_ns": gap_ns, "phases": phases}
    for e in (write_total, *writes, *cache.values()):
        e["mb_s"] = number(e["bytes"], e["elapsed_ns"])
        check("P4 saved write/control value", rate_matches(e["mb_s"], e["bytes"], e["elapsed_ns"]), True)
    for e in phases:
        check("P4 saved payload value", rate_matches(e["mb_s"], e["bytes"], e["elapsed_ns"]), True)
        check("P4 saved NIC value", rate_matches(e["rx_mb_s"], e["rx_bytes"], e["meter_elapsed_ns"]), True)
    with output_path.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
    print("ACCEPTANCE_RESULT=PASS")


parser = argparse.ArgumentParser()
parser.add_argument("--fixtures", action="store_true")
parser.add_argument("--log", type=Path)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
if args.fixtures:
    fixtures()
else:
    analyze(args.log, args.output)
