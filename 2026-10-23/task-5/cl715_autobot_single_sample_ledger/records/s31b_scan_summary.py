"""CL715 s31b (local, read-only). Replaces s31_scan_summary.py (kept with its output s31_scan_summary_run1.txt): s31 treated a flag
as a redirection only when it started with '>', but scan_session.py writes flags as 'cmd:<matched text>', 'write:<path>' and
'edit:<path>', so every flagged call was listed as non-redirection. Same purpose, corrected classification:
  redirection  = 'cmd:' followed by '>' (output redirection to a file);
  own write    = 'write:' or 'edit:' (Write/Edit tool calls, path printed);
  other        = any other 'cmd:' match (rm, rmdir, mv, move, Remove-Item, Move-Item, kill, Stop-Process, taskkill, Set-Content,
                 Out-File, del) -> printed in full (first 400 characters).
Prints counts per class, the paths of own writes grouped by top folder, and every 'other' call.
usage: python -E -s -B s31b_scan_summary.py SCAN.txt
"""
import re
import sys
from collections import Counter

text = open(sys.argv[1], encoding='utf-8').read()
sec = text.split('## destructive-command scan', 1)[1].split('## premise base list', 1)[0]
rows = [l for l in sec.splitlines() if re.match(r'^\d{3} ', l)]
cls = Counter()
write_dirs = Counter()
other = []
n_flagged = 0
for l in rows:
    m = re.match(r'^(\d{3}) (\S+) (\S+) flags=\[(.*?)\] :: (.*)$', l)
    if not m:
        continue
    idx, ts, tool, fl, body = m.groups()
    fs = re.findall(r"'([^']*)'", fl)
    if fs:
        n_flagged += 1
    for f in fs:
        if f.startswith('cmd:') and f[4:].lstrip().startswith('>'):
            cls['redirection'] += 1
        elif f.startswith('write:') or f.startswith('edit:'):
            cls['own_write'] += 1
            p = f.split(':', 1)[1].replace('\\\\', '\\').lower()
            key = 'memory' if '\\.claude\\' in p else ('cl715 task dir' if 'cl715_autobot_single_sample_ledger' in p else p)
            write_dirs[key] += 1
        else:
            cls['other'] += 1
            other.append('%s %s %s %s :: %s' % (idx, ts, tool, f, body[:400]))
print('calls', len(rows), 'flagged calls', n_flagged)
print('flags by class', dict(cls))
print('own writes by place', dict(write_dirs))
print('==== other flags (not a redirection, not an own Write/Edit)')
for o in other:
    print(o)
print('=== end')
