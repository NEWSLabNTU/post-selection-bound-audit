#!/usr/bin/env python3
"""CL447 watch v7: what the workflow's agents actually did, from their own transcripts.

  A1 tools used: only Read, Grep, Glob and the structured-output tool
  A2 every path given to them is one the prompt listed (a directory is accepted only for a search inside code/watch_v7)
  A3 no path named like a protected one
Not checked: what a tool returned; the model's reasoning.
argv: <workflow transcript dir> <workflow script .js>
"""
import collections
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True
D, SCRIPT = sys.argv[1:3]
B, T5 = 'D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build', 'D:/Codex/2026-10-23/task-5'
src = open(SCRIPT, encoding='utf-8').read()
listed = {(B if m.group(1) == 'B' else T5) + m.group(2) for m in re.finditer(r'\$\{(B|T5)\}(/[A-Za-z0-9_./]+)', src)}
norm = lambda p: re.sub(r'^/([a-zA-Z])/', lambda m: m.group(1).upper() + ':/', p.replace('\\', '/')).rstrip('/')
tools, paths, bad = collections.Counter(), collections.Counter(), []
files = sorted(glob.glob(os.path.join(D, 'agent-*.jsonl')))
for f in files:
    seen = set()
    for line in open(f, encoding='utf-8'):
        try:
            c = (json.loads(line).get('message') or {}).get('content')
        except ValueError:
            continue
        for x in c if isinstance(c, list) else []:
            if not isinstance(x, dict) or x.get('type') != 'tool_use' or x['id'] in seen:
                continue
            seen.add(x['id'])
            tools[x['name']] += 1
            if x['name'] not in ('Read', 'Grep', 'Glob', 'StructuredOutput'):
                bad.append('tool ' + x['name'])
            if x['name'] == 'Read':
                given = norm(x['input'].get('file_path', ''))
            elif x['name'] in ('Grep', 'Glob'):
                given = norm(x['input'].get('path', '') or '(working directory)')
            else:
                continue
            paths[given] += 1
            if given not in listed and given != B + '/code/watch_v7':
                bad.append('%s outside the list: %s' % (x['name'], given))
            if re.search(r'confirm|seal|truth|womd|waymo', given, re.I):
                bad.append('protected name: ' + given)
print('agents=%d listed_paths=%d tools=%s' % (len(files), len(listed), dict(sorted(tools.items()))))
for p, n in sorted(paths.items()):
    print('  %3d %s' % (n, p))
for x in sorted(set(bad)):
    print('OUTSIDE', x)
print('AGENT_CHECK', 'STOP' if bad or not files else 'CHECKS_PASS')
sys.exit(1 if bad or not files else 0)
