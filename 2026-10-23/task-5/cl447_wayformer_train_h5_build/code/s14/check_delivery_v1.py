#!/usr/bin/env python3
"""CL447 supplement 14: local check of the fetched outputs before they are reported (no data, no truth).

  D1 deployed file list on 241 = the local deploy record; the FROZEN checks before and after each stage all OK
  D2 stage states and exit codes; the order access entry < self-check < build
  D3 one product identity: receipt = product SHA list = acceptance inputs = tie summary; list re-check all OK
  D4 the stored per-row outputs re-counted: coverage, exempted rows, key differences, tie list (against its summary)
  D5 the exempted-record checks are the same columns and the same keys as CL133's a3_783.csv
  D6 access log: earlier bytes unchanged, the entry present exactly once
  D7 probe listing re-hashed; its two 0.h5 equal the supplement 13 records
Not re-done here: reading any H5, scene or provenance file.
argv: <cl447 dir> <task-5 dir> <out .json> <listing out .tsv>
"""
import base64
import csv
import gzip
import hashlib
import json
import os
import re
import sys
from datetime import datetime

sys.dont_write_bytecode = True
B, T5, OUT, LISTING = sys.argv[1:5]
E = os.path.join(B, 'evidence/s14/real')
res, bad = {}, []
rd = lambda *p: open(os.path.join(*p), 'rb').read()
sha = lambda b: hashlib.sha256(b).hexdigest()
js = lambda *p: json.loads(rd(*p))
txt = lambda *p: rd(*p).decode('utf-8').strip()


def need(name, ok, info=None):
    res[name] = {'ok': bool(ok), 'info': info}
    if not ok:
        bad.append(name)


rec = js(B, 'records/s14/deploy_record.json')
listed = {}
for line in txt(E, 'code/FROZEN').splitlines():
    h, n = line.split(None, 1)
    listed[n[3:] if n.startswith('../') else 'code/' + n] = h
need('D1 deployed list = record', listed == {k: v for k, v in rec['files'].items() if k != 'code/FROZEN'}
     and sha(rd(E, 'code/FROZEN')) == rec['files']['code/FROZEN'], len(listed))
for p in ('real/run/frozen_before.txt', 'real/run/frozen_after.txt', 'selfcheck/run/frozen_before.txt',
          'selfcheck/run/frozen_after.txt'):
    lines = txt(E, p).splitlines()
    need('D1 ' + p, len(lines) == len(listed) and all(x.endswith(': OK') for x in lines), len(lines))

for stage, codes in (('real', ('inputs', 'build', 'accept', 'ties')), ('selfcheck', ('accept', 'ties'))):
    need('D2 %s state' % stage, txt(E, stage, 'run/state') == 'PASS')
    for c in codes:
        need('D2 %s %s rc' % (stage, c), txt(E, stage, 'run/%s.rc' % c) == '0')
entry = js(B, 'records/s14/access_log_entry.json')
t = [datetime.fromisoformat(x) for x in (entry['time'], txt(E, 'selfcheck/run/start'), txt(E, 'selfcheck/run/finished'),
                                         txt(E, 'real/run/start'), txt(E, 'real/run/build_start'))]
need('D2 order', all(a <= b for a, b in zip(t, t[1:])), [x.isoformat() for x in t])

P = 'real/h5/dev-v1-wayformer-full'
built, acc, ties = js(E, P, 'build_receipt.json'), js(E, 'real/run/acceptance/acceptance.json'), js(E, 'real/run/ties/summary.json')
prod = {n.lstrip('*'): h for h, n in (l.split(None, 1) for l in txt(E, 'real/run/product.sha256').splitlines())}
need('D3 H5', built['h5']['sha256'] == prod['0.h5'] == acc['inputs']['new_h5'] == ties['h5_sha256_per_receipt'], prod['0.h5'])
need('D3 provenance', built['provenance_jsonl']['sha256'] == prod['provenance.jsonl'] == acc['inputs']['new_provenance'])
need('D3 file_list', built['file_list']['sha256'] == prod['file_list.pkl'] == acc['inputs']['new_file_list'])
need('D3 native.log', built['native_log']['sha256'] == prod['native.log'])
for n in ('build_receipt.json', 'writer_identity.json'):
    need('D3 ' + n, sha(rd(E, P, n)) == prod[n])
lines = txt(E, 'real/run/product_after.txt').splitlines()
need('D3 list re-check', len(lines) == 6 and all(x.endswith(': OK') for x in lines), len(lines))
self_acc = js(E, 'selfcheck/run/acceptance/acceptance.json')
need('D3 self-check compared the reference to itself',
     self_acc['inputs']['new_h5'] == self_acc['inputs']['ref_h5'] == acc['inputs']['ref_h5'] and self_acc['status'] == 'PASS',
     acc['inputs']['ref_h5'])
need('D3 product plan', built['plan_sha256'] == sha(rd(E, 'real/plan.json')) == rec['files']['real/plan.json'])

rows = lambda *p: list(csv.DictReader(rd(*p).decode('utf-8-sig').splitlines()))
cov = rows(E, 'real/run/acceptance/ego_coverage.csv')
need('D4 coverage', len(cov) == rec['expect']['ego'] and all(r['same'] == 'True' for r in cov)
     and sum(r['exempted_in_wayformer'] == 'True' for r in cov) == rec['expect']['added'], len(cov))
new3 = rows(E, 'real/run/acceptance/a3_exempted.csv')
need('D4 exempted rows', len(new3) == rec['expect']['added'] and all(r['all_checks'] == 'True' for r in new3), len(new3))
kd = js(E, 'real/run/acceptance/key_differences.json')
need('D4 key differences empty', kd == {'only_new': [], 'only_reference': []})
raw = rd(E, 'real/run/ties/map_ties.jsonl.gz')
n = {'records_with_any_tie': 0, 'records_with_finite_tie': 0, 'records_where_reversal_changes_rows': 0, 'finite_groups': 0,
     'finite_groups_changing': 0, 'padding_groups': 0}
keys = set()
for line in gzip.decompress(raw).decode().splitlines():
    r = json.loads(line)
    keys.add((r['scenario_id'], r['center_objects_id']))
    fin = [g for g in r['tie_groups'] if not g['padding']]
    chg = [g for g in fin if not g['identical_rows']]
    n['records_with_any_tie'] += 1
    n['records_with_finite_tie'] += bool(fin)
    n['records_where_reversal_changes_rows'] += bool(chg)
    n['finite_groups'] += len(fin)
    n['finite_groups_changing'] += len(chg)
    n['padding_groups'] += len(r['tie_groups']) - len(fin)
    if any(len(g['rows']) != g['size'] or g['rows'] != list(range(g['rows'][0], g['rows'][0] + g['size']))
           for g in r['tie_groups']):
        bad.append('D4 tie group rows ' + r['group_name'])
need('D4 tie list', sha(raw) == ties['map_ties_sha256'] and all(ties['counts'][k] == v for k, v in n.items())
     and len(keys) == n['records_with_any_tie'], n)

cl133_csv = 'cl133_dev_to_241_and_783/evidence/step2/a3_783.csv'
recorded = dict((b, a) for a, b in re.findall(r'^([0-9a-f]{64})\s+\*?(\S+)$',
                                              txt(T5, 'cl133_dev_to_241_and_783/SHA256SUMS_CL133.txt'), re.M))
need('D5 CL133 csv identity', sha(rd(T5, cl133_csv)) == recorded['evidence/step2/a3_783.csv'])
old3 = rows(T5, cl133_csv)
checks = lambda r: sorted(k for k in r if r[k] in ('True', 'False') and k != 'all_checks')
need('D5 same check columns', checks(old3[0]) == checks(new3[0]), {'cl133': len(checks(old3[0])), 'now': len(checks(new3[0]))})
pair = lambda r: (r['scenario_id'], r['sdc_id'])
need('D5 same exempted keys', {pair(r) for r in old3} == {pair(r) for r in new3} and len(old3) == len(new3), len(old3))

log = open(entry['log'] if os.path.isabs(entry['log']) else os.path.join(B, entry['log']), 'rb').read()
need('D6 earlier bytes', sha(log[:entry['bytes_before']]) == entry['sha256_before'], entry['bytes_before'])
need('D6 entry once', log.decode('utf-8').count(entry['entry']) == 1)

probe = txt(B, 'records/s14/l1_probe_listing.txt').splitlines()
tsv = gzip.decompress(base64.b64decode([l for l in probe if l.startswith('LISTING ')][0][8:]))
said = [l for l in probe if l.startswith('listing_sha=')][0].split('=')[1].strip()
need('D7 listing', sha(tsv) == said, {'sha256': said, 'entries': tsv.count(b'\n')})
got = sorted(l.split()[0] for l in probe if re.match(r'^[0-9a-f]{64}\s+/mnt/evo/thsxw/cl447_s13/', l))
want = sorted([js(B, 'evidence/s13/product/gate_report.json')['h5']['sha256'],
               js(B, 'evidence/s11/runs/eq0001/reference_BATCH_RECEIPT.json')['writer']['h5']['sha256']])
need('D7 the two 0.h5', got == want, got)
with open(LISTING, 'xb') as f:
    f.write(tsv)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps({'schema': 'cl447-s14-delivery-check-v1', 'script_sha256': sha(open(__file__, 'rb').read()),
                        'status': 'STOP' if bad else 'CHECKS_PASS', 'failed': bad, 'checks': res},
                       indent=1, sort_keys=True, ensure_ascii=False) + '\n')
print('DELIVERY_CHECK', 'STOP' if bad else 'CHECKS_PASS', 'checks=%d' % len(res), bad)
sys.exit(1 if bad else 0)
