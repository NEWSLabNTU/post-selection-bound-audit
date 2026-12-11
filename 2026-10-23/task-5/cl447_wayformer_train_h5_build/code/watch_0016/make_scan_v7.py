#!/usr/bin/env python3
"""CL447: destructive-command scan v7 from v6 (kept), written before it runs.

Why changed: discipline v3 (rule 12 unchanged) is now in force; code/watch_0016 and the SHA list of the watch v7 delivery
are added; the start may be given as "since:<UTC time>", because calls made between the previous final scan and its chat
message would fall outside a scope that starts at that message.  The patterns and the exit rules are unchanged.
argv: <v6> <v7 out>
"""
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()


def put(old, new, times=1):
    global s
    if s.count(old) != times:
        sys.exit('count differs: ' + old[:70])
    s = s.replace(old, new)


put('CL447 discipline v2, rule 12: scan', 'CL447 discipline v3, rule 12: scan')
put('scan (discipline v2, rule 12)', 'scan (discipline v3, rule 12)')
put("    if d.get('type') == 'assistant' and any(",
    "    if MARKER.startswith('since:'):\n"
    "        if d.get('timestamp') and d['timestamp'] <= MARKER[6:]:\n"
    "            start = i\n"
    "    elif d.get('type') == 'assistant' and any(")
put('(message containing %r, %s)', '(start given as %r, first record used %s)')
put("'code/watch_v7'):", "'code/watch_v7', 'code/watch_0016'):")
put("'SHA256SUMS_WATCH_V6_STOP_20261122_2132.txt'):  #",
    "'SHA256SUMS_WATCH_V6_STOP_20261122_2132.txt', 'SHA256SUMS_WATCH_V7_20261122.txt'):  #")
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', dst)
