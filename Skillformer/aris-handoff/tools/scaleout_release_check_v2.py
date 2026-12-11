"""Read the output of the read-only query that looks for residue after a batch ended abnormally.

The query is a fixed text that the user runs, or approves, once.  It looks at every sshd of the
account, because the other project's scan refuses any of them whatever it touches; at every
process whose cwd or open files lie in this project's server tree; and at every process whose
arguments name that tree.  This tool only reads the saved output and connects to nothing.

It can find residue.  It can never show that there is none: a check that failed, or a process it
could not read, looks the same as an empty section.  So no result of this tool releases a hold.
Release rests on exit evidence for every started parent, as the batch request says.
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
RESIDUE_FOUND, NOTHING_FOUND, INCOMPLETE = "RESIDUE_FOUND", "NOTHING_FOUND_NOT_A_RELEASE", "INCOMPLETE_OUTPUT"


def judge(text):
    """Returns (result, details).  No result means the hold may be lifted."""
    lines = text.splitlines()
    required = ("BEGIN_SSHD", "BEGIN_FILES", "BEGIN_ARGS", "END_QUERY")
    if any(lines.count(mark) != 1 for mark in required):
        return INCOMPLETE, ["a section marker is missing or repeated"]
    self_rows = [line for line in lines if re.fullmatch(r"SELF=[0-9]+", line)]
    parent_rows = [line for line in lines if re.fullmatch(r"SELFPARENT=[0-9]+", line)]
    positions = [lines.index(mark) for mark in required]
    if len(self_rows) != 1 or len(parent_rows) != 1 or positions != sorted(positions):
        return INCOMPLETE, ["the query's own identity or section order differs"]
    own_shell, own_sshd = self_rows[0].split("=")[1], parent_rows[0].split("=")[1]
    residue, unreadable, own_seen = [], [], False
    for line in lines[positions[0] + 1:positions[1]]:
        fields = line.split()
        if len(fields) != 4 or fields[3] != "sshd" or not fields[0].isdigit():
            unreadable.append("unreadable sshd row: " + line)
        elif fields[0] == own_sshd:
            own_seen = True
        else:
            residue.append("another sshd of the account is alive: pid %s, %s seconds" % (fields[0], fields[2]))
    if not own_seen:
        unreadable.append("the query's own sshd was not identified, so the sshd list cannot be trusted")
    for line in lines[positions[1] + 1:positions[2]]:
        if line.strip():
            residue.append("a process holds a path in this project's server tree: " + line.strip())
    for line in lines[positions[2] + 1:positions[3]]:
        fields = line.split(None, 1)
        if len(fields) != 2 or not fields[0].isdigit():
            unreadable.append("unreadable process row: " + line)
        elif fields[0] != own_shell and not fields[1].startswith(("grep -F " + WORK_NAME, "ps -u " + USER)):
            residue.append("a process names this project's server tree: pid " + fields[0])
    if residue:
        return RESIDUE_FOUND, residue + unreadable
    if unreadable:
        return INCOMPLETE, unreadable
    return NOTHING_FOUND, []


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: scaleout_release_check_v2.py SAVED_QUERY_OUTPUT", file=sys.stderr)
        return 2
    result, details = judge(Path(argv[0]).read_text(encoding="utf-8"))
    print(result)
    for line in details:
        print(line)
    print("This result does not lift the hold; that needs exit evidence for every started parent.")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
