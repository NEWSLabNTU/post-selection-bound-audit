# -*- coding: utf-8 -*-
"""R1-R5: the development input rebuilt by build_inputs_split_r2.py against the delivered one, byte by byte.  Counts only on standard output.
usage: check_rebuild.py NEW_DIR DELIVERED_DIR LEDGER_06.py LEDGER_07.py WORK_DIR [WORKERS]"""
import copy, hashlib, importlib.util, json, multiprocessing, shutil, sys
from pathlib import Path
PRODUCER = {'new': 'build_inputs_split.py: run_raw_window.py b08156c4 definitions on the archived dev scene, history only',
            'old': 'build_dev_inputs.py: run_raw_window.py b08156c4 definitions on the archived development scene, history only'}
MAY_DIFFER = {'input_sha256', 'seconds'}
ONLY_OLD, ONLY_NEW = {'members_equal_cache', 'rows_equal_cache'}, {'members_equal_reference'}
failed = []


def check(name, ok, more=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, more), flush=True)
    if not ok: failed.append(name)


def table(d):
    return [json.loads(x) for x in (Path(d) / 'WINDOWS.jsonl').read_bytes().decode('utf-8').splitlines()]


def window(job):
    """(npz bytes equal and as listed, description equal and as listed, bytes compared) of one window"""
    new, old, a, b = job
    p, q = (Path(d) / 'windows' / r['window_id'] for d, r in ((new, a), (old, b)))
    try:
        x, y = ((d / 'history.npz').read_bytes() for d in (p, q))
        sha = hashlib.sha256(x).hexdigest()
        same = x == y and sha == a['history_sha256'] == b['history_sha256'] and len(x) == a['bytes'] == b['bytes']
        u, v = ((d / 'INPUT.json').read_bytes() for d in (p, q))
        listed = hashlib.sha256(u).hexdigest() == a['input_sha256'] and hashlib.sha256(v).hexdigest() == b['input_sha256']
        u, v = json.loads(u), json.loads(v)
        who = u.pop('producer') == PRODUCER['new'] and v.pop('producer') == PRODUCER['old']
        return same, listed and who and u == v and u['windows'][0]['sha256'] == sha, len(x)
    except (OSError, ValueError, KeyError) as e:
        return False, False, 0


def verdict(new, old, rows, want, workers):
    out = {'R1': len(rows) == len(want) and [(r['index'], r['window_id']) for r in rows] == [(r['index'], r['window_id']) for r in want]}
    with multiprocessing.get_context('spawn').Pool(workers) as pool:
        got = pool.map(window, [(str(new), str(old), a, b) for a, b in zip(rows, want)], chunksize=8)
    out['R2'], out['R3'] = len(got) == len(want) and all(g[0] for g in got), len(got) == len(want) and all(g[1] for g in got)
    out['R4'] = all(set(a) - set(b) == ONLY_NEW and set(b) - set(a) == ONLY_OLD and {k for k in set(a) & set(b) if a[k] != b[k]} <= MAY_DIFFER and a['all_equal'] is True and a['members_equal_reference'] is True for a, b in zip(rows, want))
    return out, dict(windows=len(got), npz_equal=sum(g[0] for g in got), description_equal=sum(g[1] for g in got), bytes=sum(g[2] for g in got))


def intake(ledger, path, n):
    data = Path(path).read_bytes()
    try:
        return [r['n_actions'] for r in ledger.window_list(dict(windows_jsonl=str(path), windows_jsonl_sha256=hashlib.sha256(data).hexdigest(), windows_total=n, selection='all'))]
    except SystemExit as e:
        return str(e)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def main():
    new, old, l6, l7, work = (Path(x) for x in sys.argv[1:6])
    workers = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    total = int(sys.argv[7]) if len(sys.argv) > 7 else 2563170
    rows, want = table(new), table(old)
    v, n = verdict(new, old, rows, want, workers)
    for k, words in (('R1', 'the same windows in the same order'), ('R2', 'every history file is the same bytes as the delivered one'), ('R3', 'every description file is the same but for the line that names its program'), ('R4', 'the lists agree in every shared column but the two that may differ, and every window says all equal')):
        check(k + ' ' + words, v[k], json.dumps(n) if k == 'R2' else '')
    work.mkdir()
    for name, path in (('06', l6), ('07', l7)):
        L = load(path, 'ledger_' + name)
        a, b = intake(L, new / 'WINDOWS.jsonl', len(want)), intake(L, old / 'WINDOWS.jsonl', len(want))
        check('R5 the ledger program of %s takes the list, with the same actions in every window' % name, isinstance(a, list) and a == b and sum(a) == total, 'actions %s' % (sum(a) if isinstance(a, list) else a))
        bad = copy.deepcopy(rows); bad[1]['all_equal'] = False
        p = work / ('one_window_false_%s.jsonl' % name); p.write_bytes(''.join(json.dumps(r) + '\n' for r in bad).encode())
        check('SELFTEST the ledger program of %s refuses a list with one window that is not equal' % name, intake(L, p, len(want)) == 'REFUSED: window list content')
    few = 4                                                  # the faults go into copies of the first four windows
    def small(tag):
        d = work / tag
        for r in rows[:few]: shutil.copytree(new / 'windows' / r['window_id'], d / 'windows' / r['window_id'])
        return d, copy.deepcopy(rows[:few]), copy.deepcopy(want[:few])
    def byte(d, a, b):
        p = d / 'windows' / a[2]['window_id'] / 'history.npz'; x = bytearray(p.read_bytes()); x[len(x) // 2] ^= 1; p.write_bytes(bytes(x))
    def edit(d, a, f):
        p = d / 'windows' / a[1]['window_id'] / 'INPUT.json'; x = json.loads(p.read_bytes()); f(x); t = json.dumps(x, indent=1, sort_keys=True, ensure_ascii=False) + '\n'
        p.write_bytes(t.encode('utf-8')); a[1]['input_sha256'] = hashlib.sha256(t.encode('utf-8')).hexdigest()
    def swap(d, a, b): a[0], a[1] = a[1], a[0]
    faults = (('no change', None, set()), ('one byte of a history file', byte, {'R2'}), ('one object id', lambda d, a, b: edit(d, a, lambda x: x['windows'][0]['meta']['slot_ids'].__setitem__(1, 'other')), {'R3'}),
              ('another program name', lambda d, a, b: edit(d, a, lambda x: x.update(producer='other')), {'R3'}), ('one window missing', lambda d, a, b: a.pop(), {'R1'}), ('two windows swapped', swap, {'R1'}),
              ('one window not equal', lambda d, a, b: a[3].update(all_equal=False), {'R4'}))
    for i, (name, f, must) in enumerate(faults):
        d, a, b = small('fault_%d' % i)
        if f: f(d, a, b)
        out, _ = verdict(d, old, a, b, 2)
        false = {k for k, ok in out.items() if not ok}
        check('SELFTEST %s' % name, must <= false if must else not false, 'false: %s' % sorted(false))
    print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
    return bool(failed)


if __name__ == '__main__':
    sys.exit(main())
