# -*- coding: utf-8 -*-
"""CL v0.98 T8 r2: check the final roots table against the signed freeze, item by item, with code apart from the generator.  Writes VERIFY_T8_ROOTS_FINAL.json and exits 1 on any difference; it never picks a value.
Compares: the freeze record named in the table, by path and full SHA; the 20 roots in order, root, token, S, A, H (= S), class I, N; the 0.h5, provenance and file_list SHAs of each root against the signed candidate, and the current-read ones also against the registration and the CSHA results; each basis against the table the freeze bound for bases."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
FC = 'plan_2026-10-31_first_training/freeze_candidate/'
BOUND = {'freeze': (FC + 'TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md', 'ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416'),
         'candidate': (FC + 'TRAINING_DATA_FREEZE_CANDIDATE_v1.json', '8669193a0a239eb6bc0654e90560aaf7a73549bbb258177736a90a284513c733'),
         'registration': (FC + 'LOCAL_RESULT_REGISTRATION_CSHA_v1.json', '246d26cd9eaed5438163b51ac43fd6e0edc799836da0b2d43f972e357e4b74a6'),
         'basis_table': ('cl98_server_test_d0_tools/tpack_t8r1/T8_ROOTS_PENDING.json', 'f2fbfd9df1723217bd198e53b51b47f4b21db35e8a86c301de20f498a7dc0b1d'),
         'results': ('cl98_server_test_d0_tools/tpack_cshar1/evidence/csha_status/read_01/attempt_01/files/1ae8dbcca428bc1b_results.jsonl', '459ad071749f8def6d3c9741c28e65711e874c59e8383ad466c0a992153986ee')}
FROZEN = {'N': 705832, 'A': 705826, 'class_I': 6}  # the values the signed record states
CHECKS = []


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else detail})


def load(key):
    rel, want = BOUND[key]
    data = (T5 / rel).read_bytes()
    got = hashlib.sha256(data).hexdigest()
    check('bound %s %s' % (key, rel), got == want, got)
    return data


def main(table_path=None, out_path=None):
    del CHECKS[:]
    table_path = Path(table_path or HERE / 'T8_ROOTS_FINAL.json')
    data = {k: load(k) for k in BOUND}
    final = json.loads(table_path.read_bytes().decode('utf-8'))
    cand = json.loads(data['candidate'].decode('utf-8'))
    reg = json.loads(data['registration'].decode('utf-8'))
    basis = {r['batch']: r for r in json.loads(data['basis_table'].decode('utf-8'))['roots']}
    results = {r['path']: r for r in (json.loads(x) for x in data['results'].decode('utf-8').splitlines() if x.strip())}
    check('table status FINAL, no pending carried', final.get('status') == 'FINAL' and 'pending_per_batch' not in final, final.get('status'))
    freeze = final.get('freeze_record') or {}
    check('freeze record named: path', freeze.get('path') == BOUND['freeze'][0], freeze.get('path'))
    check('freeze record named: SHA ea217f1d...', freeze.get('sha256') == BOUND['freeze'][1], freeze.get('sha256'))
    check('basis table named', final.get('basis_table') == {'path': BOUND['basis_table'][0], 'sha256': BOUND['basis_table'][1]}, final.get('basis_table'))
    check('CSHA results named', (final.get('csha') or {}).get('results') == {'path': BOUND['results'][0], 'sha256': BOUND['results'][1]}, (final.get('csha') or {}).get('results'))
    roots, crow = final.get('roots') or [], cand.get('roots') or []
    check('20 roots in both, same order', len(roots) == 20 and [r['batch'] for r in roots] == [c['batch_id'][-4:] for c in crow], [r.get('batch') for r in roots])
    regs = {}
    for e in reg.get('entries') or []:
        regs[e.get('path')] = e
    n = 0
    for r, c in zip(roots, crow):
        b = r['batch']
        n += r['h_count']
        check('%s root' % b, r['h5_dir'] == c['adopted_root'] and r['root_id'] == c['adopted_root'].rsplit('/', 1)[1], (r['h5_dir'], c['adopted_root']))
        check('%s token' % b, [r['token']] == c['token'], (r['token'], c['token']))
        check('%s S' % b, r['S'] == r['h_count'] == c['S'], (r['S'], r['h_count'], c['S']))
        check('%s A' % b, r['A'] == c['A'], (r['A'], c['A']))
        check('%s H = S' % b, r['h_count'] == c['H'] == c['S'], (r['h_count'], c['H']))
        check('%s class I' % b, r['class_I'] == c['class_I'], (r['class_I'], c['class_I']))
        for mine, theirs, name in (('artifact_sha256', 'h5', '0.h5'), ('provenance_sha256', 'provenance', 'provenance.jsonl'), ('file_list_sha256', 'file_list_pkl', 'file_list.pkl')):
            check('%s %s SHA = candidate' % (b, name), r.get(mine) == (c.get(theirs) or {}).get('sha256'), (r.get(mine), (c.get(theirs) or {}).get('sha256')))
            path = r['h5_dir'] + '/' + name
            if path in results:
                check('%s %s SHA = CSHA result' % (b, name), r.get(mine) == results[path]['sha256'] and results[path]['conclusion'] == 'read', (r.get(mine), results[path]['sha256']))
                if path in regs:
                    check('%s %s SHA = registration' % (b, name), r.get(mine) == regs[path].get('sha256'), (r.get(mine), regs[path].get('sha256')))
        want = basis.get(b) or {}
        check('%s basis = basis table' % b, r.get('basis') == want.get('basis') and r.get('basis_kind') == want.get('basis_kind'), (r.get('basis'), want.get('basis')))
        kind = {'0001': 'acceptance record, PASS', '0008': 'acceptance record, PASS', '0006': 'committed receipt in the supplement ledger', '0007': 'committed receipt in the supplement ledger'}.get(b, 'batch receipt, PASS + COMMITTED')
        check('%s basis kind as the freeze section 1 says' % b, r.get('basis_kind') == kind, r.get('basis_kind'))
    check('registration covers the 52 current reads', sum(1 for p in results if p in regs) == 52, sum(1 for p in results if p in regs))
    check('N = 705,832 = candidate N', n == FROZEN['N'] == cand.get('N') == final.get('n'), (n, cand.get('N'), final.get('n')))
    check('A total = 705,826', sum(r['A'] for r in roots) == FROZEN['A'], sum(r['A'] for r in roots))
    check('class I total = 6', sum(r['class_I'] for r in roots) == FROZEN['class_I'], sum(r['class_I'] for r in roots))
    check('steps and tail are the arithmetic of N', (final.get('steps'), final.get('tail')) == (-(-n // 128), n % 128) == (cand.get('steps_at_batch_128'), cand.get('tail_batch')), (final.get('steps'), final.get('tail')))
    failed = [c for c in CHECKS if not c['ok']]
    out = {'table': {'path': table_path.name, 'sha256': hashlib.sha256(table_path.read_bytes()).hexdigest()}, 'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS,
           'scope': 'the table against the signed freeze and its bound inputs; it proves nothing about the server bytes, the mapping, 5,515 steps or tail 40'}
    Path(out_path or HERE / 'VERIFY_T8_ROOTS_FINAL.json').write_bytes((json.dumps(out, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
    print(json.dumps({'total': len(CHECKS), 'failed': len(failed)}))
    for f in failed:
        print('FAIL', f['check'], f['detail'])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main(*sys.argv[1:]))
