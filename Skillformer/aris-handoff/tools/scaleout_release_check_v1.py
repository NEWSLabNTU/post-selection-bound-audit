"""Judge the read-only query that may lift a hold after a batch ended abnormally.

The query is a fixed text that the user runs, or approves, once.  It looks at three things:
every sshd of the account, because the other project's scan refuses any of them whatever it
touches; every process whose cwd or open files lie in this project's server tree, which covers
an extraction's descendants because they inherit its output files; and every process whose
arguments name that tree.  This tool only reads the saved output.  It connects to nothing.
Anything it cannot attribute keeps the hold: "RELEASE" needs a complete output with only the
query's own connection in it.  The user still decides, and the query must itself end normally.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


WORK_NAME = "skillformer_obs_boundary_v1"
USER = "thsxw"
QUERY = ("echo SELF=$$; echo SELFPARENT=$PPID; echo BEGIN_SSHD; ps -u %(user)s -o pid,ppid,etimes,comm | grep -E sshd; "
         "echo BEGIN_FILES; ls -l /proc/[0-9]*/cwd /proc/[0-9]*/fd/ 2>/dev/null | grep -F %(name)s; "
         "echo BEGIN_ARGS; ps -u %(user)s -o pid,args | grep -F %(name)s; echo END_QUERY" % {"user": USER, "name": WORK_NAME})
HOLD, RELEASE = "HOLD", "RELEASE"


def judge(text):
    """Returns (verdict, reasons)."""
    lines = text.splitlines()
    required = ("BEGIN_SSHD", "BEGIN_FILES", "BEGIN_ARGS", "END_QUERY")
    if any(lines.count(mark) != 1 for mark in required):
        return HOLD, ["the query output is incomplete"]
    self_rows = [line for line in lines if re.fullmatch(r"SELF=[0-9]+", line)]
    parent_rows = [line for line in lines if re.fullmatch(r"SELFPARENT=[0-9]+", line)]
    positions = [lines.index(mark) for mark in required]
    if len(self_rows) != 1 or len(parent_rows) != 1 or positions != sorted(positions):
        return HOLD, ["the query output is incomplete"]
    own_shell, own_sshd = self_rows[0].split("=")[1], parent_rows[0].split("=")[1]
    reasons, own_seen = [], False
    for line in lines[positions[0] + 1:positions[1]]:
        fields = line.split()
        if len(fields) != 4 or fields[3] != "sshd" or not fields[0].isdigit():
            reasons.append("unreadable sshd row: " + line)
        elif fields[0] == own_sshd:
            own_seen = True
        else:
            reasons.append("another sshd of the account is alive: pid %s, %s seconds" % (fields[0], fields[2]))
    if not own_seen:
        reasons.append("the query's own sshd was not identified, so the sshd list cannot be trusted")
    for line in lines[positions[1] + 1:positions[2]]:
        if line.strip():
            reasons.append("a process holds a path in this project's server tree: " + line.strip())
    for line in lines[positions[2] + 1:positions[3]]:
        fields = line.split(None, 1)
        if len(fields) != 2 or not fields[0].isdigit():
            reasons.append("unreadable process row: " + line)
        elif fields[0] != own_shell and not fields[1].startswith(("grep -F " + WORK_NAME, "ps -u " + USER)):
            reasons.append("a process names this project's server tree: pid " + fields[0])
    return (HOLD, reasons) if reasons else (RELEASE, [])


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: scaleout_release_check_v1.py SAVED_QUERY_OUTPUT", file=sys.stderr)
        return 2
    verdict, reasons = judge(Path(argv[0]).read_text(encoding="utf-8"))
    print(verdict)
    for reason in reasons:
        print(reason)
    return 0 if verdict == RELEASE else 3


if __name__ == "__main__":
    raise SystemExit(main())
