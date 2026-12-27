"""H1, H5, H6 on the development rehearsal.  usage: python -B check_split_build.py DIR(WINDOWS.jsonl RECEIPT.json stdout.txt) DELIVERED_WINDOWS.jsonl INDEX.json [--selftest]"""
import copy
import hashlib
import json
import sys
from pathlib import Path


def judge(rows, rec, raw_sha, want, names, stdout):
    acts = sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in rows)
    return {
        'H1 same windows in the same order': [r['window_id'] for r in rows] == [r['window_id'] for r in want] and [r['index'] for r in rows] == list(range(len(want))),
        'H1 every history.npz has the delivered digest': len(rows) == len(want) and all(a['history_sha256'] == b['history_sha256'] for a, b in zip(rows, want)),
        'H2 members equal the 14-slot cache everywhere': all(r.get('members_equal_reference') is True for r in rows),
        'H5 no recording name, window id or scene path on standard output': not any(n in stdout for n in names) and '/scenarios/' not in stdout,
        'H6 receipt counts': rec['status'] == 'PASS' and rec['windows'] == rec['written'] == len(rows) and rec['bad'] == [] and rec['actions'] == acts
        and rec['replaceable'] == sum(r['n_slots'] == 32 and r['n_candidates'] > 0 for r in rows) and rec['candidates'] == sum(r['n_candidates'] for r in rows),
        'H6 receipt digests': rec['windows_jsonl_sha256'] == raw_sha and rec['window_order_sha256'] == hashlib.sha256(''.join(r['window_id'] + '\n' for r in rows).encode()).hexdigest()
        and rec['inputs_sha256'] == hashlib.sha256(''.join(r['input_sha256'] + '\n' for r in rows).encode()).hexdigest(),
        'H6 receipt says no label and no future': rec['labels_read'] is False and rec['future_written'] is False and rec['split'] == 'dev',
    }


def main():
    d = Path(sys.argv[1])
    raw = (d / 'WINDOWS.jsonl').read_bytes()
    rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
    rec = json.loads((d / 'RECEIPT.json').read_text(encoding='utf-8'))
    want = [json.loads(x) for x in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines()]
    index = json.loads(Path(sys.argv[3]).read_text(encoding='utf-8'))['windows']
    names = sorted({w['key']['recording_id'] for w in index}) + [w['window_id'] for w in index]
    stdout = (d / 'stdout.txt').read_text(encoding='utf-8')
    s = hashlib.sha256(raw).hexdigest()
    c = judge(rows, rec, s, want, names, stdout)
    for k, v in c.items():
        print('PASS' if v else 'FAIL', k)
    ok = all(c.values())
    if '--selftest' in sys.argv:
        def swap(r, q, o):
            r[4], r[5] = r[5], r[4]
        bad = [('H1 same', swap), ('H1 same', lambda r, q, o: r.pop()), ('H1 every', lambda r, q, o: r[9].update(history_sha256='0' * 64)), ('H2', lambda r, q, o: r[3].update(members_equal_reference=False)),
               ('H5', lambda r, q, o: o.append(names[0])), ('H6 receipt counts', lambda r, q, o: q.update(actions=q['actions'] - 1)), ('H6 receipt counts', lambda r, q, o: q.update(replaceable=q['replaceable'] + 1)),
               ('H6 receipt digests', lambda r, q, o: q.update(windows_jsonl_sha256='0' * 64)), ('H6 receipt says', lambda r, q, o: q.update(labels_read=True))]
        hit = 0
        for name, f in bad:
            r2, q2, o2 = copy.deepcopy(rows), copy.deepcopy(rec), [stdout]
            f(r2, q2, o2)
            hit += any(k.startswith(name) and not v for k, v in judge(r2, q2, s, want, names, ''.join(o2)).items())
        print('SELFTEST %d/%d' % (hit, len(bad)))
        ok = ok and hit == len(bad)
    print(json.dumps({k: rec[k] for k in ('windows', 'actions', 'replaceable', 'candidates', 'seconds', 'bytes', 'windows_jsonl_sha256')}, sort_keys=True))
    print('RESULT: ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
