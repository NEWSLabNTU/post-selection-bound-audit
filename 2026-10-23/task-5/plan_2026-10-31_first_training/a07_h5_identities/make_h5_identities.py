# -*- coding: utf-8 -*-
"""A-07 conversion (ruling 2026-11-02 14:48). Dev (a) H5 ego coverage keys for the 7a tool's h5_identities input.
Run from plan_2026-10-31_first_training/a07_h5_identities:  python3 make_h5_identities.py
Input is fixed and SHA-checked; output is created exclusively and read back. Coverage marking only: it does not
define a scoring population and does not shrink the dev list."""
import csv, hashlib, json, os, re, sys
SRC = os.path.join('..', '..', 'cl82_dev_v1_evidence', 'R1_H5_IDENTITY_BY_SCENE.csv')
SRC_SHA = 'cdbcbcfe8ec610560c8f8937e86e333261a0c89e9781b11cd9da6f9ef552a2c6'
OUT = 'DEV_A_H5_IDENTITIES_v1.json'
EXPECT_TRUE, EXPECT_ROWS = 2132, 2915
INT_RE = re.compile(r'^[0-9]+$')
def stop(msg): sys.exit('STOP: ' + msg)
raw = open(SRC, 'rb').read()
if hashlib.sha256(raw).hexdigest() != SRC_SHA: stop('source SHA differs')
rows = list(csv.DictReader(raw.decode('utf-8').splitlines()))
if len(rows) != EXPECT_ROWS: stop('source has %d rows, expected %d' % (len(rows), EXPECT_ROWS))
selected = []
for i, r in enumerate(rows):
    h = r.get('H_in')
    if h == 'True':
        ts = r.get('actual_anchor_timestamp_us')
        rid = r.get('recording_id')
        if not isinstance(ts, str) or not INT_RE.match(ts): stop('row %d: actual_anchor_timestamp_us %r is not a decimal integer' % (i, ts))
        if not isinstance(rid, str) or rid == '': stop('row %d: recording_id missing' % i)
        selected.append([rid, int(ts)])
    elif h == 'False':
        continue
    else:
        stop('row %d: H_in %r is neither True nor False' % (i, h))
keys = [tuple(x) for x in selected]
if len(selected) != EXPECT_TRUE: stop('%d rows selected, expected %d' % (len(selected), EXPECT_TRUE))
if len(set(keys)) != len(keys): stop('duplicate keys among selected rows')
doc = {'identities': selected}
if os.path.exists(OUT): stop('%s already exists; not overwritten' % OUT)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    json.dump(doc, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')
# read back
back = json.loads(open(OUT, encoding='utf-8').read())
ids = back.get('identities')
if not isinstance(ids, list) or len(ids) != EXPECT_TRUE: stop('read-back count wrong')
if any(not (isinstance(x, list) and len(x) == 2 and type(x[0]) is str and type(x[1]) is int) for x in ids): stop('read-back item type wrong')
if [tuple(x) for x in ids] != keys: stop('read-back differs from the selected source subset (order or values)')
if len({tuple(x) for x in ids}) != EXPECT_TRUE: stop('read-back keys not unique')
# consumer-side view: the 7a tool builds {(r[0], int(r[1]))}
consumer = {(r[0], int(r[1])) for r in ids}
if consumer != set(keys): stop('consumer-side set differs')
out_sha = hashlib.sha256(open(OUT, 'rb').read()).hexdigest()
print(json.dumps({'source': SRC.replace('\\', '/'), 'source_sha256': SRC_SHA, 'rows': len(rows), 'selected_true': len(selected),
                  'false': sum(1 for r in rows if r['H_in'] == 'False'), 'output': OUT, 'output_sha256': out_sha,
                  'output_bytes': os.path.getsize(OUT), 'first': ids[0], 'last': ids[-1]}, ensure_ascii=False))
