"""Rule-12 scan for the Supplement 04 delivery: supp03/scan_commands.py, which is kept unchanged, with three changes.

Why (written before this runs): the window must begin where the last delivered scan ended, and the folders and the
checksum list created since then must be covered.  What changes:
  a. window start = 2026-11-22T08:52:20 UTC, the end of the Supplement 03 scan;
  b. supp04/ is added to the script folders scanned;
  c. the Supplement 03 checksum list is added to the digests recomputed.
The patterns and all six sections are untouched.  Each replacement must apply exactly once.
"""
import pathlib
import sys

src = (pathlib.Path(__file__).resolve().parent.parent / 'supp03' / 'scan_commands.py').read_text(encoding='utf-8')
changes = [
    ("SINCE = '2026-11-22T07:56:00'", "SINCE = '2026-11-22T08:52:20'"),
    ("for d in ('ssh', 'launcher', 'supp03')", "for d in ('ssh', 'launcher', 'supp03', 'supp04')"),
    ("lists += [(p, W) for p in",
     "lists.append((W / 'records' / 'SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt', W))\nlists += [(p, W) for p in"),
]
for old, new in changes:
    if src.count(old) != 1:
        print('STOP: replacement does not apply exactly once:', old)
        sys.exit(1)
    src = src.replace(old, new)
exec(compile(src, 'scan_commands.py (as amended by _04)', 'exec'), {'__name__': '__main__', '__file__': __file__})
