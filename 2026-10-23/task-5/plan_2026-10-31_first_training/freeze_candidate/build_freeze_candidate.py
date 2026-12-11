# -*- coding: utf-8 -*-
"""Local result registration (52 CSHA digests) + training-data freeze CANDIDATE (unsigned).
Ruling 2026-11-02 15:11. Run from plan_2026-10-31_first_training/freeze_candidate:  python3 build_freeze_candidate.py
Inputs are SHA-checked; outputs are created exclusively. Conflicts are kept and stop finalization."""
import hashlib, json, os, sys
T5 = os.path.join('..', '..')
def P(*a): return os.path.join(T5, *a)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
E = P('cl98_server_test_d0_tools', 'tpack_cshar1', 'evidence', 'csha_status', 'read_01', 'attempt_01', 'files')
INPUTS = {
 'csha_results': (os.path.join(E, '1ae8dbcca428bc1b_results.jsonl'), '459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee'),
 'csha_terminal': (os.path.join(E, '4eda9d8e23b80885_terminal.json'), 'eac1a3d1d9a23c3e41d17d0c292b78c576b9fb56a59214073266d9cceda3e5b6'),
 'csha_report': (P('cl98_server_test_d0_tools', 'tpack_cshar1', 'STATUS_READ_01_REPORT_CSHA_CL_v0_98.md'), 'e64b98ac7d63051295f2538da65098d3e47c628fdf6e4a57c0674c84bc49a489'),
 'count_audit_json': (P('plan_2026-10-31_first_training', 'count_audit', 'batch_count_audit.json'), None),
 'identity_supplement': (P('plan_2026-10-31_first_training', 'count_audit', 'batch_identity_supplement.json'), 'fba66df105b2a7753095ad4a0d61d8120f785647ad8ec0c7223a4afa07d10b33'),
 'audit_v1_1_md': (P('plan_2026-10-31_first_training', 'count_audit', 'BATCH_COUNT_AUDIT_v1_1.md'), 'e99ca3d41c5175becd71dda648f3c8a88c1c33ccfb65d3bf8d97c6419c0c722d'),
 'acceptance_ledger': (P('cl74_contract_revision', 'ACCEPTANCE_LEDGER.jsonl'), None),
 'supplement_ledger': (P('cl74_contract_revision', 'SUPPLEMENT_LEDGER.jsonl'), None),
 'acceptance_0008_pass': (P('cl75_driver_v4', 'stage_b3', 'evidence', 'files', 'acceptance', 'ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json'), 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'),
 't8_roots_pending': (P('cl98_server_test_d0_tools', 'tpack_t8r1', 'T8_ROOTS_PENDING.json'), None),
}
bound = {}
for k, (p, want) in INPUTS.items():
    got = sha(p)
    if want and got != want: sys.exit('STOP: %s SHA %s, expected %s' % (k, got, want))
    bound[k] = {'path': os.path.relpath(p, T5).replace('\\', '/'), 'sha256': got}
N_EXPECT = 705832
HIST = {'0007': ('49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354', 'T3/T7 启动/v0.72（执行方报告所列）；本地独立出处 tpack_t8r1/T8_ROOTS_PENDING.json'),
        '0008': ('8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace', 'v0.72（执行方报告所列）；本地未另定位独立出处')}
results = [json.loads(l) for l in open(INPUTS['csha_results'][0], encoding='utf-8')]
terminal = json.load(open(INPUTS['csha_terminal'][0], encoding='utf-8'))
audit = json.load(open(INPUTS['count_audit_json'][0], encoding='utf-8'))
sup = json.load(open(INPUTS['identity_supplement'][0], encoding='utf-8'))
conflicts, checks = [], []
def check(name, ok, detail=None):
    checks.append({'check': name, 'ok': bool(ok), 'detail': detail})
    if not ok: conflicts.append({'check': name, 'detail': detail})
check('terminal group_passed', terminal.get('group_passed') is True and terminal.get('group_bytes_read') == terminal.get('group_read_limit_bytes') == 395305635457)
check('52 results, all read, no voided, size==registered', len(results) == 52 and all(r['conclusion'] == 'read' and not r.get('voided_sha256') and r['bytes_read'] == r['registered_bytes'] for r in results))
# 1) registration
reg = {'label': '本次当前读取的登记值', 'note': '这些摘要只说明本次读到的字节；除 0007/0008 file_list 与历史读数相同外，不构成历史未变证明', 'bound_inputs': {k: bound[k] for k in ('csha_results', 'csha_terminal', 'csha_report')},
       'entries': [{'index': r['index'], 'path': r['path'], 'bytes': r['bytes_read'], 'sha256': r['sha256'], 'time_start_ns': r['time_start_ns'], 'time_end_ns': r['time_end_ns'], 'label': r['label']} for r in results]}
by_path = {r['path']: r for r in results}
hist_rows = []
for b, (h, src) in HIST.items():
    p = [r for r in results if r['path'].endswith('train-s02-batch-%s-autobot-full/file_list.pkl' % b)]
    same = len(p) == 1 and p[0]['sha256'] == h
    hist_rows.append({'batch': b, 'path': p[0]['path'] if p else None, 'current': p[0]['sha256'] if p else None, 'historical': h, 'historical_source': src, 'same': same})
    check('historical file_list %s matches' % b, same)
reg['historical_comparison'] = hist_rows
# 2) freeze candidate
ledger = {}
for k in ('acceptance_ledger', 'supplement_ledger'):
    for l in open(INPUTS[k][0], encoding='utf-8'):
        try: r = json.loads(l)
        except Exception: continue
        if isinstance(r, dict) and r.get('batch_id'): ledger[r['batch_id'][-4:]] = (k, r)
rows_sup = {r['batch']: r for r in sup['rows']}
cand, sumS = [], 0
for t in audit['batches']:
    b = t['batch_id'][-4:]; s = rows_sup[b]; root = s['adopted_root']
    sumS += t['S']
    def cur(name):
        hit = [r for r in results if r['path'] == root + '/' + name]
        return hit[0] if len(hit) == 1 else None
    fl = cur('file_list.pkl')
    check('%s file_list read under adopted root' % b, fl is not None, root)
    row = {'batch_id': t['batch_id'], 'adopted_root': root, 'token': s['token'], 'S': t['S'], 'A': t['A'], 'H': t['S'], 'H_rule': 'H=S（v0.74）', 'class_I': t['class_I'],
           'counts_source': {'tier': t['tier'], 'path': t['source'], 'sha256': t['source_sha256']}, 'receipt_ref': s['receipt_ref'],
           'file_list_pkl': {'sha256': fl['sha256'] if fl else None, 'bytes': fl['bytes_read'] if fl else None, 'kind': '本次当前读取的登记值'}}
    if b in ledger:
        lk, lr = ledger[b]
        row['h5'] = {'sha256': lr.get('h5_sha256'), 'kind': '既有值', 'source': bound[lk]}
        row['provenance'] = {'sha256': lr.get('provenance_sha256'), 'kind': '既有值', 'source': bound[lk]}
        check('%s ledger output_root == adopted root' % b, lr.get('output_root') == root, (lr.get('output_root'), root))
        check('%s ledger S == audit S' % b, (lr.get('counts') or {}).get('S') == t['S'], ((lr.get('counts') or {}).get('S'), t['S']))
        check('%s ledger token in adopted tokens' % b, lr.get('token') in s['token'], (lr.get('token'), s['token']))
        check('%s no current read of 0.h5/provenance expected' % b, cur('0.h5') is None and cur('provenance.jsonl') is None)
    else:
        h5, pv = cur('0.h5'), cur('provenance.jsonl')
        check('%s 0.h5 and provenance read under adopted root' % b, h5 is not None and pv is not None, root)
        if h5 and pv:
            check('%s 0.h5 bytes == registered' % b, h5['bytes_read'] == s['h5_bytes_final'], (h5['bytes_read'], s['h5_bytes_final']))
            check('%s provenance bytes == registered' % b, pv['bytes_read'] == s['prov_bytes_final'], (pv['bytes_read'], s['prov_bytes_final']))
        row['h5'] = {'sha256': h5['sha256'] if h5 else None, 'bytes': h5['bytes_read'] if h5 else None, 'kind': '本次当前读取的登记值', 'source': bound['csha_results']}
        row['provenance'] = {'sha256': pv['sha256'] if pv else None, 'bytes': pv['bytes_read'] if pv else None, 'kind': '本次当前读取的登记值', 'source': bound['csha_results']}
    if b == '0008':
        a8 = json.load(open(INPUTS['acceptance_0008_pass'][0], encoding='utf-8'))
        check('0008 PASS record h5/provenance/root consistent', a8.get('h5_sha256') == row['h5']['sha256'] and a8.get('provenance_sha256') == row['provenance']['sha256'] and a8.get('output_root') == root)
        row['pass_record'] = bound['acceptance_0008_pass']
    for k in ('h5', 'provenance', 'file_list_pkl'):
        check('%s %s sha present' % (b, k), isinstance(row[k]['sha256'], str) and len(row[k]['sha256']) == 64)
    cand.append(row)
check('20 adopted roots, distinct', len(cand) == 20 and len({r['adopted_root'] for r in cand}) == 20)
check('0003 and 0006 adopted roots are -r2', all(r['adopted_root'].endswith('-r2') for r in cand if r['batch_id'][-4:] in ('0003', '0006')))
check('N = sum S = 705,832', sumS == N_EXPECT, sumS)
used = [r['path'] for r in results]
check('every CSHA target used exactly once in the candidate', sorted(used) == sorted([p for c in cand for p in [c['adopted_root'] + '/file_list.pkl'] + ([c['adopted_root'] + '/0.h5', c['adopted_root'] + '/provenance.jsonl'] if c['h5']['kind'] != '既有值' else [])]))
freeze = {'status': 'CANDIDATE — UNSIGNED（未签字；不是冻结记录）', 'scope': '训练数据冻结候选（与 dev 评估产物待闭合分列，R1020 第 20 行）', 'N': sumS, 'steps_at_batch_128': -(-sumS // 128), 'tail_batch': sumS % 128,
          'bound_inputs': bound, 'roots': cand, 'checks': checks, 'conflicts': conflicts, 'finalization_blocked': bool(conflicts)}
for name, doc in (('LOCAL_RESULT_REGISTRATION_CSHA_v1.json', reg), ('TRAINING_DATA_FREEZE_CANDIDATE_v1.json', freeze)):
    if os.path.exists(name): sys.exit('STOP: %s exists' % name)
    with open(name, 'x', encoding='utf-8', newline='\n') as f: json.dump(doc, f, ensure_ascii=False, indent=1)
print('checks', len(checks), 'failed', len(conflicts), 'N', sumS)
for c in conflicts: print('CONFLICT', c)
for n in ('LOCAL_RESULT_REGISTRATION_CSHA_v1.json', 'TRAINING_DATA_FREEZE_CANDIDATE_v1.json'): print(n, sha(n))
