import ast
import difflib
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path


EXEC = Path(__file__).resolve().parent
RECORDS = EXEC / "records"
FIRST_SHA = "a0e419717ec82bdea5a5b7f4614391b1836cf55e3c796365b21ffc1637b96559"
FIRST = RECORDS / "benchmark_118.txt"
old = FIRST.read_bytes()
actual = hashlib.sha256(old).hexdigest()
print(f"OLD_SSH_RECORD expected={FIRST_SHA} observed={actual}")
if actual != FIRST_SHA:
    raise RuntimeError("Original SSH record digest mismatch")

lines = old.decode("utf-8").splitlines()
events = [json.loads(line) for line in lines if line.startswith("{")]
original_ping = next(event for event in events if event["event"] == "phase_ping")
partial = [event for event in events if event["event"] == "reader_done" and event["round"] == 1 and event["workers"] == 8]
writes = [event for event in events if event["event"] == "write_file"]
for key, expected, observed in (
    ("last SSH status", "SSH_EXIT=1", lines[-1]),
    ("written file sizes", [4 * 2**30] * 8, [event["bytes"] for event in writes]),
    ("actual documented first ping", True, "39 packets transmitted, 0 received" in original_ping["stdout"]),
    ("first run stopped in the reader report wait", True, "TimeoutError: Readers exceeded the 60-second cap" in lines),
    ("eight-reader completion records before original stop", 4, len(partial)),
):
    print(f"{key} expected={expected!r} observed={observed!r}")
    if expected != observed:
        raise RuntimeError(key)

with (RECORDS / "first_failure_excerpt.txt").open("x", encoding="utf-8") as stream:
    print(f"Original SSH log {FIRST} SHA-256 {actual}", file=stream)
    for index, line in enumerate(lines, 1):
        if '"event":"phase_ping"' in line or index >= 142:
            print(f"{index}: {line}", file=stream)

with (RECORDS / "read_only_retry_unified.diff").open("x", encoding="utf-8") as stream:
    for first, second in (("benchmark_118.py", "benchmark_read_only_r2.py"), ("run_118.ps1", "run_118_r2.ps1")):
        first_lines = (EXEC / first).read_text(encoding="utf-8").splitlines(keepends=True)
        second_lines = (EXEC / second).read_text(encoding="utf-8").splitlines(keepends=True)
        stream.writelines(difflib.unified_diff(first_lines, second_lines, fromfile=first, tofile=second))

retry = (EXEC / "benchmark_read_only_r2.py").read_text(encoding="utf-8")
ast.parse(retry)
print("R2_SYNTAX expected=PASS observed=PASS")
print("OBSERVED_AT", datetime.now(timezone(timedelta(hours=8))).isoformat())
for filename in ("benchmark_118.py", "benchmark_read_only_r2.py", "run_118.ps1", "run_118_r2.ps1", "verify_measurements.py", "ACCEPTANCE_PLAN_CL815.md", "RETRY_CL815_READ_ONLY.md"):
    path = EXEC / filename
    print(hashlib.sha256(path.read_bytes()).hexdigest(), path)
