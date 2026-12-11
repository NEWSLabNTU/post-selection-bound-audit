import ast
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re


here = Path(__file__).resolve().parent
t5 = here.parent.parent
reference = t5 / "cl722_mtr_trial_dispatch"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ssh(number, leaf):
    return here / f"ssh_log/{number:04d}_10.4.42.241/{leaf}"


def save(name, content):
    with (here / name).open("x", encoding="utf-8", newline="\n") as out:
        out.write(content)


dispatch = here.parent / "DISPATCH_CL870_MTR_241_5090_SHORT_TEST.md"
receipt = here.parent / f"CLAIMS_{dispatch.stem}.txt"
checks = []
sha = digest(dispatch)
saved = receipt.read_text(encoding="utf-8").splitlines()
if saved[-1] != "RESULT: PASS" or f"draft sha256 after fill: {sha}" not in saved:
    raise ValueError("Dispatch receipt differs")
for claim in dispatch.read_text(encoding="utf-8").splitlines():
    if not re.match(r"^C\d+ \|", claim):
        continue
    tag, kind, name, *detail = claim.split(" | ")
    file = t5 / name.removeprefix("T5\\")
    if kind in ("exec", "sha"):
        if digest(file) != detail[0]:
            raise ValueError(f"Bound file differs {file}")
    elif kind == "line":
        if detail[1][len('contains "'): -1] not in file.read_text(encoding="utf-8").splitlines()[int(detail[0])-1]:
            raise ValueError(f"Bound text differs {file}")
    checks.append(tag)
for number in (1, 2, 3):
    record = json.loads(ssh(number, "meta.json").read_text(encoding="utf-8"))
    if record["rc"] != 0:
        raise ValueError(f"Remote record {number} did not complete")
    for stream in ("stdout", "stderr"):
        if digest(ssh(number, stream + ".txt")) != record[stream + "_sha256"]:
            raise ValueError(f"Remote record {number} digest failure")

baseline = (reference / "supp04_train_241.py").read_text(encoding="utf-8")
base, method = re.search(r"file_sha\(base\) != '([0-9a-f]{64})' or file_sha\(method\) != '([0-9a-f]{64})'", baseline).groups()
reading = re.search(r"file_sha\(saved\) != '([0-9a-f]{64})'", baseline)[1]
recipe = (reference / "records/supp04_20261129/train768_request.sh").read_text(encoding="utf-8")
subset = json.loads(re.search(r"'(\{\"0\.h5\":.*\})'", recipe)[1])
yaml = {"src/unitraj/configs/config.yaml": base, "src/unitraj/configs/method/MTR.yaml": method}
native = {**yaml, "mtr_read_config.json": reading, **{f: digest(reference/f) for f in
          ("trial_train_r5.py", "trial_stats.py", "trial_data.py", "trial_import_route_r4.py")}}
build = next(json.loads(line.split(" ", 2)[2]) for line in ssh(3, "stdout.txt").read_text(encoding="utf-8").splitlines()
             if line.startswith("CL870_BUILD "))
if build["arch"] != "sm_120" or len(build["compiled"]) != 2:
    raise ValueError("Build identity differs")
actual_native = {name: build["source"][name] for name in native}
if actual_native != native:
    raise ValueError(f"Native source checks disagree. Expected {native}, observed {actual_native}")
products = [json.loads(line.partition(" ")[2]) for line in ssh(2, "stdout.txt").read_text(encoding="utf-8").splitlines()
            if line.startswith("TRAIN_SHARD ")]
names = [row["label"] for row in products]
if names != sorted(set(names)) or sum(row["rows"] for row in products) < 128_000:
    raise ValueError("Insufficient bound file order")

port = (here / "run_241.py").read_text(encoding="utf-8")
settings = {"CAPACITY": 768, "BATCH": 64, "WORKERS": 8, "WARMUP": 4, "TOTAL_ROWS": 128_000}


def original_settings(source):
    actual = {item.targets[0].id: ast.literal_eval(item.value) for item in ast.parse(source).body
              if isinstance(item, ast.Assign) and getattr(item.targets[0], "id", "") in settings}
    return actual == settings


assert original_settings(port)
assert not original_settings(port.replace("BATCH = 64", "BATCH = 63"))
assert 27_000 >= 24 * 1024
assert not 23_999 >= 24 * 1024
row = {"wait_s": 0.015, "compute_s": 0.300}
assert float(f'{1000 * row["wait_s"]:.6f}') == 15.0
assert float(f'{1000 * row["wait_s"]:.6f}') != 15.001
print("LOCAL_FIXTURES P1 unchanged and single-batch mutation; P2 enough and insufficient headroom; P3 original and changed time")
print("STEP0", sha, checks)
print("BOUND", json.dumps(actual_native, sort_keys=True))

checker = here / "freeze.py"
fixture = here / "operator_fixture.py"
supervisor = here / "supervisor.py"
plan = f"""# CL870 acceptance plan

Frozen before GPU launch. Source is dispatch §§1–4 and the owner clarification on shared GPUs and runtime IPC.

| Property | Check script and SHA-256 | Pass case | One-field negative |
| --- | --- | --- | --- |
| P1 | {checker.name} {digest(checker)} and run_241.py {digest(here/'run_241.py')} | Bound trainer, reader and config SHA-256; 768, batch 64, eight workers, four warm-up steps; 24 cyclic steps and up to 2,000 ordered continuous steps. | Change batch 64 to 63. |
| P2 | {supervisor.name} {digest(supervisor)} | The selected 5090 has at least 24 GiB free before the phase, with post-exit process and IPC lists empty. Owner permits incumbents. The operational floor allows over 4 GiB above the 118 run's peak reservation. | Change observed free memory from above the floor to 23,999 MiB. |
| P3 | {checker.name} {digest(checker)} and run_241.py {digest(here/'run_241.py')} | Build the report from captured rows in original order, cross-check streamed and final supply rows, and recompute percentiles and memory ratios. | Change one expected displayed wait by 0.001 ms. |
| P4 | {fixture.name} {digest(fixture)} | sm_120 forward outputs and four gradients agree with the double CPU oracle; KNN indices agree exactly. | Change one valid attention index in the native fixture and retain the original oracle. |

Test 3 uses the original elapsed-time observer and trainer. Its observer subclass adds streamed rows after each original observation and requests a stop at a completed batch once the wall deadline arrives. A process supervisor bounds teardown separately. The two training phases sample selected-card use and incumbents at ten-second intervals, with disk counters and visible process I/O deltas during test 3.
"""
save("ACCEPTANCE_PLAN.md", plan)
run_files = {name: digest(here / name) for name in
             ("run_241.py", "supervisor.py", "operator_fixture.py", "ACCEPTANCE_PLAN.md")}
save("frozen.json", json.dumps({"time": datetime.now().astimezone().isoformat(), "run_files": run_files,
                               "native": native, "yaml": yaml, "subset": subset, "shards": names},
                              indent=2, sort_keys=True) + "\n")
print("FROZEN", digest(here / "frozen.json"), run_files)
