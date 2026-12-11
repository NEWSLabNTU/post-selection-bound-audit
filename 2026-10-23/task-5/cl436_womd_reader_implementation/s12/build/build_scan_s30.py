"""CL436: the rule 12 scan for the correction, derived from s22. A new file and its diff; s22 is only read.

Changed: the window starts just before the last delivery's scan (2026-11-23 00:41:14 +08:00); the six records of the
audit workflow are scanned in place of the earlier agent's; the last delivered report joins the recomputed files.
"""
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC, OUT = S / 'check/s22_scan_commands.py', S / 'check/s30_scan_commands.py'
DIFF = S / 'records/D09_s22_vs_s30.diff'
text = SRC.read_text(encoding='utf-8')
RUN = 'subagents/workflows/wf_04a379b5-0d1'
SWAP = [
    ('for the ssh-collision stop report of CL436 supplement 12.', 'for correction 01 of the ssh-collision stop report.'),
    ('the window starts just before the last delivery (2026-11-22 23:30:38 +08:00);\nthe one subagent\'s record is scanned too;',
     'the window starts just before the last delivery\'s scan (2026-11-23 00:41:14 +08:00);\nthe six records of the audit workflow are scanned too;'),
    ("LOGS = [('main', SESSION), ('agent', SESSION.with_suffix('') / 'subagents/agent-a82eb101f445a0581.jsonl')]",
     "LOGS = [('main', SESSION)] + [('agent', p) for p in sorted((SESSION.with_suffix('') / '%s').glob('agent-*.jsonl'))]" % RUN),
    ("SINCE = '2026-11-22T15:30:38'", "SINCE = '2026-11-22T16:41:14'"),
    ("    's12/stage/dev33.tar': ",
     "    'STOP_REPORT_CL436_SUPPLEMENT_12_SSH_COLLISION.md': 'd4a05788bbe1537d2a0f51a19273370862f3064eed52036297b81a82806555cb',\n"
     "    's12/stage/dev33.tar': "),
]
for old, new in SWAP:
    if text.count(old) != 1:
        print('STOP: anchor', old[:70])
        sys.exit(1)
    text = text.replace(old, new)
if OUT.exists() or DIFF.exists():
    print('STOP: output exists')
    sys.exit(1)
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
with open(str(DIFF), 'x', encoding='utf-8', newline='\n') as f:
    f.writelines(difflib.unified_diff(SRC.read_text(encoding='utf-8').splitlines(True), text.splitlines(True), SRC.name, OUT.name))
for p in (OUT, DIFF):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
