#!/usr/bin/env python3
"""CL447 supplement 14: fill the report body; every filled value comes from its file.  Refuses to overwrite.
Markers: {{sha:path}} {{j:path:dot.path}} {{table:sha list}} {{file:path}} {{shalist}}.  argv: <cl447 dir> <body> <out>"""
import glob
import hashlib
import json
import os
import re
import sys

sys.dont_write_bytecode = True
B, BODY, OUT = sys.argv[1:4]
path = lambda p: os.path.join(B, p)


def sha(p):
    h = hashlib.sha256()
    with open(path(p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def show(v):
    if isinstance(v, bool):
        return '有' if v else '无'
    if isinstance(v, int):
        return format(v, ',')
    if isinstance(v, list):
        return '、'.join(map(str, v))
    if isinstance(v, dict):
        return '，'.join('%s 行 %s 组' % (k, format(n, ',')) for k, n in sorted(v.items(), key=lambda x: int(x[0])))
    return str(v)


def fill(m):
    kind, _, arg = m.group(1).partition(':')
    if kind == 'sha':
        return sha(arg)
    if kind == 'j':
        p, dotted = arg.split(':', 1)
        v = json.load(open(path(p), encoding='utf-8'))
        for k in dotted.split('.'):
            v = v[k]
        return show(v)
    if kind == 'table':
        rows = [l.split(None, 1) for l in open(path(arg), encoding='utf-8').read().splitlines()]
        return '\n'.join('| `%s` | `%s` |' % (n.lstrip('*'), h) for h, n in rows)
    if kind == 'file':
        return open(path(arg), encoding='utf-8').read().rstrip('\n')
    if kind == 'shalist':
        files = []
        for pattern in ('code/s14/*', 'remote/s14_*', 'remote/watch_v3g_v3.sh', 'evidence/s14/*.tar.gz',
                        'evidence/s14/real/records/host.json', 'evidence/s14/real/real/*.json',
                        'evidence/s14/real/selfcheck/*.json', 'evidence/s14/real/real/run/acceptance/*',
                        'evidence/s14/real/real/run/ties/*', 'records/s14/deploy_record.json',
                        'records/s14/access_log_entry.json', 'records/s14/delivery_check.json',
                        'records/s14/probe_listing_before.tsv'):
            files += sorted(x for x in glob.glob(path(pattern)) if os.path.isfile(x))
        rels = [os.path.relpath(x, B).replace(os.sep, '/') for x in files]
        return '| 文件 | SHA-256 |\n|---|---|\n' + '\n'.join('| `%s` | `%s` |' % (r, sha(r)) for r in rels)
    raise ValueError('unknown marker ' + m.group(0))


body = open(BODY, encoding='utf-8').read()
out = re.sub(r'\{\{((?:sha|j|table|file):[^{}\n]+|shalist)\}\}', fill, body)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(out)
print('REPORT', hashlib.sha256(out.encode('utf-8')).hexdigest())
