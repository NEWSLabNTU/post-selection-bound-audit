import json
import subprocess
import sys
from datetime import datetime, timezone, timedelta

from remote_io_r2 import HERE, RECORDS, sha


def main():
    checker = HERE / "check_acceptance.py"
    supervisor = HERE / "supervise_118.py"
    entry = HERE / "supp04_train_118.py"
    plan = HERE / "ACCEPTANCE_PLAN.md"
    text = f"""# CL823 acceptance plan

The r2 dispatch and recorded owner clarifications govern these acceptance checks. The foreground launch records this plan's digest before starting its training child.

| Property | Check script and SHA-256 | Expected evidence and source | Positive case | Single-field rejection case |
| --- | --- | --- | --- | --- |
| P1 | {checker.name} {sha(checker)} and {entry.name} {sha(entry)} | Dispatch §§1 and 4 and bound 241 reference. Equivalent native training AST apart from the task path, lab data location and target GPU check. Matching trainer, reader and exact configuration digests. Mode 768, batch 64, eight workers, prefetch 2, 24 steps with first four warming up, cyclic 1,024-row order, expandable segments and unchanged reference config. | Native AST matches and measured invocation reports the required settings. | Change one launch parameter or the batch size in the 118 AST. |
| P2 | {supervisor.name} {sha(supervisor)} and {checker.name} {sha(checker)} | Dispatch §2. One RTX 4090, capability 8.9 and zero compute processes on that card immediately before launching. The child also queries occupancy before Torch CUDA initialization. The supervisor witnesses CL823 on the selected UUID and records no task PID on the GPU after exit. | Free target, matching CUDA appearance and clean exit. | Add a single incumbent compute app on the selected card before launch or leave the task PID on that card at exit. |
| P3 | {checker.name} {sha(checker)} | Dispatch §§1 and 4 and unchanged trial_stats summary. Match the original stdout with the persisted result. Recompute 20 native measured rows (zero-based indices 4–23), mean and percentiles, peak allocated and reserved byte fields, and ratios to CUDA's total device bytes. | A raw result and its exact measured rows, summaries and byte fields agree. | Change one reported step wait or peak byte value. |
| P4 | {checker.name} {sha(checker)} and {supervisor.name} {sha(supervisor)} | Dispatch §0 and owner IPC clarification. Named local exec root and /home/thsxw/cl820/cl823 are the explicit write roots. The auto-created tensor and sync IPC exception is scoped to this native loader, and matched names after teardown equal an empty list. Command scan includes SSH, build and launch records. | Writes are inside the two task roots, with an approved loader semaphore. | Replace one 118 write with an unrelated /tmp target or move it to 142. |

Timing and memory fields come from the original train implementation. The first four steps contribute to peak memory and do not appear in its recorded timing rows. The loader's native wait measures consumer stalls at the iterator, with prefetch, training overlap and the cycle through the lab drive subset. It is reported separately from compute, which starts after Lightning's device transfer.
"""
    with plan.open("x", encoding="utf-8", newline="\n") as out:
        out.write(text)
    artifacts = ("ACCEPTANCE_PLAN.md", checker.name, entry.name, supervisor.name, "bootstrap_train_118.py",
                 "launch_short.py", "mtr_read_config.json", "records/bound_inputs.json",
                 "records/preflight_118.json", "records/build_142_wire.json", "records/build_118_ssh.txt",
                 "OWNER_CLARIFICATIONS.md")
    hashes = {name: sha(HERE / name) for name in artifacts}
    print(json.dumps({"pre_fixture_sha256": hashes}, indent=2), flush=True)
    fixture = RECORDS / "acceptance_fixtures.txt"
    with fixture.open("xb") as log:
        tests = subprocess.run([sys.executable, "-B", str(checker), "fixtures"], stdout=log, stderr=subprocess.STDOUT)
    if tests.returncode != 0 or fixture.read_text(encoding="utf-8").splitlines()[-1] != "RESULT: PASS (fixtures)":
        raise RuntimeError("Prelaunch acceptance fixtures did not pass")
    if hashes != {name: sha(HERE / name) for name in artifacts}:
        raise ValueError("Frozen artifact changed during fixtures")
    frozen = RECORDS / "frozen_run.json"
    with frozen.open("x", encoding="utf-8", newline="\n") as out:
        json.dump({"freeze_taipei": datetime.now(timezone(timedelta(hours=8))).isoformat(),
                   "hashes": hashes, "fixture_sha256": sha(fixture)}, out, indent=2, sort_keys=True)
    print(f"FROZEN {frozen} sha256={sha(frozen)}", flush=True)


if __name__ == "__main__":
    main()
