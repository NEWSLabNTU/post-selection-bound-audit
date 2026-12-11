#!/usr/bin/env python3
"""CL447: the two relay cases of ruling 5e38e682 (RULING_CL447_LANES_AND_RELAY_WATCH.md, section 2).  Read-only.

  case 1  a batch whose PASS is more than 2 hours old has no "verified" line in the CL471 log
          age = 243's time in the watch's state file minus the PASS time in 243's progress.jsonl (one clock)
  case 2  a relay chunk line is not "ok" (also the pipeline's "GIVING UP at chunk" line)

The log began after the first batches had already been relayed: its first tick reports "done: N" before any start line.
Those N batches can never get a "verified" line in it.  They are printed as OUTSIDE_LOG at every poll and are not hits,
only while exactly N batches passed before that first tick and none of them has a start line; otherwise they are hits.

The relay's speed is not judged here.  Only the CL471 log is read, nothing else of that task.
argv: <state .txt> <state .b64> <pipeline_local.log>
prints INFO lines and "HIT <key>" lines (keys are stable from poll to poll); exit 0 read, 2 unreadable input
"""
import base64
import datetime as dt
import io
import json
import re
import sys
import tarfile

sys.dont_write_bytecode = True
LIMIT = dt.timedelta(hours=2)
BATCH = re.compile(r'^train-s02-batch-(00\d\d)$')
CHUNK_OK = re.compile(r'^chunk \d+/\d+ ok raw=\d+ c=\d+ [0-9.]+s$')


def when(text):
    text = re.sub(r'([+-]\d\d)(\d\d)$', r'\1:\2', text)
    return dt.datetime.fromisoformat(text)


def cases(log_text, progress, now):
    """(info lines, hit keys)"""
    lines = log_text.replace('\r', '').split('\n')[:-1]   # what follows the last newline is a line still being written
    started, verified = set(), {}
    first_tick = done_at_first = None
    hits, info = [], []
    for n, line in enumerate(lines, 1):
        m = re.match(r'^--- tick (\S+)$', line)
        if m and first_tick is None:
            first_tick = when(m.group(1))
        m = re.match(r'^passed batches: \d+; done: (\d+)$', line)
        if m and done_at_first is None and first_tick is not None and not started:
            done_at_first = int(m.group(1))
        m = re.match(r'^=== train-s02-batch-(00\d\d)-wayformer-full(?:-a\d+)? (start|verified) (\S+)$', line)
        if m and m.group(2) == 'start':
            started.add(m.group(1))
        elif m:
            verified[m.group(1)] = when(m.group(3))
        if (line.startswith('chunk') and not CHUNK_OK.match(line)) or line.startswith('GIVING UP at chunk'):
            hits.append('CHUNK_NOT_OK line=%d %s' % (n, line[:160]))
    passed = {}
    for row in progress:
        m = BATCH.match(row.get('batch', ''))
        if m and row.get('status') == 'PASS':
            passed[m.group(1)] = when(row['t'])
    missing = sorted(b for b in passed if b not in verified)
    before_log = sorted(b for b, t in passed.items() if first_tick is not None and t < first_tick)
    outside = set()
    if before_log and len(before_log) == done_at_first and not (set(before_log) & started) and not (set(before_log) & set(verified)):
        outside = set(before_log)
    for b in sorted(outside):
        info.append('OUTSIDE_LOG %s passed=%s first_tick=%s done_at_first=%d' % (b, passed[b].isoformat(), first_tick.isoformat(), done_at_first))
    for b in missing:
        if b in outside:
            continue
        age = now - passed[b]
        info.append('WAITING %s passed=%s age_min=%.0f started=%s' % (b, passed[b].isoformat(), age.total_seconds() / 60, b in started))
        if age > LIMIT:
            hits.append('NO_VERIFIED_AFTER_2H %s passed=%s' % (b, passed[b].isoformat()))
    info.append('SUMMARY now_243=%s passed=%d verified=%d outside_log=%d hits=%d'
                % (now.isoformat(), len(passed), len(set(passed) & set(verified)), len(outside), len(hits)))
    return info, hits


def main(argv):
    try:
        state = open(argv[1], encoding='utf-8', errors='replace').read().replace('\r', '')
        now = when(re.search(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00)$', state, re.M).group(1))
        blob = base64.b64decode(max(open(argv[2], 'rb').read().splitlines(), key=len), validate=True)
        with tarfile.open(fileobj=io.BytesIO(blob)) as t:
            progress = [json.loads(x) for x in t.extractfile('runtime/progress.jsonl').read().decode().splitlines() if x.strip()]
        log = open(argv[3], 'rb').read().decode('utf-8', 'replace')
        info, hits = cases(log, progress, now)
    except Exception as exc:
        print('ERROR %s: %s' % (type(exc).__name__, exc))
        return 2
    for line in info:
        print(line)
    for key in hits:
        print('HIT ' + key)
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
