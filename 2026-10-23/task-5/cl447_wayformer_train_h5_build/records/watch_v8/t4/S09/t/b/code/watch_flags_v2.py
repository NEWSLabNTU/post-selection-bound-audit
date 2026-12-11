#!/usr/bin/env python3
"""Flags for remote/watch_v3g_v2.sh. Supersedes the awk filter of watch_v3g.sh, whose time comparison let every JSON
progress line through ('{' sorts after '2'). Same conditions, applied to events and to progress lines since v3g's start.
argv: <state .txt>; prints the flagged lines"""
import json
import re
import sys
SINCE = '2026-11-22T15:33'
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    line = line.rstrip('\r\n')
    if line.startswith('{'):
        try:
            d = json.loads(line)
        except ValueError:
            print('UNPARSED ' + line)
            continue
        if d.get('t', '') >= SINCE and d.get('status') != 'PASS':
            print(line)
    elif re.match(r'\d{4}-\d\d-\d\dT', line) and line >= SINCE:
        f = line.split()
        bad = re.search(r'external_kill|auto_retry|refuse|FAIL|STOP| False( |$)', line)
        if 'shell_end' in f:
            rest = f[f.index('shell_end') + 1:]
            bad = bad or rest[-1:] != ['0']
        if bad:
            print(line)

