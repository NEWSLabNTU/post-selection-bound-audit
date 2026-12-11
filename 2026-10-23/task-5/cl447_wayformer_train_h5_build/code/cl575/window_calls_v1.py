#!/usr/bin/env python3
"""CL447, ruling CL575 item 6: list every tool call of this session (main transcript and its subagents) that could have
run a named script between its creation and its rewrite.  No judgement beyond listing; the record states the reading.

The window is taken from the transcript, not typed in: the first Write of a path ending in <name> (its tool_use
timestamp) to the second Write of that path (its tool_result timestamp).  Listed:
  WRITE      every Write or Edit of that path, all times;
  IN_WINDOW  every tool call issued inside the window, with its tool name, source file and a short input;
  OVERLAP    every call issued before the window whose result arrived after the window opened;
  BACKGROUND every Bash call with run_in_background issued before the window closed (may still have been running);
  MENTION    every call (any time up to the window end) whose input contains <name>, with its full input text.
argv: <transcript .jsonl> <name>
last line: WINDOW <from> .. <to> calls=<n> mentions_in_window=<m> overlap=<o> background=<b>; exit 2 if fewer than two
Writes of the path are found
"""
import glob
import json
import os
import sys

sys.dont_write_bytecode = True
TRANSCRIPT, NAME = sys.argv[1:3]


def blocks(doc):
    c = (doc.get('message') or {}).get('content')
    if isinstance(c, str):
        return [{'type': 'text', 'text': c}]
    return [x for x in (c or []) if isinstance(x, dict)]


def load(path):
    out = []
    for line in open(path, encoding='utf-8'):
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


sources = [(os.path.basename(TRANSCRIPT), load(TRANSCRIPT))]
for p in sorted(glob.glob(os.path.join(glob.escape(TRANSCRIPT[:-len('.jsonl')]), 'subagents', '**', '*.jsonl'),
                          recursive=True)):
    sources.append((os.path.basename(p), load(p)))
calls, results = {}, {}
for src, docs in sources:
    for d in docs:
        ts = d.get('timestamp', '')
        for x in blocks(d):
            if x.get('type') == 'tool_use':
                prev = calls.get(x['id'])
                if prev is None or (not prev[0] and ts):
                    calls[x['id']] = (ts, src, x['name'], x.get('input') or {})
            elif x.get('type') == 'tool_result':
                rts = results.get(x.get('tool_use_id'))
                if rts is None or (not rts and ts):
                    results[x.get('tool_use_id')] = ts
order = sorted(calls.items(), key=lambda kv: kv[1][0])
writes = [(cid, v) for cid, v in order
          if v[2] in ('Write', 'Edit') and str(v[3].get('file_path', '')).replace('\\', '/').endswith(NAME)]
for cid, (ts, src, name, inp) in writes:
    print('WRITE %s result %s %s %s %s' % (ts, results.get(cid, 'NONE'), src, name, inp.get('file_path')))
w = [x for x in writes if x[1][2] == 'Write']
if len(w) < 2:
    print('fewer than two Writes of %s found' % NAME)
    sys.exit(2)
lo = w[0][1][0]
hi = results.get(w[1][0], '') or w[1][1][0]


def short(name, inp):
    if name in ('Bash', 'PowerShell'):
        s = inp.get('command', '')
    elif 'file_path' in inp:
        s = inp['file_path']
    else:
        s = json.dumps(inp, ensure_ascii=False)
    return s.replace('\n', ' \\n ')[:260]


n = m = o = b = 0
for cid, (ts, src, name, inp) in order:
    text = json.dumps(inp, ensure_ascii=False)
    if lo <= ts <= hi:
        n += 1
        hit = NAME in text
        m += hit
        print('IN_WINDOW %s result %s %s %s%s | %s' % (ts, results.get(cid, 'NONE'), src, name,
                                                     ' MENTIONS' if hit else '', short(name, inp)))
    elif ts and ts < lo and (results.get(cid) or '9') > lo:
        o += 1
        print('OVERLAP %s result %s %s %s | %s' % (ts, results.get(cid, 'NONE'), src, name, short(name, inp)))
    if name == 'Bash' and inp.get('run_in_background') and ts <= hi:
        b += 1
        print('BACKGROUND %s %s | %s' % (ts, src, short(name, inp)))
for cid, (ts, src, name, inp) in order:
    text = json.dumps(inp, ensure_ascii=False)
    if NAME in text and ts <= hi and name not in ('Write', 'Edit'):
        print('MENTION %s %s %s | %s' % (ts, src, name, text[:1500]))
print('WINDOW %s .. %s calls=%d mentions_in_window=%d overlap=%d background=%d' % (lo, hi, n, m, o, b))
