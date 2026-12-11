#!/usr/bin/env python3
"""CL665 supplement 01, executor runner: run `python send_packet_cl665_r2.py <mode>` inside the task folder exactly once
and store its raw output (stdout and stderr together, bytes as produced) in <out>, the exit code and clock times in
<out>.exit.txt. The script name is fixed here, so this runner cannot run a send on the original script.

usage: run_and_record_cl665_r2.py <task folder> <mode: check|selftest|send|send-stream> <out file under records>
The runner adds nothing to the command line. It sets PYTHONIOENCODING=utf-8 for the child. Refuses to overwrite <out> or
<out>.exit.txt, and creates both BEFORE the child starts, so a second invocation with the same <out> cannot start a
second child.
"""
import datetime, os, subprocess, sys
from pathlib import Path

SCRIPT = "send_packet_cl665_r2.py"
task, mode, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
assert mode in ("check", "selftest", "send", "send-stream")
side = Path(str(out) + ".exit.txt")
now = lambda: datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(side, "x", encoding="utf-8", newline="\n") as s, open(out, "xb") as f:
    s.write(f"command: {sys.executable} {SCRIPT} {mode}\ncwd: {task}\nstarted: {now()}\n")
    s.flush()
    r = subprocess.run([sys.executable, SCRIPT, mode], cwd=task, env=dict(os.environ, PYTHONIOENCODING="utf-8"),
                       stdout=f, stderr=subprocess.STDOUT)
    s.write(f"ended: {now()}\nexit: {r.returncode}\n")
sys.stdout.buffer.write(open(out, "rb").read())
sys.stdout.buffer.write(open(side, "rb").read())
sys.exit(r.returncode)
