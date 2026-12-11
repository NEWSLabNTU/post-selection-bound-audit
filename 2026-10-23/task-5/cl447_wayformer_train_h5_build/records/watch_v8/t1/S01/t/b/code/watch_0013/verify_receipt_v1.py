#!/usr/bin/env python3
"""CL447: check one fetched batch PASS receipt before it is relayed to the user (reads the receipt and local records only).

  R1 receipt SHA = the driver's progress line; status PASS; built under the local v5g config
  R2 exit codes: EXPECT, VERIFY, XCHECK 0; WRITE 0, or 1 only in a batch the deviation record lists for class I, and then
     through the unchanged write_accept rule with every one of its checks true
  R3 counts: H = S = A + class I; no missing / extra / duplicate / class II / reverse / unclassified
  R4 provenance and census: one line per record, slot checks, all scenes read through the guard
  R5 cross-check against AutoBot's same batch: keys, order, training-order keys, provenance pairs, values
  R6 product acceptance, two snapshots, space gate
Not checked here: the bytes of the H5 on 243 (its SHA is in the manifest bound by manifest_sha256, which is not fetched).
argv: <receipt> <progress.jsonl> <config v5g> <DEVIATION_TRAINING_ORDER_A.md> <space_ledger.jsonl>
"""
import hashlib
import json
import re
import sys

sys.dont_write_bytecode = True
rp, pp, cp, devp, sp = sys.argv[1:6]
raw = open(rp, 'rb').read()
d = json.loads(raw)
sha = hashlib.sha256(raw).hexdigest()
bad = total = 0


def check(name, ok, info=''):
    global bad, total
    total += 1
    bad += not ok
    print('%-44s %s %s' % (name, 'OK' if ok else 'STOP', info))


prog = [json.loads(l) for l in open(pp, encoding='utf-8') if l.strip()]
mine = [p for p in prog if p['batch'] == d['batch_id'] and p.get('attempt') == d['attempt']]
check('R1 progress line', len(mine) == 1 and mine[0]['status'] == 'PASS' and mine[0]['receipt_sha256'] == sha, sha)
check('R1 status', d['status'] == d['verification_status'] == 'PASS')
check('R1 config', d['config_sha256'] == hashlib.sha256(open(cp, 'rb').read()).hexdigest(), d['config_sha256'][:8])
line = [l for l in open(devp, encoding='utf-8').read().splitlines() if 'class I' in l and '705,832' in l][0]
listed = re.findall(r'\b(00[0-2]\d)\b', line)
class1 = 1 if d['batch_id'][-4:] in listed else 0
rc = {k: v['returncode'] for k, v in d['runs'].items()}
steps = {s.get('step'): s for s in d['steps']}
check('R2 EXPECT, VERIFY, XCHECK exit codes', rc['EXPECT'] == rc['VERIFY'] == rc['XCHECK'] == 0, rc)
if rc['WRITE'] == 0:
    check('R2 WRITE exit 0', class1 == 0)
else:
    a = steps.get('write_accept', {})
    checks = a.get('result', {}).get('checks', {})
    check('R2 WRITE exit 1 by write_accept', rc['WRITE'] == 1 and class1 == 1 and a.get('ok') is True
          and bool(checks) and all(v is True for v in checks.values()), '%d checks; listed %s' % (len(checks), listed))
v = d['verification']
h, dr = v['H_vs_S'], v['difference_report']
c = dr['counts']
check('R3 H = S = A + class I', h['H_count'] == v['S_count'] == dr['A_count'] + class1,
      'H=%d S=%d A=%d class_I=%d' % (h['H_count'], v['S_count'], dr['A_count'], c['class_I']))
check('R3 class counts', c['class_I'] == class1 and c['class_II'] == c['reverse'] == c['unclassified'] == 0 and dr['passed'] is True)
check('R3 H against S', h['checker_status'] == 'PASS'
      and h['missing'] == h['extra'] == h['duplicates'] == h['unmapped'] == 0 and not v['membership_mismatches'])
p, n, w = d['writer']['provenance'], h['H_count'], d['writer']
check('R4 provenance', p['status'] == 'PASS' and p['provenance_lines'] == p['h5_groups'] == p['file_list_entries']
      == p['slot0_equals_center'] == p['pair_matches_h5'] == p['padding_consistent'] == n)
check('R4 guarded scene reads', w['scene_reads_verified'] == w['expected']['anchor_count'], w['scene_reads_verified'])
cs = d['verify']['census']
check('R4 census', cs['ok'] is True and cs['records'] == cs['collated'] == n and cs['collate_errors'] == cs['duplicate_pairs'] == 0)
x = d['xcheck']
k = x['keys']
check('R5 keys', x['ok'] is True and k['equal'] and k['same_order'] and k['trainorder_equal_autobot']
      and k['wayformer'] == k['autobot'] == k['autobot_trainorder'] == n, n)
check('R5 provenance pairs', x['provenance']['pair_differences'] == 0 and x['provenance']['common_groups'] == n)
r = x['records']
check('R5 values', r['compared_groups'] == n and not r['value_differ_keys'] and not r['non_model_shape_keys'])
check('R6 product acceptance', steps['product_checks']['ok'] is True)
check('R6 two snapshots', steps['two_snapshots']['ok'] is True)
led = [json.loads(l) for l in open(sp, encoding='utf-8') if l.strip()]
g = [e for e in led if e.get('batch_id') == d['batch_id']][-1]
check('R6 space gate', g['ok'] and g['floor_ok'] and g['cap_ok'])
print('BATCH %s attempt=%d records=%d targets_A=%d h5_bytes=%d seconds=%.1f' % (
    d['batch_id'], d['attempt'], n, dr['A_count'], d['h5_bytes'], d['seconds']))
print('RECEIPT_CHECK', 'STOP' if bad else 'CHECKS_PASS', 'checks=%d' % total)
sys.exit(1 if bad else 0)
