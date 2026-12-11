#!/usr/bin/env python3
"""CL447: CL471's relay time per GiB, per batch, from CL471's local log, against the 0005 baseline.

Metric, as reported to the user on 11-21/22: median seconds per full 1 GiB chunk; more than 30% above 0005 is "slower".
Also, so that the link and the disk are not confused: mean, quartiles, median compressed size, and the rank correlation
between a chunk's seconds and its compressed bytes (a link-bound relay follows the compressed size).
Reads the log only.  Chunk lines are attributed to the last "start" line above them.
argv: <pipeline_local.log>
"""
import hashlib
import re
import statistics as st
import sys

import numpy as np

sys.dont_write_bytecode = True
GIB = 1 << 30
raw = open(sys.argv[1], 'rb').read()
batches, cur = [], None
for line in raw.decode('utf-8', 'replace').splitlines():
    m = re.match(r'^=== (\S+) start (\S+)', line)
    if m:
        cur = {'name': m.group(1), 'start': m.group(2), 'chunks': {}, 'n': None, 'end': None, 'fail': 0}
        batches.append(cur)
        continue
    if cur is None:
        continue
    m = re.match(r'^=== (\S+) verified (\S+)', line)
    if m and m.group(1) == cur['name']:
        cur['end'] = m.group(2)
    m = re.match(r'^chunk (\d+)/(\d+) ok raw=(\d+) c=(\d+) ([0-9.]+)s', line)
    if m:
        cur['n'] = int(m.group(2))
        cur['chunks'][int(m.group(1))] = (int(m.group(3)), int(m.group(4)), float(m.group(5)))
    elif re.match(r'^chunk .* FAILED', line):
        cur['fail'] += 1


def rank(x):
    x = np.asarray(x, float)
    return np.array([(x < v).sum() + ((x == v).sum() - 1) / 2 for v in x])


print('log_sha256 %s bytes %d' % (hashlib.sha256(raw).hexdigest(), len(raw)))
print('%-44s %-25s %7s %6s %6s %6s %6s %6s %8s %7s %5s %s' % ('batch', 'start', 'chunks', 'median', 'q25', 'q75', 'mean',
                                                          'c_MB', 'vs_0005', 'rho_c', 'fail', 'verified'))
base = None
for b in batches:
    full = [v for v in b['chunks'].values() if v[0] == GIB]
    if not full:
        continue
    s = [v[2] for v in full]
    med = st.median(s)
    if base is None and '-0005-' in b['name']:
        base = med
    rho = float(np.corrcoef(rank(s), rank([v[1] for v in full]))[0, 1]) if len(full) > 2 else float('nan')
    rel = '%+.1f%%' % ((med / base - 1) * 100) if base else '-'
    flag = ' SLOWER_THAN_30PCT' if base and med > 1.3 * base else ''
    print('%-44s %-25s %3d/%-3s %6.2f %6.2f %6.2f %6.2f %6.1f %8s %7.2f %5d %s%s'
          % (b['name'], b['start'], len(b['chunks']), b['n'], med, np.percentile(s, 25), np.percentile(s, 75),
             sum(s) / len(s), st.median([v[1] for v in full]) / 1e6, rel, rho, b['fail'], b['end'] or 'RUNNING', flag))
