#!/usr/bin/env python3
"""CL447, ruling CL569 (b): verify_receipt_v1.py for 0006 attempt 2, which resumed XCHECK only (reads local files only).

v3.  PRE item 4 and the construction of `steps` were changed after the reviewer read the step names of both receipts
(CL569 (b)): attempt 2's `carried_steps` is attempt 1's whole step list (13 steps, ending in the failed shell_XCHECK,
exit_proof_XCHECK and xcheck), and attempt 2's own steps rerun those three and add two_snapshots.  v2 assumed carried held
no XCHECK step and shared no name with attempt 2's own steps, so its PRE would have printed STOP.  v2 was never run;
v1 and v2 are kept unchanged.  The 17 items below are unchanged from v2 (and from verify_receipt_v1).

Why a separate script: attempt 2's receipt holds runs.XCHECK alone; WRITE, EXPECT, VERIFY and the product checks ran in
attempt 1 (FAILED at XCHECK, wall timeout) and attempt 2 carries attempt 1's steps as `carried_steps`.  verify_receipt_v1
would stop on the missing exit codes, not on the batch.
First a precondition block (PRE, not counted): attempt 2 names attempt 1's exact bytes in `resumed_from`; attempt 1
failed only at XCHECK under the config given for it; attempt 2's carried steps equal attempt 1's whole step list; the
names shared by carried and attempt 2's own steps are exactly shell_XCHECK, exit_proof_XCHECK and xcheck; product_checks
is in carried and not in attempt 2's own steps; its verification, writer and verify blocks equal attempt 1's; every
resume precondition is true.  Any PRE line STOP: `RESUME_CHAIN STOP`, exit 1, the 17 items are not run.
Then the same 17 items as verify_receipt_v1, on attempt 2, with two sources changed: the WRITE, EXPECT and VERIFY exit
codes come from attempt 1 (XCHECK from attempt 2); the steps are carried without its three XCHECK steps, plus attempt
2's own steps (written out, not left to a dict merge in which the later entry replaces the earlier).
Expected (written before the run): `RESUME_CHAIN OK` and `RECEIPT_CHECK CHECKS_PASS checks=17`.
The text below is verify_receipt_v1's:

  R1 receipt SHA = the driver's progress line; status PASS; built under the local v5g config
  R2 exit codes: EXPECT, VERIFY, XCHECK 0; WRITE 0, or 1 only in a batch the deviation record lists for class I, and then
     through the unchanged write_accept rule with every one of its checks true
  R3 counts: H = S = A + class I; no missing / extra / duplicate / class II / reverse / unclassified
  R4 provenance and census: one line per record, slot checks, all scenes read through the guard
  R5 cross-check against AutoBot's same batch: keys, order, training-order keys, provenance pairs, values
  R6 product acceptance, two snapshots, space gate
Not checked here: the bytes of the H5 on 243 (its SHA is in the manifest bound by manifest_sha256, which is not fetched).
argv: <receipt> <progress.jsonl> <config v5g> <DEVIATION_TRAINING_ORDER_A.md> <space_ledger.jsonl>
This script's argv: <attempt-2 receipt> <attempt-1 receipt> <progress.jsonl> <attempt-2 config> <attempt-1 config>
                    <DEVIATION_TRAINING_ORDER_A.md> <space_ledger.jsonl>
"""
import hashlib
import json
import re
import sys

sys.dont_write_bytecode = True
rp, r1p, pp, cp, c1p, devp, sp = sys.argv[1:8]
raw = open(rp, 'rb').read()
d = json.loads(raw)
sha = hashlib.sha256(raw).hexdigest()
raw1 = open(r1p, 'rb').read()
d1 = json.loads(raw1)
sha1 = hashlib.sha256(raw1).hexdigest()
bad = total = pre_bad = 0
XC3 = {'shell_XCHECK', 'exit_proof_XCHECK', 'xcheck'}


def pre(name, ok, info=''):
    global pre_bad
    pre_bad += not ok
    print('%-44s %s %s' % (name, 'OK' if ok else 'STOP', info))


rc1 = {k: v['returncode'] for k, v in d1['runs'].items()}
carried = d.get('carried_steps') if isinstance(d.get('carried_steps'), list) else []
names = [s.get('step') for s in carried]
own = [s.get('step') for s in d['steps']]
rf = d.get('resumed_from') if isinstance(d.get('resumed_from'), dict) else {}
rp_ = d.get('resume_preconditions') if isinstance(d.get('resume_preconditions'), dict) else {}
pre('PRE attempt 2 resumes this attempt 1', d['batch_id'] == d1['batch_id'] == 'train-s02-batch-0006' and d['attempt'] == 2
    and d1['attempt'] == 1 and rf.get('sha256') == sha1, sha1)
pre('PRE attempt 1 failed only at XCHECK', d1['status'] == 'FAILED' and rc1.get('WRITE') in (0, 1)
    and rc1.get('EXPECT') == rc1.get('VERIFY') == 0 and rc1.get('XCHECK') not in (0, None)
    and set(d['runs']) == {'XCHECK'}, rc1)
pre('PRE attempt 1 config', d1['config_sha256'] == hashlib.sha256(open(c1p, 'rb').read()).hexdigest(), d1['config_sha256'][:8])
pre('PRE carried = attempt 1, preconditions true', bool(carried) and carried == d1['steps']
    and set(names) & set(own) == XC3
    and 'product_checks' in names and 'product_checks' not in own
    and all(d[k] == d1[k] for k in ('verification', 'writer', 'verify'))
    and bool(rp_) and all(v is True for v in rp_.values()),
    'carried=%d own=%d shared_names=%s preconditions=%d carried_names=%s own_names=%s' % (
        len(carried), len(own), sorted(set(names) & set(own)), len(rp_), names, own))
if pre_bad:
    print('RESUME_CHAIN STOP')
    sys.exit(1)
print('RESUME_CHAIN OK')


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
rc = dict(rc1)
rc['XCHECK'] = d['runs']['XCHECK']['returncode']
merged = [s for s in carried if s.get('step') not in XC3] + d['steps']
steps = {s.get('step'): s for s in merged}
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
print('NOTE seconds above are attempt 2 alone (XCHECK resume); attempt 1 seconds=%s' % d1.get('seconds'))
print('RECEIPT_CHECK', 'STOP' if bad else 'CHECKS_PASS', 'checks=%d' % total)
sys.exit(1 if bad else 0)
