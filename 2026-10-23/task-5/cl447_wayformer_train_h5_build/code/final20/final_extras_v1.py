#!/usr/bin/env python3
"""CL447 final 20-batch report, two items final_table_v2.py does not cover (saved local files only):

  E1  the differences from AutoBot's build, per PASS receipt: writer.config_diff_vs_autobot equals exactly the four
      entries of REPORT_CL447.md section 6 items 1-4 (max_num_agents 15->32, max_num_roads 256->384,
      max_points_per_lane 20->30, model_name autobot->wayformer); every XCHECK shape difference is marked
      model_determined (observed keys printed).
  E2  the space account with the failed products kept on 243, which their receipts do not size: 0011 attempts 1 and 2
      from the saved listing raw/r26_phase.txt (243, 11-22 14:32); 0001 attempt 1 from its receipt's writer.h5 SHA,
      which must equal attempt 2's (same bytes, so attempt 2's h5_bytes).  Sum with the 20 PASS 0.h5, the gate 0.h5
      and the dev 0.h5 (supplement 14 report) against the 2.25 TB cap.  0.h5 files only; the side files of each root
      (file_list, provenance, logs; tens of MB) are not in these sums.
Expected, written before the run: E1 equal in 20 of 20, model_determined everywhere; E2 under the cap.
Any mismatch prints STOP; last line `FINAL_EXTRAS CHECKS_PASS` or `FINAL_EXTRAS STOP`, exit 1.
argv: <cl447 dir> <poll .b64> <local runtime dir> <fetched 0020 file> <its sha256> <r26 listing>
      <supplement 14 report> <its line holding the dev 0.h5 bytes>
"""
import base64
import hashlib
import io
import json
import os
import re
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL, LOCAL, FETCHED, FETCHED_SHA, R26, S14, S14_LINE = sys.argv[1:9]
CAP = 2250000000000
WANT_DIFF = {'max_num_agents': [15, 32], 'max_num_roads': [256, 384], 'max_points_per_lane': [20, 30],
             'method': [{'model_name': 'autobot'}, {'model_name': 'wayformer'}]}
bad = 0


def stop(msg):
    global bad
    bad += 1
    print('STOP %s' % msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tar_files(path):
    raw = open(path, 'rb').read()
    blob = base64.b64decode(max(raw.splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        return raw, {x.name: t.extractfile(x).read() for x in t if x.isfile()}


_, poll = tar_files(os.path.join(B, POLL))
fraw, fetched = tar_files(os.path.join(B, FETCHED))
print('FETCHED observed=%s expected=%s' % (sha(fraw), FETCHED_SHA))
if sha(fraw) != FETCHED_SHA:
    stop('fetched file is not the named one')
for p in (POLL, R26, S14):
    print('INPUT %s %s' % (p, sha(open(os.path.join(B, p), 'rb').read())))
progress = [json.loads(l) for l in poll['runtime/progress.jsonl'].decode().splitlines() if l.strip()]


def receipt(batch, attempt):
    rel = '%s/attempt-%d/BATCH_RECEIPT.json' % (batch, attempt)
    p = os.path.join(B, LOCAL, rel)
    if os.path.isfile(p):
        return open(p, 'rb').read()
    return poll.get('runtime/' + rel) or fetched.get('runtime/' + rel)


print('\n## E1 differences from AutoBot per PASS receipt')
recs, n_eq, shape_keys = {}, 0, set()
for r in progress:
    raw = receipt(r['batch'], r['attempt'])
    d = json.loads(raw) if raw else {}
    recs[(r['batch'], r['attempt'])] = d
    if r['status'] != 'PASS' or not r['batch'].startswith('train-'):
        continue
    if not raw or sha(raw) != r.get('receipt_sha256'):
        stop('%s a%d receipt not bound to progress' % (r['batch'], r['attempt']))
        continue
    diff = d['writer'].get('config_diff_vs_autobot')
    sd = d['xcheck']['records'].get('shape_differences') or {}
    md = all(e.get('model_determined') is True for v in sd.values() for e in (v if isinstance(v, list) else [v]))
    shape_keys |= set(sd)
    eq = diff == WANT_DIFF
    n_eq += eq
    print('%s a%d config_diff_equal=%s shape_diff_keys=%d all_model_determined=%s' % (
        r['batch'][-4:], r['attempt'], eq, len(sd), md))
    if not eq or not md:
        stop('%s differences from AutoBot: diff=%s model_determined=%s' % (r['batch'][-4:], json.dumps(diff), md))
print('CONFIG_DIFF equal in %d of 20' % n_eq)
print('SHAPE_DIFF_KEYS (union over 20) %s' % sorted(shape_keys))
if n_eq != 20:
    stop('config diff not equal in all 20')

print('\n## E2 space with the failed products')
txt = open(os.path.join(B, R26), encoding='utf-8', errors='replace').read().replace('\r', '').split('\n')
sizes, cur = {}, None
for line in txt:
    m = re.match(r'^## (\S+)$', line)
    if m:
        cur = m.group(1)
    m = re.match(r'^\S+\s+\d+\s+\S+\s+\S+\s+(\d+)\s+\S+\s+0\.h5$', line)
    if m and cur:
        sizes[cur] = int(m.group(1))
f11 = {k: sizes.get(k) for k in ('train-s02-batch-0011-wayformer-full', 'train-s02-batch-0011-wayformer-full-a2')}
print('LISTING r26 0.h5 %s' % f11)
a1, a2 = recs.get(('train-s02-batch-0001', 1), {}), recs.get(('train-s02-batch-0001', 2), {})
s1 = ((a1.get('writer') or {}).get('h5') or {}).get('sha256')
s2 = ((a2.get('writer') or {}).get('h5') or {}).get('sha256')
print('0001 a1 writer.h5.sha256=%s a2=%s a2 h5_bytes=%s' % (s1, s2, a2.get('h5_bytes')))
if not s1 or s1 != s2 or None in f11.values():
    stop('a failed product size is not established')
f01 = a2.get('h5_bytes') if s1 and s1 == s2 else 0
gate = [d for (b, a), d in recs.items() if b.startswith('gate-') and d.get('status') == 'PASS']
gate_b = gate[0]['h5_bytes'] if len(gate) == 1 else None
train = sum(d['h5_bytes'] for (b, a), d in recs.items() if b.startswith('train-') and d.get('status') == 'PASS')
failed = f01 + sum(v or 0 for v in f11.values())
s14 = open(os.path.join(B, S14), encoding='utf-8').read().splitlines()[int(S14_LINE) - 1]
dev = int(re.search(r'([\d,]+) B', s14).group(1).replace(',', ''))
print('TRAIN_PASS_0H5 %s' % format(train, ','))
print('GATE_0H5 %s' % format(gate_b or 0, ','))
print('FAILED_0H5 %s (0001 a1 %s; 0011 a1 %s; 0011 a2 %s)' % (
    format(failed, ','), format(f01, ','), format(f11['train-s02-batch-0011-wayformer-full'] or 0, ','),
    format(f11['train-s02-batch-0011-wayformer-full-a2'] or 0, ',')))
print('DEV_0H5 %s (%s:%s)' % (format(dev, ','), S14, S14_LINE))
tot = train + (gate_b or 0) + failed + dev
print('CAP train PASS + gate + failed + dev = %s cap %s %s' % (format(tot, ','), format(CAP, ','), 'OK' if tot <= CAP else 'STOP'))
if tot > CAP or gate_b is None:
    stop('cap or gate size')
print('\nFINAL_EXTRAS', 'STOP' if bad else 'CHECKS_PASS', 'stops=%d' % bad)
sys.exit(1 if bad else 0)
