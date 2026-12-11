"""Rule-12 scan from a given time: supp03/scan_commands.py, which is kept unchanged, with three changes.

usage: scan_commands_since.py START_UTC      e.g. 2026-11-22T09:11:51

Why (written before this runs): every delivery needs a scan from the end of the last delivered one, so the start becomes
an argument and the coverage follows what has been delivered since.  What changes:
  a. window start = the argument;
  b. every script folder of wave 2 created so far is scanned (supp04, resume01 added);
  c. every SHA256SUMS_CL308_W2_SUPPLEMENT_*.txt list is recomputed, not the first one alone.
The patterns and all six sections are untouched.  Each replacement must apply exactly once.
"""
import pathlib
import re
import sys

if len(sys.argv) != 2 or not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d', sys.argv[1]):
    sys.exit('START_UTC?')
src = (pathlib.Path(__file__).resolve().parent.parent / 'supp03' / 'scan_commands.py').read_text(encoding='utf-8')
changes = [
    ("SINCE = '2026-11-22T07:56:00'", "SINCE = '%s'" % sys.argv[1]),
    ("for d in ('ssh', 'launcher', 'supp03')", "for d in ('ssh', 'launcher', 'supp03', 'supp04', 'resume01')"),
    ("lists = [(W / 'records' / 'SHA256SUMS_CL308_W2_SUPPLEMENT_01.txt', W)]",
     "lists = [(p, W) for p in sorted((W / 'records').glob('SHA256SUMS_CL308_W2_SUPPLEMENT_*.txt'))]"),
]
for old, new in changes:
    if src.count(old) != 1:
        print('STOP: replacement does not apply exactly once:', old)
        sys.exit(1)
    src = src.replace(old, new)
exec(compile(src, 'scan_commands.py (as amended by _since)', 'exec'), {'__name__': '__main__', '__file__': __file__})
