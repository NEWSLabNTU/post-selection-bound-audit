"""Derive a4_detached_remote_v16.py from v15 by exact, asserted replacements (design v10.1 §2.2, §4.0)."""
import sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_text(encoding="utf-8")


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:90])
    t = t.replace(old, new)


swap('''raw/output_only behave exactly as in v14.
"""''', '''raw/output_only behave exactly as in v14.
v16 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md, Codex design round 10 PASS): serves only `diag_rerun`
with supervisor v15. Differences from v15:
- launch accepts only `diag_rerun`; its controls are task_spec.json, one policy and one request (the single run);
- the bundle is verified file by file (verify_files) before the task root is written, as before;
- the launch receipt carries `launch_clock_pair` = {monotonic, utc}, read back to back at launch; supervisor v15
  and accept v15 derive the UTC supervised deadline from it;
- the watchdog starts `<bundle>/a4_detached_supervisor_v15.py`;
- readback collects the same files as v15 (a lost acknowledgement is recovered from the returned receipt).
"""''')
swap('import a4_detached_supervisor_v14 as sup\n', 'import a4_detached_supervisor_v15 as sup\n')
swap('BATCH = "diag_batch"\n', 'BATCH = "diag_rerun"\n')
swap('''    proc.require("task_spec.json" in names and len(names) == 37''', '''    proc.require("task_spec.json" in names and len(names) == 3''')
swap('''    proc.require(config["stage"] in HEADS or config["stage"] == BATCH,''', '''    proc.require(config["stage"] == BATCH,''')
swap('''    server_started_at = sup.stamp()
''', '''    server_started_at = sup.stamp()
    clock_pair = {"monotonic": time.monotonic(), "utc": sup.stamp()}  # one paired sample, read back to back
''')
swap('''    row = {"schema": LAUNCH_SCHEMA, **target, "origin": origin, "attempt": 1,
           "server_started_at": server_started_at, "timeouts": timeouts(config["limits"]),''',
     '''    row = {"schema": LAUNCH_SCHEMA, **target, "origin": origin, "attempt": 1,
           "server_started_at": server_started_at, "launch_clock_pair": clock_pair,
           "timeouts": timeouts(config["limits"]),''')
swap('''str(bundle / "a4_detached_supervisor_v14.py")''', '''str(bundle / "a4_detached_supervisor_v15.py")''')
# ---- round 3 (2026-11-10, found by the 241 integrated walk, r3): the readback census retries on uncertainty.
# The readback took ONE marker census; any same-account process that exited during the scan (on 241 the other
# mainline's job starts short nvidia-smi queries all the time) counts as unknown, so a finished task read back as
# UNRESOLVED. Now an uncertain census (unknown or unreadable rows) is taken again, up to CENSUS_ROUNDS times
# CENSUS_RETRY_SECONDS apart, never within CENSUS_RESERVE_SECONDS of the readback deadline; a certain census ends it
# (with or without marker processes: COMPLETE and RUNNING_BY_READBACK both need certainty).
# The returned census is the last one taken, so every acceptance rule is unchanged.
swap("""    census = proc.scan(selector, deadline, task_session=task_session)
    row = {"outcome": "UNRESOLVED", "census": census,""",
     """    census = proc.scan(selector, deadline, task_session=task_session)
    for _ in range(CENSUS_ROUNDS - 1):  # round 3: an uncertain census is retaken (both COMPLETE and
        # RUNNING_BY_READBACK need a census without unknown/unreadable rows)
        if (census["unknown"] == census["unreadable"] == 0
                or time.monotonic() + CENSUS_RETRY_SECONDS + CENSUS_RESERVE_SECONDS >= deadline):
            break  # certain, or too little time left: the readback never runs into its deadline
        time.sleep(CENSUS_RETRY_SECONDS)
        proc.before(deadline)
        census = proc.scan(selector, deadline, task_session=task_session)
    row = {"outcome": "UNRESOLVED", "census": census,""")
swap("""META_CAP = 64 << 10
""", """META_CAP = 64 << 10
CENSUS_ROUNDS = 240  # round 3: readback marker censuses at most (while uncertain; <= ~2 min). Measured on 241:
# 33 of 40 censuses were uncertain, all from processes (of any user) that exited between the /proc listing and
# the owner read; a clear census came in ~1 of 5 tries
CENSUS_RETRY_SECONDS = 0.5  # round 3: pause between readback censuses
CENSUS_RESERVE_SECONDS = 30.0  # round 3: no census retry once less than this (plus one pause) is left
""")
swap("""- the watchdog starts `<bundle>/a4_detached_supervisor_v15.py`;""",
     """- the watchdog starts `<bundle>/a4_detached_supervisor_v15.py`;
- round 3: the readback retakes an uncertain marker census (unknown/unreadable rows) up to CENSUS_ROUNDS times,
  CENSUS_RETRY_SECONDS apart, and never within CENSUS_RESERVE_SECONDS of its deadline; the last census is returned;""")
dst.write_bytes(t.encode("utf-8"))
print("ok", len(t))
