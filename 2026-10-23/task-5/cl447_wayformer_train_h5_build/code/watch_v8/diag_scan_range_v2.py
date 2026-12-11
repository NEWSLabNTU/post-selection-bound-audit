#!/usr/bin/env python3
"""CL447, ruling CL551 section 4: how the delivery scan's "tool calls scanned: n, A .. B" was computed.  Raw values only.

scan_destructive_v9 lists the main session's calls first, then the subagents' transcripts in file-name order, and printed
the times of the first and the last LISTED call.  This repeats that listing for an earlier scan's scope and prints each
part's own earliest and latest time.  Reads only this session's transcript and its subagents'.

argv: <transcript .jsonl> <that scan's since, UTC> <the saved scan output> (its modification time is the scope's end)
"""
import collections
import datetime as dt
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True
TRANSCRIPT, SINCE, SAVED = sys.argv[1:4]
until = dt.datetime.fromtimestamp(os.path.getmtime(SAVED), dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.999Z')


def load(path):
    out = []
    for line in open(path, encoding='utf-8'):
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


def tool_uses(docs):
    for d in docs:
        c = (d.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else []:
            if isinstance(x, dict) and x.get('type') == 'tool_use':
                yield x['id'], d.get('timestamp', '')


docs = load(TRANSCRIPT)
start = max(i for i, d in enumerate(docs) if d.get('timestamp') and d['timestamp'] <= SINCE)
since = docs[start]['timestamp']
listed, parts, seen = collections.OrderedDict(), collections.OrderedDict(), set()


def add(name, rows):
    for cid, ts in rows:
        if cid in seen:
            continue
        seen.add(cid)
        if ts <= until:
            listed[cid] = ts
            parts.setdefault(name, []).append(ts)


add('main session', tool_uses(docs[start + 1:]))
pattern = os.path.join(glob.escape(TRANSCRIPT[:-len('.jsonl')]), 'subagents', '**', '*.jsonl')
for p in sorted(glob.glob(pattern, recursive=True)):
    add(os.path.basename(p), tool_uses([d for d in load(p) if d.get('timestamp', '') > since]))
times = list(listed.values())
print('scope since=%s until=%s (the saved scan file was written then)' % (since, until))
for name, ts in parts.items():
    print('PART %-32s calls=%3d earliest=%s latest=%s' % (name, len(ts), min(ts), max(ts)))
print('calls=%d' % len(times))
print('first listed .. last listed = %s .. %s' % (times[0], times[-1]))
print('earliest     .. latest      = %s .. %s' % (min(times), max(times)))
for line in open(SAVED, encoding='utf-8'):
    if re.match(r'^tool calls scanned: ', line):
        print('the saved scan said: %s' % line.rstrip('\n'))
