import ast
import difflib
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path


EXEC = Path(__file__).resolve().parent
RECORDS = EXEC / "records"
R2_LOG = RECORDS / "benchmark_read_only_r2_118.txt"
R2_LOG_SHA = "c49a8c2cecffcaf31ec884f85a012bfc4b250ad1e0b134390722d25545bafb8c"
old_bytes = R2_LOG.read_bytes()
if hashlib.sha256(old_bytes).hexdigest() != R2_LOG_SHA:
    raise RuntimeError("r2 original SSH record digest differs")
old_record = old_bytes.decode("utf-8").splitlines()
phase = next(json.loads(line) for line in old_record if '"event":"phase_start"' in line)
print("R2_RAW", json.dumps(phase))
print("R2_RAW", next(line for line in old_record if line.startswith("OverflowError:")))
print("R2_RAW", old_record[-1])

with (RECORDS / "r2_failure_excerpt.txt").open("x", encoding="utf-8") as out:
    print(f"Original r2 SSH log {R2_LOG} SHA-256 {R2_LOG_SHA}", file=out)
    for index, line in enumerate(old_record, 1):
        if '"event":"phase_start"' in line or index >= old_record.index("BEGIN_STDERR") + 1:
            print(f"{index}: {line}", file=out)

with (RECORDS / "wait_unit_fix_unified.diff").open("x", encoding="utf-8") as out:
    for first, second in (("benchmark_read_only_r2.py", "benchmark_read_only_r3.py"), ("run_118_r2.ps1", "run_118_r3.ps1")):
        before = (EXEC / first).read_text(encoding="utf-8").splitlines(keepends=True)
        after = (EXEC / second).read_text(encoding="utf-8").splitlines(keepends=True)
        out.writelines(difflib.unified_diff(before, after, fromfile=first, tofile=second))

r2 = ast.parse((EXEC / "benchmark_read_only_r2.py").read_text(encoding="utf-8"))
r3 = ast.parse((EXEC / "benchmark_read_only_r3.py").read_text(encoding="utf-8"))
old_name, new_name = "remaining", "remaining_seconds"
old_expression = next(n.value for n in ast.walk(r2) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == old_name for t in n.targets))
new_expression = next(n.value for n in ast.walk(r3) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == new_name for t in n.targets))


class MonotonicFixture:
    def __init__(self, now):
        self.now = now

    def monotonic_ns(self):
        return self.now


for left_ns, expected_seconds in ((60_000_000_000, 60.0), (250_000_000, 0.25), (0, 0.0)):
    env = {"time": MonotonicFixture(phase["hard_cap_ns"] - left_ns), "parent_end": phase["hard_cap_ns"]}
    old_value = eval(compile(ast.Expression(old_expression), "r2", "eval"), env)
    corrected = eval(compile(ast.Expression(new_expression), "r3", "eval"), env)
    print(f"WAIT_UNIT case={left_ns} r2_raw={old_value} expected_r3_seconds={expected_seconds} observed={corrected}")
    if corrected != expected_seconds:
        raise RuntimeError("Wait conversion differs from the seconds fixture")

print("OBSERVED_AT", datetime.now(timezone(timedelta(hours=8))).isoformat())
for filename in ("benchmark_read_only_r2.py", "benchmark_read_only_r3.py", "run_118_r2.ps1", "run_118_r3.ps1", "verify_measurements.py"):
    path = EXEC / filename
    print(hashlib.sha256(path.read_bytes()).hexdigest(), path)
