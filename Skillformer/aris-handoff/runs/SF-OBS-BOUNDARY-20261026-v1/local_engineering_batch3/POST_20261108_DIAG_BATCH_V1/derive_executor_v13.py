# -*- coding: utf-8 -*-
"""Derive execute_delegated_action_v13.py from the reviewed v12 by exact, counted replacements (v1).

Each replacement must match exactly once in v12, so the review can read v13 as v12 plus this list. Changes:
- chain v23 (common, gate, runner in this folder); the v21 coexistence module is gone, because v23 carries the
  coexistence rule itself;
- the three diagnostic batch actions (upload, launch, readback) and their bindings folder BINDINGS_V1 here;
- other-mainline processes never stop an action and may hold the GPU (user, 2026-11-09: "后续所有的任务只要不kill另一
  主线的进程就行...我们这边可以挤占资源，不kill就行"). A same-account process belongs to the other mainline when its
  command line contains /mnt/disk1/thsxw/unitraj_av2_v1. The coexistence decision is V3 with its sibling reply in
  POST_20261108_CL107_COEXISTENCE. Unknown processes that are not other-mainline still stop the action (they may be
  ours);
- the launch no longer needs free GPU memory at probe time. The batch is admitted run by run on the server
  (stage v17 admission control), and the launch itself starts no training;
- the launch's server expiry comes from the 18 runs' shared authorization expiry;
- the basis record pins the user's diagnostic batch decisions; records go to EXECUTION_V13.
usage: python -I -B derive_executor_v13.py
"""
from __future__ import annotations

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/execute_delegated_action_v12.py"
SOURCE_SHA = None  # filled below from the file; recorded in the derived header
TARGET = HERE / "execute_delegated_action_v13.py"

HEADER_OLD = '''"""Execute one delegated v20 action (upload, raw launch or raw readback) on the live policy (v12).
'''
HEADER_NEW = '''"""Execute one delegated v23 action (diagnostic batch upload, launch or readback) on the live policy (v13).

v13 (2026-11-08 diagnostic batch; derived from v12 by derive_executor_v13.py, every change listed there):
- the gate and runner are the chain v23 entries (a4_action_gate_v23.py / a4_action_runner_v23.py beside this file);
  v23 carries the coexistence rule itself, so the v21 coexistence module is not used;
- the actions are the diagnostic batch's upload, launch and readback from BINDINGS_V1 beside this file;
- other-mainline processes never stop an action and may hold the GPU (user, 2026-11-09: "我再重新重申一遍，后续所有的
  任务只要不kill另一主线的进程就行，这几天另一主线上只有一个进程。我们这边可以挤占资源，不kill就行。"). A same-account
  process belongs to the other mainline when its command line contains OTHER_MAINLINE_ROOT. The approval then binds
  POST_20261108_CL107_COEXISTENCE/OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json with its sibling reply. Same-account
  processes that are neither ours, nor listed in ALLOWED, nor other-mainline still stop the action for a human
  decision (they may be ours). Nothing of the other mainline is ever signalled;
- the launch needs no free GPU memory at probe time: the batch is admitted run by run on the server (stage v17
  admission control) and the launch itself starts no training;
- the launch's server expiry is the 18 runs' shared authorization expiry plus the margin.
'''
REPLACEMENTS = [
    ('''HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_coexist_v21 as coexist  # noqa: E402  (pins a4_action_common_v20 and installs the v21 check)
import a4_action_common_v20 as c  # noqa: E402
import readonly_server_probe_v2 as probe_tool  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402
''', '''HERE = Path(__file__).resolve().parent
DEPLOY = HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1"
sys.path.insert(0, str(HERE))
import a4_action_common_v23 as c  # noqa: E402  (puts the deploy folder on the import path)
import readonly_server_probe_v2 as probe_tool  # noqa: E402
import vpn_record_v2 as vpn_tool  # noqa: E402
'''),
    ('''BINDINGS = HERE / "BINDINGS_V11"
QUIET_FILE = "QUIET_CONFIRMATION.json"
QUIET_SCHEMA = "skillformer_a4_other_mainline_quiet_confirmation_v1"
COEXIST_FILES = ("COEXISTENCE_DECISION_V1.json", "OTHER_MAINLINE_REPLY_V1.md", "COEXISTENCE_PROCESSES.json")
''', '''BINDINGS = HERE / "BINDINGS_V1"
QUIET_FILE = "QUIET_CONFIRMATION.json"
QUIET_SCHEMA = "skillformer_a4_other_mainline_quiet_confirmation_v1"
COEXIST_DIR = HERE.parent / "POST_20261108_CL107_COEXISTENCE"
DECISION_FILE, REPLY_FILE = "OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json", "OTHER_MAINLINE_REPLY_V1.md"
OTHER_MAINLINE_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"
DECISIONS_RECORD = HERE / "USER_DIAG_BATCH_DECISIONS_VERBATIM_V1.md"
'''),
    ('''PROBES = HERE / "SERVER_PROBES"
''', '''PROBES = DEPLOY / "SERVER_PROBES"
'''),
    ('''GATE = HERE / "a4_action_gate_v21.py"
RUNNER = HERE / "a4_action_runner_v21.py"
COEXIST = HERE / "a4_action_coexist_v21.py"
CLOCKS = HERE.parent / "CLOCK_GENERIC_V1"
ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "raw_launch": ("RAW_LAUNCH_FINAL.json", "RAW_LAUNCH_REQUEST.md", "LAUNCHED"),
           "raw_readback": ("RAW_READBACK_FINAL.json", "RAW_READBACK_REQUEST.md", "READBACK_PASS")}
''', '''GATE = HERE / "a4_action_gate_v23.py"
RUNNER = HERE / "a4_action_runner_v23.py"
CLOCKS = HERE.parent / "CLOCK_GENERIC_V1"
ACTIONS = {"upload": ("UPLOAD_FINAL.json", "UPLOAD_REQUEST.md", "PASS"),
           "launch": ("LAUNCH_FINAL.json", "LAUNCH_REQUEST.md", "LAUNCHED"),
           "readback": ("READBACK_FINAL.json", "READBACK_REQUEST.md", "READBACK_PASS")}
'''),
    ('''GPU_HEADROOM_MIB = 2048  # the remote start rule: free >= cap + 2048 MiB
''', ''''''),
    ('''    coexist_raw = {name: guarded(ex, "review", lambda name=name: (ctx["bindings"] / name).read_bytes())
                   for name in COEXIST_FILES + (QUIET_FILE,)}
    required = {str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"],
                plan_pin["path"]: plan_pin["sha256"], str(texts_path): digest(texts_raw),
                **{str(path.resolve()): c.sha(path) for path in (GATE, RUNNER, COEXIST)},
                **{str((ctx["bindings"] / name).resolve()): digest(raw) for name, raw in coexist_raw.items()}}
''', '''    coexist_paths = {DECISION_FILE: COEXIST_DIR / DECISION_FILE, REPLY_FILE: COEXIST_DIR / REPLY_FILE,
                     QUIET_FILE: ctx["bindings"] / QUIET_FILE}
    coexist_raw = {name: guarded(ex, "review", lambda path=path: path.read_bytes())
                   for name, path in coexist_paths.items()}
    required = {str(Path(__file__).resolve()): c.sha(__file__), request_pin["path"]: request_pin["sha256"],
                plan_pin["path"]: plan_pin["sha256"], str(texts_path): digest(texts_raw),
                **{str(path.resolve()): c.sha(path) for path in (GATE, RUNNER, DECISIONS_RECORD)},
                **{str(coexist_paths[name].resolve()): digest(raw) for name, raw in coexist_raw.items()}}
'''),
    ('''    decision = guarded(ex, "review", lambda: json.loads(coexist_raw["COEXISTENCE_DECISION_V1.json"]))
    processes = guarded(ex, "review", lambda: json.loads(coexist_raw["COEXISTENCE_PROCESSES.json"]))
    guarded(ex, "review", lambda: c.require(
        processes["decision_sha256"] == digest(coexist_raw["COEXISTENCE_DECISION_V1.json"])
        and decision["other_mainline_reply_sha256"] == digest(coexist_raw["OTHER_MAINLINE_REPLY_V1.md"]),
        "coexistence files do not bind each other"))
''', '''    decision = guarded(ex, "review", lambda: json.loads(coexist_raw[DECISION_FILE]))
    guarded(ex, "review", lambda: c.require(
        decision["other_mainline_reply_sha256"] == digest(coexist_raw[REPLY_FILE]),
        "coexistence files do not bind each other"))
'''),
    ('''    gpu_needed = None
    if plan["action"] == "task-launch":
        gpu_needed = c.task_config(plan)[1]["limits"]["gpu_memory_cap_mib"] + GPU_HEADROOM_MIB
''', '''    gpu_needed = None  # the batch is admitted run by run on the server; the launch starts no training
'''),
    ('''    coexist_rows = processes["processes"] if plan["action"] == "task-readback" else None
''', '''    coexist_rows = True  # other-mainline processes may run during every action (user, 2026-11-09)
'''),
    ('''            coexist_gpu_mib=summary["coexist_gpu_mib"], decision=digest(coexist_raw["COEXISTENCE_DECISION_V1.json"]))
''', '''            coexist_gpu_mib=summary["coexist_gpu_mib"], decision=digest(coexist_raw[DECISION_FILE]))
'''),
    ('''        coexistence = {"coexistence_decision_path": str((ctx["bindings"] / COEXIST_FILES[0]).resolve()),
                       "coexistence_decision_sha256": digest(coexist_raw["COEXISTENCE_DECISION_V1.json"]),
''', '''        coexistence = {"coexistence_decision_path": str(coexist_paths[DECISION_FILE].resolve()),
                       "coexistence_decision_sha256": digest(coexist_raw[DECISION_FILE]),
'''),
    ('''        server_expiry = utc(c.task_config(plan)[2]["expires_at"]) + timedelta(seconds=margin)
''', '''        expiries = {auth["expires_at"] for auth in c.task_config(plan)[2].values()}  # task_config: exactly one
        server_expiry = utc(expiries.pop()) + timedelta(seconds=margin)
'''),
    ('''        "delegation_record": pin(HERE / "DELEGATED_DEPLOY_DECISIONS_20261108_V1.md"),
''', '''        "user_decisions_record": pin(DECISIONS_RECORD),
'''),
    ('''    runs = Path(out_root or HERE / "EXECUTION_V12") / plan["entry"]
''', '''    runs = Path(out_root or HERE / "EXECUTION_V13") / plan["entry"]
'''),
    ('''usage: python -I -B execute_delegated_action_v12.py {upload|raw_launch|raw_readback} <review dir>/RESPONSE_TEXT.md
''', '''usage: python -I -B execute_delegated_action_v13.py {upload|launch|readback} <review dir>/RESPONSE_TEXT.md
'''),
    ('    bound = {(e["comm"], e["args"]): e["max_count"] for e in (coexist or [])}\n    shared = [r for r in rows if r["pid"] not in own and (r["comm"], r["args"]) in bound]\n    for key, limit in bound.items():\n        if sum(1 for r in shared if (r["comm"], r["args"]) == key) > limit:\n            raise ValueError("more coexisting processes than allowed for: %s" % key[1][:120])\n    others = [r for r in rows if r["pid"] not in own and (r["comm"], r["args"]) not in bound]\n',
     '    # other-mainline processes (command line under its root) may run and hold the GPU; they are never signalled\n    shared = [r for r in rows if r["pid"] not in own and coexist and OTHER_MAINLINE_ROOT in r["args"]]\n    others = [r for r in rows if r["pid"] not in own and r not in shared]\n'),
]


def main():
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    crlf = "\r\n" in text
    text = text.replace("\r\n", "\n")
    if text.count(HEADER_OLD) != 1:
        raise SystemExit("header differs")
    text = text.replace(HEADER_OLD, HEADER_NEW)
    for index, (old, new) in enumerate(REPLACEMENTS):
        if text.count(old) != 1:
            raise SystemExit("replacement %d does not match exactly once" % index)
        text = text.replace(old, new)
    code = text.split("from __future__ import annotations", 1)[1]  # the history notes above keep their names
    for gone in ("coexist.", "COEXIST_FILES", "COEXIST,", "EXECUTION_V12", "_v21", "_v20", "raw_launch",
                 "PROCESSES_FILE", "bound ="):
        if gone in code:
            raise SystemExit("left over after derivation: " + gone)
    out = text.replace("\n", "\r\n") if crlf else text
    TARGET.write_bytes(out.encode("utf-8"))
    print({"source": str(SOURCE), "source_sha256": hashlib.sha256(raw).hexdigest(),
           "target": str(TARGET), "target_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(),
           "replacements": len(REPLACEMENTS)})


if __name__ == "__main__":
    main()
