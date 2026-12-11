"""CL715 s31 (local, read-only): summarise the destructive-command section of a scan_session.py output: number of calls, number
flagged, flag words by count, and every flagged call whose matched word is not a plain output redirection (rm, rmdir, mv, move,
Remove-Item, Move-Item, kill, Stop-Process, taskkill, Set-Content, Out-File, del), with its index, time, tool and the first 300
characters. Also lists the flagged calls from a given index on (the calls after the stage report's scan), truncated.
usage: python -E -s -B s31_scan_summary.py SCAN.txt FROM_INDEX
"""
import re
import sys
from collections import Counter

text = open(sys.argv[1], encoding='utf-8').read()
start = int(sys.argv[2])
sec = text.split('## destructive-command scan', 1)[1].split('## premise base list', 1)[0]
rows = [l for l in sec.splitlines() if re.match(r'^\d{3} ', l)]
flagged = []
words = Counter()
for l in rows:
    m = re.match(r'^(\d{3}) (\S+) (\S+) flags=\[(.*?)\] :: (.*)$', l)
    if not m:
        continue
    idx, ts, tool, fl, body = int(m.group(1)), m.group(2), m.group(3), m.group(4), m.group(5)
    fs = [f.strip().strip("'\"") for f in fl.split(',') if f.strip()]
    if fs:
        flagged.append((idx, ts, tool, fs, body))
        for f in fs:
            words[f.lower() if not f.startswith('>') else '>(redirect)'] += 1
print('calls', len(rows), 'flagged', len(flagged))
print('flag words', dict(words))
print('==== flagged calls whose flag is not a plain redirection')
for idx, ts, tool, fs, body in flagged:
    if any(not f.startswith('>') for f in fs):
        print('%03d %s %s %s :: %s' % (idx, ts, tool, fs, body[:300]))
print('==== flagged calls from index %d on (tool, flags, first 160 chars)' % start)
for idx, ts, tool, fs, body in flagged:
    if idx >= start:
        print('%03d %s %s %s :: %s' % (idx, ts, tool, fs, body[:160]))
