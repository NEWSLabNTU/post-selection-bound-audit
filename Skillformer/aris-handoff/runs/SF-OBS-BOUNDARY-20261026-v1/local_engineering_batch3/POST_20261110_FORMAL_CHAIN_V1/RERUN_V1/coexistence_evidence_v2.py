# -*- coding: utf-8 -*-
"""Coexistence evidence for the diagnostic reruns (design RERUN_CHAIN_DESIGN_V10_1.md §5.3; replaces, for
`diag_rerun`, v23's single-decision `generic_coexistence_evidence_v1`, its `GPU_QUIET => RUNNING` implication and its
single-reply check).

Two separate facts:
- R1 (window level, `other_mainline_gpu_job_or_waiter_running_user_confirmed`): true exactly when the user's approval
  lists at least one GPU job that has a job reply record; false otherwise (the no-waiter part then rests on the
  user's window confirmation).
- Coverage (probe level): every other-mainline process the execution probe shows must pass three ordered checks:
  1. waiter evidence (a script or executable basename containing launch, queue or wait) refuses, for every process
     (listed job, unlisted job or no job key);
  2. GPU-work evidence (GPU memory, a training or job entry, a CUDA setting) requires a job key with a reply record
     listed in the approval;
  3. everything else is covered by the window confirmation, provided it uses the v6 wording and covers the action.
Evidence types: a job reply record authorizes that job key's processes to run and hold GPU memory in the window, and
nothing else; the window confirmation covers processes without waiter or GPU-work evidence, never GPU work.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

OTHER_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"
JOB_KEY = re.compile(r"/unitraj_av2_v1/(?:code|configs)/(task_[A-Za-z0-9_]+)/")
WAITER = re.compile(r"(launch|queue|wait)", re.IGNORECASE)
GPU_ENTRY = re.compile(r"(?:^|/)(train_entry\.py|job_[A-Za-z0-9_]*\.py)(?:\s|$)|\s--mode\s+train(?:\s|$)"
                       r"|CUDA_VISIBLE_DEVICES=\S+|\s--device\s+cuda")
WINDOW_SCHEMA = "skillformer_rerun_window_confirmation_v3"
WINDOW_QUESTION = ("另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU"
                   "（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？")
RECORD_SCHEMA = "skillformer_cross_mainline_coexistence_decision_v1"
# CL107 is covered by the existing decision V3 and its sibling reply, mapped explicitly to its job key (that decision
# predates the job_key field). Every later record must name its job in `job_key`.
CL107_JOB = "task_CL107_formal_v3"
CL107_DECISION_SHA = "82fded740984f1e3e53633b20a6f604a2e575bcc22f2855a7100a2b5b85101db"
CL107_REPLY_SHA = "ba390d26ada47675c42ee195b193e95a74d2ec828fa3b5ba155767989f26f578"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def job_key(args):
    match = JOB_KEY.search(args)
    return match.group(1) if match else None


def script_basenames(args):
    """Basenames of the executable and of every path-like argument ending in a script or binary name."""
    names = []
    for token in args.split():
        if "/" in token or token.endswith((".py", ".sh")):
            names.append(token.rstrip("/").rsplit("/", 1)[-1])
    return names


def attribute(rows):
    """The one process-tree attribution shared by the executor, gate and runner (code review round 3 item 2; round 4
    item 1). Membership and job identity are separate:
    - membership: a row whose own command line names the other mainline's root, or whose parent chain (ppid,
      transitively) reaches such a row, is an other-mainline process;
    - identity: a member's own command line decides its job whenever it names one (an explicit key is never replaced
      by an ancestor's); only a member naming no job takes the job of its nearest ancestor that has one; a member with
      no such ancestor has no job key (so GPU work there is refused by the coverage rule).
    Returns {pid: job key or None} for the members."""
    by_pid = {row["pid"]: row for row in rows}
    members = {row["pid"] for row in rows if OTHER_ROOT in row["args"]}
    grown = True
    while grown:
        grown = False
        for row in rows:
            if row["pid"] not in members and row.get("ppid") in members:
                members.add(row["pid"])
                grown = True

    def identity(pid):
        seen = set()
        while pid in members and pid not in seen:
            seen.add(pid)
            own = job_key(by_pid[pid]["args"])
            if own is not None:
                return own
            pid = by_pid[pid].get("ppid")
        return None
    return {pid: identity(pid) for pid in members}


def classify(rows, apps):
    """Other-mainline processes of a probe (rows: pid/ppid/comm/args; apps: pid/used_mib) with their evidence. Every
    attributed row, descendants included (round 3 item 2), gets the waiter and GPU-work evidence of its own command
    line and GPU memory, so the coverage checks apply to it."""
    gpu = {}
    for app in apps:
        gpu[app["pid"]] = gpu.get(app["pid"], 0) + app["used_mib"]
    jobs = attribute(rows)
    found = []
    for row in rows:
        if row["pid"] not in jobs:
            continue
        found.append({"pid": row["pid"], "job": jobs[row["pid"]], "gpu_mib": gpu.get(row["pid"], 0),
                      "waiter": any(WAITER.search(name) for name in script_basenames(row["args"])),
                      "gpu_work": gpu.get(row["pid"], 0) > 0 or GPU_ENTRY.search(" " + row["args"]) is not None,
                      "args": row["args"][:200]})
    return found


def check_record(job, decision_raw, reply_raw):
    """A job reply record authorizes exactly its own job key: CL107 by the explicit mapping, any later job by
    the decision's job_key field; the decision always binds its reply by SHA."""
    decision = json.loads(decision_raw)
    require(decision.get("schema") == RECORD_SCHEMA and decision.get("other_mainline_reply_sha256") == sha(reply_raw),
            "coexistence decision does not bind its reply")
    if job == CL107_JOB:
        require(sha(decision_raw) == CL107_DECISION_SHA and sha(reply_raw) == CL107_REPLY_SHA,
                "the CL107 mapping covers only decision V3 and its reply")
    else:
        require(decision.get("job_key") == job, "coexistence decision names another job than %s" % job)
    return decision


def load_record(decision_path, reply_path, job):
    decision_raw, reply_raw = Path(decision_path).read_bytes(), Path(reply_path).read_bytes()
    return check_record(job, decision_raw, reply_raw), sha(decision_raw), sha(reply_raw)


def parse_rows(stdout):
    """ps rows (pid, ppid, comm, args) and GPU apps (pid, used_mib) from the read-only probe's stdout."""
    lines = stdout.replace("\r\n", "\n").split("\n")
    g, a = lines.index("===GPU"), lines.index("===APPS")
    rows = []
    for line in lines[1:g]:
        parts = line.split(None, 6)
        require(len(parts) == 7 and all(p.isdigit() for p in parts[:3]), "unparsable ps row")
        rows.append({"pid": int(parts[0]), "ppid": int(parts[1]), "comm": parts[5], "args": parts[6]})
    apps = []
    for line in lines[a + 1:]:
        if line.strip():
            pid, mem = (int(v.strip()) for v in line.split(","))
            apps.append({"pid": pid, "used_mib": mem})
    return rows, apps


def window_question(jobs):
    """The v6 question, extended in code review round 2 (item 4) with the exact job list it is asked about and the
    only reply format that confirms a window."""
    listed = "、".join(sorted(jobs)) if jobs else "无"
    return (WINDOW_QUESTION + "\n已列出、已有回复的作业：" + listed
            + "\n请只回复时长（例如“48小时”或“90分钟”）；任何其他回复都视为没有确认窗口。")


WINDOW_ANSWER = re.compile(r"\s*([1-9][0-9]{0,4})\s*(小时|分钟)\s*[。.]?\s*")


def window_minutes(answer):
    """Minutes confirmed by an affirmative reply in the required format; anything else confirms nothing."""
    match = WINDOW_ANSWER.fullmatch(answer) if isinstance(answer, str) else None
    require(match is not None, "the window reply is not an affirmative duration")
    return int(match.group(1)) * (60 if match.group(2) == "小时" else 1)


def window_end(window):
    from datetime import datetime, timedelta
    return datetime.fromisoformat(window["window_start_utc"]) + timedelta(minutes=window["minutes"])


def check_window(window, action_seconds_needed, now_utc):
    """The window confirmation is the user's affirmative duration answer to the question naming exactly the listed
    jobs (round 2 item 4), already in force, and covering the action."""
    from datetime import datetime
    require(window.get("schema") == WINDOW_SCHEMA and isinstance(window.get("listed_gpu_jobs"), list)
            and len(set(window["listed_gpu_jobs"])) == len(window["listed_gpu_jobs"])
            and window.get("question_verbatim") == window_question(window["listed_gpu_jobs"])
            and type(window.get("minutes")) is int and window["minutes"] == window_minutes(window.get("user_answer_verbatim")),
            "window confirmation is not the affirmative reply to the question about these jobs")
    start = datetime.fromisoformat(window["window_start_utc"])
    require(start.tzinfo is not None and start <= now_utc, "window confirmation is not yet in force")
    left = (window_end(window) - now_utc).total_seconds()
    require(left >= action_seconds_needed, "window confirmation does not cover the action")
    return left


def check_coverage(processes, listed_jobs, window_ok):
    """The three ordered checks over every other-mainline process. listed_jobs: job keys with reply records that
    the approval lists. Raises on the first uncovered process (preflight refusal P2)."""
    for proc in processes:
        require(not proc["waiter"], "other-mainline waiter evidence (pid %d): refused" % proc["pid"])
        if proc["gpu_work"]:
            require(proc["job"] is not None and proc["job"] in listed_jobs,
                    "other-mainline GPU work without a listed reply record (pid %d, job %s)" % (proc["pid"], proc["job"]))
        else:
            require(window_ok, "other-mainline process without a window confirmation (pid %d)" % proc["pid"])
    return True


def approval_flags(processes, listed_jobs):
    """R1 is the user's window-level fact; RUNNING is the probe fact. R1 true with RUNNING false is valid."""
    return {"other_mainline_gpu_job_or_waiter_running_user_confirmed": bool(listed_jobs),
            "other_mainline_server_action_running_user_confirmed": bool(processes)}
