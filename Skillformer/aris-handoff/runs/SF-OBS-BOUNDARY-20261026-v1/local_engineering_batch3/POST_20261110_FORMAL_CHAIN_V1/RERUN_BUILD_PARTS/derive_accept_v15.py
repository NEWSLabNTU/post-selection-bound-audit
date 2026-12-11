"""Derive a4_detached_accept_v15.py from v14 by exact, asserted replacements (design v10.1 §4.1, §4.3, §7)."""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_text(encoding="utf-8")


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:90])
    t = t.replace(old, new)


swap('''- Returned artifacts are saved under short flat names `<run_id>/<name>` (Windows path limit).
"""''', '''- Returned artifacts are saved under short flat names `<run_id>/<name>` (Windows path limit).

v15 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS), chain v24, remote v16,
supervisor v15. Differences from v14:
- the run set is the plan's own (one run of the `diag_rerun` profile), compared exactly across spec, scheduler
  result, terminal envelope and returned evidence; no §3.4 selection is computed (amended_state_v1 does that);
- the terminal interval is checked on monotonic timestamps (round-7/8 items): origin <= server_started_monotonic
  (= the receipt pair's monotonic) <= child_started_monotonic <= child_finished_monotonic
  <= terminal_finished_monotonic <= origin + remote_hard, child duration <= child_hard; UTC fields are reported only;
- the launch receipt must carry `launch_clock_pair`; a readback after a lost acknowledgement authenticates the
  returned receipt by the locked target, marker, plan, file pins, limits, timeouts and bundle pins, and the accepted
  result records its SHA (`launch_sha256`) for exact re-verification;
- run classes include NOT_STARTED_SPAWN_LATE and CLOCK_INCONSISTENT_NOT_SPAWNED; the v14 GPU-observation
  requirement applies to exit-3 admissions only (exit-5 admissions leave none); each run row must carry
  `training_dir_present` and `gpu_checks_dir_present`; the deeper linkage is classify_attempt_v1's (design §4.3).
"""''')
swap('import math\n' if 'import math\n' in t else 'import json\n', ('import math\n' if 'import math\n' in t else 'import json\nimport math\n'))
swap('import a4_action_common_v23 as c\n', 'import a4_action_common_v24 as c\n')
swap('import a4_detached_remote_v15 as remote\n', 'import a4_detached_remote_v16 as remote\n')
swap('import a4_detached_supervisor_v14 as sup\n', 'import a4_detached_supervisor_v15 as sup\n')
swap('RUN_CLASSES = {"COMPLETE", "FAILED", "NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "UNKNOWN"}',
     'NOT_STARTED = {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE", "NOT_STARTED_SPAWN_LATE", "CLOCK_INCONSISTENT_NOT_SPAWNED"}\n'
     'RUN_CLASSES = {"COMPLETE", "FAILED", "UNKNOWN"} | NOT_STARTED')
# run set from the plan
swap('''    require(isinstance(value.get("run_evidence"), dict) and set(value["run_evidence"]) == set(c.RUN_IDS),
            "batch run evidence differs")''',
     '''    run_ids = {row["run_id"] for row in spec["runs"]}
    require(len(run_ids) == 1 and isinstance(value.get("run_evidence"), dict) and set(value["run_evidence"]) == run_ids,
            "batch run evidence differs")''')
swap('''        if pinned is not None:
            check_returned(run_id, files, pinned[run_id])''',
     '''        if pinned is not None:
            check_returned(run_id, files, pinned[run_id])
            present = pinned[run_id].get("gpu_checks_dir_present")
            require(type(pinned[run_id].get("training_dir_present")) is bool and isinstance(present, dict)
                    and all(type(v) is bool and k.isdigit() for k, v in present.items()),
                    "run directory attestations differ: " + run_id)''')
swap('''        elif klass in {"NOT_STARTED_GPU", "NOT_STARTED_DEADLINE"}:
            admissions, _ = last_admission_gpu(files, cap)
            require(not any(name.startswith("training/") for name in files)
                    and all(admission_decision(obs) in {"INSUFFICIENT", "UNKNOWN"} for obs in admissions.values())
                    and (klass == "NOT_STARTED_DEADLINE" or admissions), "not-started run evidence differs: " + run_id)''',
     '''        elif klass in NOT_STARTED:
            admissions, _ = last_admission_gpu(files, cap)
            require(not any(name.startswith("training/") for name in files)
                    and all(admission_decision(obs) in {"INSUFFICIENT", "UNKNOWN"} for obs in admissions.values())
                    and (klass != "NOT_STARTED_GPU" or admissions), "not-started run evidence differs: " + run_id)''')
swap('''    return rows, saved, selection(rows)''', '''    return rows, saved, None  # no §3.4 selection for diag_rerun: amended_state_v1 computes it''')
# terminal: launch receipt and monotonic interval
swap('''    sync_runner.validate_interval(task, plan)''', '''    validate_interval_monotonic(task, launch, plan)''')
swap('''            and launch["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]),
            "detached launch receipt does not bind the batch")''',
     '''            and launch["verified_files"] == c.file_shas(plan["payload"]["bundle"]["files"]),
            "detached launch receipt does not bind the batch")
    pair = launch.get("launch_clock_pair")
    require(isinstance(pair, dict) and set(pair) == {"monotonic", "utc"} and isinstance(pair["monotonic"], float)
            and launch["origin"] <= pair["monotonic"], "launch clock pair differs")
    instant(pair["utc"])''')
swap('''                and set(details["runs"]) == set(c.RUN_IDS)''',
     '''                and set(details["runs"]) == {row["run_id"] for row in c.task_config(plan)[0]["runs"]}''')
swap('''def accept_readback(value, target, plan, ssh_exit):''', '''def validate_interval_monotonic(task, launch, plan):
    """v7's UTC interval bounds, in the monotonic domain (design v10.1 §7)."""
    budget = timeouts(plan["limits"])
    names = ("server_started_monotonic", "child_started_monotonic", "child_finished_monotonic",
             "terminal_finished_monotonic")
    values = [task.get(name) for name in names]
    require(all(type(v) is float and math.isfinite(v) for v in values), "monotonic timing fields differ")
    s0, c0, c1, t1 = values
    require(s0 == launch["launch_clock_pair"]["monotonic"]
            and launch["origin"] <= s0 <= c0 <= c1 <= t1 <= launch["origin"] + budget["remote_hard"]
            and c1 - c0 <= budget["child_hard"], "remote task monotonic interval differs")
    for name in ("server_started_at", "server_finished_at", "child_started_at", "child_finished_at"):
        if task.get(name) is not None:
            instant(task[name])  # reported only


def accept_readback(value, target, plan, ssh_exit):''')
swap('''    result = {"outcome": outcome, "diagnostic_observation": True, "eligible_for_u": False,
              "runs": rows, "selection": chosen if outcome == "COMPLETE" else None}''',
     '''    result = {"outcome": outcome, "diagnostic_observation": True, "eligible_for_u": False,
              "runs": rows, "selection": None, "launch_sha256": value.get("launch_sha256")}''')
# code review round 1, item 10: the full receipt contract locally, before a recovered launch SHA can be registered
swap('''    instant(pair["utc"])
    deadlines = proc.times(launch["origin"], launch["timeouts"])''',
     '''    instant(pair["utc"])
    caps = {request["limits"]["gpu_memory_cap_mib"] for request in c.task_config(plan)[1].values()}
    require(len(caps) == 1 and launch.get("gpu_memory_cap_mib") == next(iter(caps))
            and type(launch.get("gpu_memory_cap_mib")) is int
            and launch.get("bundle_root") == plan["payload"]["bundle"]["root"],
            "detached launch receipt GPU cap or bundle root differs from the launch plan")
    deadlines = proc.times(launch["origin"], launch["timeouts"])''')
# code review round 2, item 8: every not-started class needs the positive training/ absence attestation
swap('''        elif klass in NOT_STARTED:
            admissions, _ = last_admission_gpu(files, cap)''',
     '''        elif klass in NOT_STARTED:
            require(pinned[run_id]["training_dir_present"] is False,
                    "not-started run without the training/ absence attestation: " + run_id)
            admissions, _ = last_admission_gpu(files, cap)''')
dst.write_bytes(t.encode("utf-8"))
print("ok", len(t))
