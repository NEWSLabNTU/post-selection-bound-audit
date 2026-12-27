"""Judge the full build from WINDOWS.jsonl and RESULT.json against the membership index of the accepted Wayformer cache.
usage: python -B check_all.py DIR(with WINDOWS.jsonl, RESULT.json) INDEX.json [--selftest]"""
import copy
import hashlib
import json
import sys
from pathlib import Path

N, TOTAL_ACTIONS = 2915, 2563170


def judge(rows, res, raw_sha, index):
    w = index['windows']
    acts = sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in rows if 'error' not in r)
    c = {
        'A1 every registered window once, in the registered order': [r.get('index') for r in rows] == list(range(N)) and [r['window_id'] for r in rows] == [x['window_id'] for x in w],
        'A2 no window failed and the result says PASS': res['status'] == 'PASS' and res['written'] == N and res['bad'] == [] and not any('error' in r for r in rows),
        'A3 members equal the accepted cache': all(r.get('members_equal_cache') and r['n_candidates'] == len(x['candidate_ids']) and r['n_slots'] == sum(s is not None for s in x['slot_ids']) for r, x in zip(rows, w)),
        'A4 all eight agent arrays bitwise equal to the accepted cache in every window': all(len(r.get('rows_equal_cache', {})) == 8 and all(r['rows_equal_cache'].values()) for r in rows),
        'A5 number of actions': acts == TOTAL_ACTIONS,
        'A6 the list is the one the result names': res['windows_jsonl_sha256'] == raw_sha,
        'A7 digests present and distinct': len({r.get('input_sha256') for r in rows}) == N and len({r.get('history_sha256') for r in rows}) == N,
        'A8 the planned program, facts and registration': (res['program_sha256'], res['facts_sha256'], res['registration_sha256']) == (
            '5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599', '011814d93db1290eec0b88fef79832be92529607fa927b62de3c48cac3c9b0d8', '3684806cbe4749a42ea4e16eb31300572efaef88e708ce2512f68f45ccac8e8c'),
    }
    return c


def main():
    d = Path(sys.argv[1])
    raw = (d / 'WINDOWS.jsonl').read_bytes()
    rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
    res = json.loads((d / 'RESULT.json').read_text(encoding='utf-8'))
    index = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    s = hashlib.sha256(raw).hexdigest()
    c = judge(rows, res, s, index)
    for k, v in c.items():
        print('PASS' if v else 'FAIL', k)
    ok = all(c.values())
    if '--selftest' in sys.argv:
        edits = {'A1': lambda r, q: r.reverse(), 'A2': lambda r, q: q.update(status='STOPPED'), 'A3': lambda r, q: r[7].update(members_equal_cache=False), 'A4': lambda r, q: r[9]['rows_equal_cache'].update(cand_obj_trajs=False),
                 'A5': lambda r, q: r[0].update(n_candidates=103), 'A6': lambda r, q: q.update(windows_jsonl_sha256='0'), 'A7': lambda r, q: r[3].update(input_sha256=r[4]['input_sha256']), 'A8': lambda r, q: q.update(program_sha256='0')}
        hit = 0
        for name, f in edits.items():
            r2, q2 = copy.deepcopy(rows), copy.deepcopy(res)
            f(r2, q2)
            hit += any(k.startswith(name) and not v for k, v in judge(r2, q2, s, index).items())
        print('SELFTEST %d/%d' % (hit, len(edits)))
        ok = ok and hit == len(edits)
    print(json.dumps({k: res[k] for k in ('seconds', 'bytes', 'totals', 'n_slots_below_32', 'candidates', 'inputs_sha256', 'windows_jsonl_sha256')}, sort_keys=True))
    print('dtypes', {json.dumps(r['archive_dtypes'], sort_keys=True) for r in rows if 'archive_dtypes' in r})
    print('map_center in archive', sum(r.get('map_center_in_archive', False) for r in rows), 'dataset names', {r.get('dataset_name_in_archive') for r in rows})
    print('RESULT: ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
