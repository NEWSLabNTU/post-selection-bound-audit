"""CL436: the rule 12 scan for the S35 stop report, derived from s30. A new file and its diff; s30 is only read.

Changed: the window starts at the last delivery's scan (2026-11-23 01:10:08 +08:00); the two records of the gap-table
review workflow are scanned; correction 01 joins the recomputed files.
"""
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC, OUT = S / 'check/s30_scan_commands.py', S / 'check/s36_scan_commands.py'
DIFF = S / 'records/D12_s30_vs_s36.diff'
text = SRC.read_text(encoding='utf-8')
SWAP = [
    ('for correction 01 of the ssh-collision stop report.', 'for the S35 stop report of CL436 supplement 12.'),
    ('(2026-11-23 00:41:14 +08:00);', '(2026-11-23 01:10:08 +08:00);'),
    ('the six records of the audit workflow', 'the two records of the review workflow'),
    ('workflows/wf_04a379b5-0d1', 'workflows/wf_f6de7957-bbd'),
    ("SINCE = '2026-11-22T16:41:14'", "SINCE = '2026-11-22T17:10:08'"),
    ("    's12/stage/dev33.tar': ",
     "    'CORRECTION_01_CL436_STOP_REPORT_SSH_COLLISION.md': 'aa875d69fd688a7052e2b82078275312d42eb1037af8dc1cb68d0533688141a9',\n"
     "    's12/check/s35_gap_review_findings.py': 'bfbabf6db2ff9a2dc3361c48b56f682982c94e3b8108ca05b232afa404cd38b6',\n"
     "    's12/stage/dev33.tar': "),
]
for old, new in SWAP:
    if text.count(old) != 1:
        print('STOP: anchor', old[:70])
        sys.exit(1)
    text = text.replace(old, new)
compile(text, str(OUT), 'exec')
if OUT.exists() or DIFF.exists():
    print('STOP: output exists')
    sys.exit(1)
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
with open(str(DIFF), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(difflib.unified_diff(SRC.read_text(encoding='utf-8').splitlines(True), text.splitlines(True), SRC.name, OUT.name))
for p in (OUT, DIFF):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
