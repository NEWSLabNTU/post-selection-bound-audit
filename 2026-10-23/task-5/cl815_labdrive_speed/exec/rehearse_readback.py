import json
import random
from pathlib import Path


record_dir = Path(__file__).resolve().parent / "records" / "local_fixture"
record_dir.mkdir()
path = record_dir / "synthetic_benchmark.txt"
events = []
timestamp = "2026-01-01T00:00:00.000000+08:00"
home = "/home/thsxw/labdrive_home/cl815_readtest"
files = [f"{home}/payload_{index:02d}.bin" for index in range(1, 9)]
file_bytes = 4 * 2**30
seq_size = 4 * 2**20
random_size = 431_518


def event(kind, **details):
    events.append(dict(event=kind, time=timestamp, **details))


event("benchmark_constants", direct_flag=16384, file_bytes=file_bytes, sequential_bytes=seq_size, random_bytes=random_size)
event("telemetry_targets", pids={"123": "sshfs"}, clock_ticks_per_second=100, interface="eno1")
for label, direct, received in (("capability", True, 50), ("buffered_prime", False, 50),
                                ("buffered_repeat", False, 1), ("direct_same_offsets", True, 51)):
    event("cache_control", label=label, direct=direct, flags=16384 if direct else 0,
          requests=2, bytes=50, elapsed_ns=1_000_000_000, rx_before=1000, rx_after=1000 + received)
event("directory_created", path=home)
for filename in files:
    event("write_start", path=filename, open_mode="exclusive_create")
    event("write_file", path=filename, bytes=file_bytes, elapsed_ns=40_000_000_000)
    event("retained_file", path=filename, bytes=file_bytes)
event("write_total", bytes=file_bytes * 8, elapsed_ns=320_000_000_000, wall_ns=321_000_000_000)
event("round_end", round=1, monotonic_ns=300_000_000_000)
event("round_start", round=2, monotonic_ns=900_000_000_001)
for round_number in (1, 2):
    for mode, workers in (("sequential", 1), ("sequential", 8), ("random", 8), ("random", 16)):
        selected = dict(round=round_number, mode=mode, workers=workers)
        begin = 1_000_000
        ended = begin + 1_000_000_000
        event("phase_start", **selected, started_ns=begin)
        size = random_size if mode == "random" else seq_size
        for worker in range(workers):
            seed = 815000 + 1000 * round_number + 100 * workers + worker
            offset = random.Random(seed).randrange(file_bytes - random_size + 1) if mode == "random" else 0
            event("reader_ready", **selected, worker=worker, seed=seed, flags=16384, file=files[worker % 8].split("/")[-1])
            event("sample_batch", **selected, worker=worker, rows=[[offset, size, 2_000_000]])
            event("reader_done", **selected, worker=worker, count=1)
        event("phase_ping", **selected, stdout="10 packets transmitted, 10 received, 0% packet loss\nrtt min/avg/max/mdev = 0.500/0.600/0.800/0.010 ms\n")
        meter_before = {"clock_ns": begin, "rx_bytes": 1000, "processes": {"123": {"name": "sshfs", "user": 0, "system": 0, "start": 1}}}
        meter_after = {"clock_ns": ended, "rx_bytes": 1000 + size * workers,
                       "processes": {"123": {"name": "sshfs", "user": 25, "system": 5, "start": 1}}}
        event("phase_end", **selected, bytes=size * workers, elapsed_ns=ended - begin, ended_ns=ended,
              meter_before=meter_before, meter_after=meter_after)
event("benchmark_complete", status="PASS")
with path.open("x", encoding="utf-8") as stream:
    print("SYNTHETIC LOCAL FIXTURE", file=stream)
    for info in events:
        print(json.dumps(info, separators=(",", ":")), file=stream)
    print("SSH_EXIT=0", file=stream)
print(path)
