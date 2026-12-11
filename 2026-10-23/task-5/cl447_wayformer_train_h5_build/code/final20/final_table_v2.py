#!/usr/bin/env python3
"""CL447 final 20-batch report (ruling CL569 section 2): the per-batch table, totals against the registered numbers,
the failed attempts, the code versions and the space account, from saved local files only.

It does not count completion.  The completion count is the one line printed by receipt_inventory_v2.py in its single
run (records/cl556/receipt_inventory_v2_final.txt); this script only requires that line and prints it unchanged.
Receipts: the local copies under code/versions/runtime, then the final poll's tar, then the fetched 0020 tar (the same
three sources as receipt_inventory_v2.py).  Each PASS receipt must hash to its progress row.
Expected, written before the run (registered numbers: the CL447 dispatch constraint 1 and REPORT_CL447.md section 2):
  records 705,832 (AutoBot's 20 roots), A targets 705,826, anchors 69,149, class I in 0002 0003 0005 0008 0013 0019,
  per batch: records = AutoBot keys = A + class I, A and anchors equal to the config's batch entry,
  every space reading at or above the 4.00 TB floor, train + dev H5 under the 2.25 TB cap.
Any mismatch prints STOP and the last line is `FINAL_TABLE STOP`, exit 1; otherwise `FINAL_TABLE CHECKS_PASS`.
v2 (note 02 r2 part B; v1 kept, its first output records/final20/final_table_v1.out.md + .err.txt): v1 crashed with
TypeError at d['writer']['h5']['sha256'].  Diagnostic records/final20/diag_writer_h5_v1.txt: writer.h5 is null in
exactly the six class-I receipts (WRITE exit 1, accepted by write_accept).  That column and the file_list column are
display only (no comparison uses them); v2 prints '-' where the receipt holds no value.  Comparisons unchanged.
argv: <cl447 dir> <poll .b64> <local runtime dir> <fetched 0020 file> <its sha256> <inventory v2 output>
      <DEVIATION_TRAINING_ORDER_A.md> <supplement 14 report> <its line holding the dev 0.h5 bytes>
"""
import base64
import glob
import hashlib
import io
import json
import os
import re
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL, LOCAL, FETCHED, FETCHED_SHA, INV, DEV, S14, S14_LINE = sys.argv[1:10]
REG_RECORDS, REG_TARGETS, REG_ANCHORS = 705832, 705826, 69149
CLASS1 = {'0002', '0003', '0005', '0008', '0013', '0019'}
CAP, FLOOR = 2250000000000, 4000000000000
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


print('## inputs')
_, poll = tar_files(os.path.join(B, POLL))
fraw, fetched = tar_files(os.path.join(B, FETCHED))
print('POLL %s %s' % (POLL, sha(open(os.path.join(B, POLL), 'rb').read())))
print('FETCHED %s observed=%s expected=%s' % (FETCHED, sha(fraw), FETCHED_SHA))
if sha(fraw) != FETCHED_SHA:
    stop('fetched file is not the named one')
for p in (INV, DEV, S14):
    print('INPUT %s %s' % (p, sha(open(os.path.join(B, p), 'rb').read())))
progress = [json.loads(l) for l in poll['runtime/progress.jsonl'].decode().splitlines() if l.strip()]
ledger = [json.loads(l) for l in poll['runtime/space_ledger.jsonl'].decode().splitlines() if l.strip()]
print('PROGRESS rows=%d sha=%s' % (len(progress), sha(poll['runtime/progress.jsonl'])))
print('LEDGER rows=%d sha=%s' % (len(ledger), sha(poll['runtime/space_ledger.jsonl'])))
configs = {}
for p in sorted(glob.glob(os.path.join(glob.escape(os.path.join(B, 'deploy')), 'wf_config_v*.json'))):
    raw = open(p, 'rb').read()
    configs[sha(raw)] = (os.path.basename(p), json.loads(raw))

print('\n## completion (the one line of receipt_inventory_v2.py, unchanged)')
inv = open(os.path.join(B, INV), encoding='utf-8').read().splitlines()
want = ['COUNT progress_PASS=20 receipt_bound=20 items17=20 (of 20)', 'WITHOUT_ITEMS17 []', 'INVENTORY CHECKS_PASS']
for w in want:
    print('%s %s' % ('FOUND' if w in inv else 'MISSING', w))
    if w not in inv:
        stop('inventory line missing: ' + w)


def receipt(batch, attempt):
    rel = '%s/attempt-%d/BATCH_RECEIPT.json' % (batch, attempt)
    p = os.path.join(B, LOCAL, rel)
    if os.path.isfile(p):
        return open(p, 'rb').read(), 'local'
    if 'runtime/' + rel in poll:
        return poll['runtime/' + rel], 'poll'
    if 'runtime/' + rel in fetched:
        return fetched['runtime/' + rel], 'fetched'
    return None, 'none'


dl = open(os.path.join(B, DEV), encoding='utf-8').read().splitlines()
listed = set(re.findall(r'\b(00[0-2]\d)\b', [l for l in dl if 'class I' in l and '705,832' in l][0]))
print('\nDEVIATION class I listed %s; expected %s; %s' % (sorted(listed), sorted(CLASS1), 'OK' if listed == CLASS1 else 'STOP'))
if listed != CLASS1:
    stop('class I list differs')

rows, failed, versions, roots = [], [], [], {}
for r in progress:
    m = re.match(r'^train-s02-batch-(00\d\d)$', r['batch'])
    raw, src = receipt(r['batch'], r['attempt'])
    d = json.loads(raw) if raw else {}
    cname, cfg = configs.get(d.get('config_sha256'), ('?', {}))
    code = cfg.get('wf_code', {})

    def c(k):
        e = code.get(k, {})
        return '%s %s' % (os.path.basename(e.get('path', '?')), e.get('sha256', '?')[:8])
    versions.append('| %s | %d | %s | %s %s | %s | %s | %s | %s | %s | %s |' % (
        r['batch'].replace('train-s02-batch-', ''), r['attempt'], r['status'], cname, (d.get('config_sha256') or '?')[:8],
        c('wf_driver.py') + (' + wf_resume_xcheck.py' if d.get('resumed_from') else ''), c('wf_xcheck.py'),
        c('run_full_wayformer_h5.py'), c('verify_full_h5_wf.py'), c('wf_native.py'), src))
    if d.get('output_root'):
        roots[d['output_root']] = (r['batch'], r['attempt'], r['status'], d.get('h5_bytes'),
                                   (d.get('tree_state') or {}).get('actual_allocated_bytes'))
    if r['status'] != 'PASS' or not m:
        if r['status'] != 'PASS':
            failed.append((r, d, src))
        continue
    b = m.group(1)
    if not raw or sha(raw) != r.get('receipt_sha256'):
        stop('%s receipt not bound to its progress row (%s)' % (b, src))
        continue
    v = d['verification']
    H, A = v['H_vs_S']['H_count'], v['difference_report']['A_count']
    c1 = v['difference_report']['counts']['class_I']
    k = d['xcheck']['keys']
    anchors = d['writer']['expected']['anchor_count']
    entry = [e for e in cfg.get('batches', []) if e.get('batch_id') == r['batch']]
    entry = entry[0] if len(entry) == 1 else {}
    ok = (d['status'] == 'PASS' and H == k['autobot'] == k['wayformer'] and H == A + c1 and c1 == (1 if b in CLASS1 else 0)
          and A == entry.get('targets') and anchors == entry.get('anchors'))
    if not ok:
        stop('%s per-batch identity H=%s autobot=%s A=%s class_I=%s cfg_targets=%s anchors=%s cfg_anchors=%s' % (
            b, H, k['autobot'], A, c1, entry.get('targets'), anchors, entry.get('anchors')))
    rows.append(dict(b=b, att=r['attempt'], H=H, A=A, c1=c1, ab=k['autobot'], anchors=anchors, bytes=d['h5_bytes'],
                     sec=d['seconds'], cfg=cname, h5=(d['writer'].get('h5') or {}).get('sha256') or '-',
                     man=d['manifest_sha256'], fl=(d.get('file_sha256') or {}).get('file_list.pkl') or '-',
                     rec=sha(raw), t=r['t'], src=src))

print('\n## per batch (PASS attempt)')
print('| batch | attempt | PASS (243) | records | A targets | class I | AutoBot keys | anchors | 0.h5 bytes | seconds | config | 0.h5 SHA-256 | manifest SHA-256 | file_list SHA-256 | receipt SHA-256 |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for x in sorted(rows, key=lambda x: x['b']):
    print('| %s | %d | %s | %s | %s | %d | %s | %s | %s | %.1f | %s | %s | %s | %s | %s |' % (
        x['b'], x['att'], x['t'][5:16].replace('T', ' '), format(x['H'], ','), format(x['A'], ','), x['c1'],
        format(x['ab'], ','), format(x['anchors'], ','), format(x['bytes'], ','), x['sec'], x['cfg'],
        *[('`%s…`' % s[:16]) if s != '-' else '-' for s in (x['h5'], x['man'], x['fl'], x['rec'])]))
T = {k: sum(x[k] for x in rows) for k in ('H', 'A', 'c1', 'ab', 'anchors', 'bytes', 'sec')}
print('\n## totals')
print('BATCHES %d (distinct %d)' % (len(rows), len({x['b'] for x in rows})))
for name, got, exp in (('records', T['H'], REG_RECORDS), ('AutoBot keys', T['ab'], REG_RECORDS),
                       ('A targets', T['A'], REG_TARGETS), ('anchors', T['anchors'], REG_ANCHORS), ('class I', T['c1'], 6)):
    print('TOTAL %-12s %s expected %s %s' % (name, format(got, ','), format(exp, ','), 'OK' if got == exp else 'STOP'))
    if got != exp:
        stop('total ' + name)
if len(rows) != 20 or len({x['b'] for x in rows}) != 20:
    stop('not 20 distinct PASS batches')
print('TOTAL 0.h5 bytes %s; PASS-attempt seconds %.1f' % (format(T['bytes'], ','), T['sec']))

print('\n## attempts that did not pass')
print('| batch | attempt | progress failure | verification_status | 0.h5 bytes | allocated bytes | seconds | receipt from | output root reused by a PASS attempt |')
print('|---|---|---|---|---|---|---|---|---|')
pass_roots = {k for k, v in roots.items() if v[2] == 'PASS'}
for r, d, src in failed:
    print('| %s | %d | %s | %s | %s | %s | %s | %s | %s |' % (
        r['batch'].replace('train-s02-batch-', ''), r['attempt'], r.get('failure'), d.get('verification_status'),
        format(d['h5_bytes'], ',') if d.get('h5_bytes') is not None else '-',
        format((d.get('tree_state') or {}).get('actual_allocated_bytes'), ',') if (d.get('tree_state') or {}).get('actual_allocated_bytes') is not None else '-',
        d.get('seconds'), src, 'yes' if d.get('output_root') in pass_roots else 'no'))

print('\n## code versions per attempt (from the config each receipt names)')
print('| batch | attempt | status | config | driver | cross-model check | writer | verifier | native | receipt from |')
print('|---|---|---|---|---|---|---|---|---|---|')
print('\n'.join(versions))

print('\n## space (decimal bytes)')
reads = [e for e in ledger if e.get('event') == 'reading']
print('| time (243) | label | free on /mnt/disk1 | Wayformer committed (driver) |')
print('|---|---|---|---|')
for e in reads:
    print('| %s | %s | %s | %s |' % (e['t'], e.get('label'), format(e['free_bytes'], ','), format(e.get('wayformer_committed_bytes', 0), ',')))
gates = [e for e in ledger if e.get('event') == 'space_gate']
allfree = [e['free_bytes'] for e in ledger if 'free_bytes' in e]
print('SPACE_GATES %d all_ok=%s min_free_after_worst_case=%s (over %d gates holding it)' % (
    len(gates), all(g.get('ok') and g.get('floor_ok') and g.get('cap_ok') for g in gates),
    format(min(g['free_after_worst_case'] for g in gates if 'free_after_worst_case' in g), ','),
    sum('free_after_worst_case' in g for g in gates)))
print('MIN_FREE over %d ledger rows %s floor %s %s' % (len(allfree), format(min(allfree), ','), format(FLOOR, ','),
                                                       'OK' if min(allfree) >= FLOOR else 'STOP'))
if min(allfree) < FLOOR or not all(g.get('ok') for g in gates):
    stop('space floor or a space gate')
s14 = open(os.path.join(B, S14), encoding='utf-8').read().splitlines()[int(S14_LINE) - 1]
mdev = re.search(r'([\d,]+) B', s14)
dev = int(mdev.group(1).replace(',', '')) if mdev else None
print('DEV_H5 %s:%s -> %s bytes (on 241, built under supplement 14)' % (S14, S14_LINE, format(dev, ',') if dev else '?'))
print('| output root | batch | attempt | status | 0.h5 bytes | allocated bytes |')
print('|---|---|---|---|---|---|')
alloc = 0
for k, (b, a, s, hb, al) in sorted(roots.items()):
    alloc += al or 0
    print('| `%s` | %s | %d | %s | %s | %s |' % (k.split('/h5/')[-1], b, a, s, format(hb, ',') if hb else '-', format(al, ',') if al else '-'))
train_pass = T['bytes']
print('TRAIN_PASS_0H5 %s' % format(train_pass, ','))
print('ALL_ROOTS_ALLOCATED %s (distinct output roots, latest receipt each: gate, 20 PASS, failed products kept)' % format(alloc, ','))
for name, val in (('train PASS 0.h5 + dev 0.h5', train_pass + (dev or 0)), ('all roots allocated + dev 0.h5', alloc + (dev or 0))):
    print('CAP %-32s %s cap %s %s' % (name, format(val, ','), format(CAP, ','), 'OK' if dev and val <= CAP else 'STOP'))
    if not dev or val > CAP:
        stop('cap: ' + name)
print('\nFINAL_TABLE', 'STOP' if bad else 'CHECKS_PASS', 'stops=%d' % bad)
sys.exit(1 if bad else 0)
