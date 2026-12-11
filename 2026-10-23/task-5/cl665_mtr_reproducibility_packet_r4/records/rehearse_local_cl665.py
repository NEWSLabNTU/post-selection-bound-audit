#!/usr/bin/env python3
"""CL665 executor rehearsal on this PC: modes check and selftest of send_packet_cl665.py on COPIES in a scratch folder
outside the task folder. Neither mode makes a request. The same cases as the writer's rehearse_send_check_cl665.sh, run
with the interpreter that will run the real modes. Each case prints the expected outcome and the observed exit code.

usage: rehearse_local_cl665.py <task folder> <scratch folder that does not exist yet> <out.txt>
Refuses an existing scratch folder and refuses to overwrite <out.txt>.
"""
import os, shutil, subprocess, sys
from pathlib import Path

task, scratch, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
assert task.resolve() not in scratch.resolve().parents and scratch.resolve() != task.resolve(), "scratch must be outside the task folder"
scratch.mkdir()  # fails if it exists
for n in ("send_packet_cl665.py", "PACKET_CL665_MTR_REPRODUCIBILITY_r4.md"):
    shutil.copyfile(task / n, scratch / n)
review = scratch / "PRE_SEND_REVIEW_CL665.md"
buf = [f"interpreter {sys.executable} {sys.version.split()[0]}"]
bad = 0


def run(name, expect_zero, mode):
    global bad
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "send_packet_cl665.py", mode], cwd=scratch, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    tail = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n").rstrip("\n").split("\n")[-5:]
    ok = (r.returncode == 0) == expect_zero
    bad += not ok
    buf.append(f"== case: {name} | expected exit: {'0' if expect_zero else 'nonzero'}")
    buf.extend(tail)
    buf.append(f"{'OK  ' if ok else 'DIFF'} observed exit: {r.returncode}")


run("selftest", True, "selftest")
run("review file absent", False, "check")
review.write_bytes(b"x\nVERDICT: CLEAN\n")
run("single CLEAN line, pinned packet", True, "check")
review.write_bytes(b"x\nVERDICT: REVISE\n")
run("verdict REVISE", False, "check")
review.write_bytes(b"VERDICT: CLEAN\nVERDICT: CLEAN\n")
run("two verdict lines", False, "check")
review.write_bytes(b"x\nVERDICT: CLEAN\n")
(scratch / "fable.reserved").write_bytes(b"")
run("an earlier reservation exists", False, "check")
(scratch / "fable.reserved").rename(scratch / "moved_aside.reserved")
(scratch / "fable_response.md").write_bytes(b"")
run("an earlier response file exists", False, "check")
(scratch / "fable_response.md").rename(scratch / "moved_aside_response.md")
with open(scratch / "PACKET_CL665_MTR_REPRODUCIBILITY_r4.md", "ab") as f:
    f.write(b" ")
run("packet with one byte appended", False, "check")
buf.append("files left in scratch: " + " ".join(sorted(p.name for p in scratch.iterdir())))
buf.append(f"REHEARSAL cases_not_as_expected={bad}")
with open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(buf) + "\n")
sys.stdout.buffer.write(("\n".join(buf) + "\n").encode("utf-8"))
sys.exit(1 if bad else 0)
