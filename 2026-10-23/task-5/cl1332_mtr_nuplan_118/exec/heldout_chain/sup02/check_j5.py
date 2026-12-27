# -*- coding: utf-8 -*-
"""Supplement 02 of the development whole chain: the 3 s endpoint error is marked descriptive and stays out of the statistics.  Made-up labels only.
usage: check_j5.py RUNS_DIR"""
import json, sys, tempfile, shutil
from pathlib import Path
import numpy as np
NAMES = {'top1_endpoint_3s_mm', 'arms_endpoint_3s_mm'}
SEEDS = (20261006, 20261007, 20261008)
failed = []


def check(name, ok, more=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, more), flush=True)
    if not ok: failed.append(name)


def fields(run, seed):
    """what one sealed score file holds: array names plus the names of the per-action rows"""
    with np.load(run / 'scores' / ('formal_%d.npz' % seed)) as z:
        return set(z.files) | set(z['scalar_names'].tolist())


def paths(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield at + '.' + k
            yield from paths(v, at + '.' + k)
    elif isinstance(x, list):
        for v in x: yield from paths(v, at + '[]')


def verdicts(runs):
    """the five conditions of the acceptance table as {name: (true or false, counts)}"""
    r1, r2, r3 = (runs / x for x in ('join_r1_good', 'join_r2_good', 'join_r2_partial'))
    s1, s2, s3 = (json.loads((r / 'SCORES.json').read_bytes()) for r in (r1, r2, r3))
    out = {}
    first = [fields(r1, s) for s in SEEDS]
    out['T1 the first revision holds no endpoint error'] = (not any(f & NAMES for f in first) and 'descriptive_fields' not in s1, '%d score files' % len(first))
    out['T2 the statistics of both revisions are the same bytes'] = ((r1 / 'RESULTS.json').read_bytes() == (r2 / 'RESULTS.json').read_bytes(), '%d bytes' % (r1 / 'RESULTS.json').stat().st_size)
    ok, n = True, 0
    for run, said in ((r2, s2['descriptive_fields']), (r3, s3['descriptive_fields'])):
        ok &= set(said) == NAMES and all(v.startswith('描述用') for v in said.values())
        for s, old in zip(SEEDS, first):
            ok &= fields(run, s) - old == set(said); n += 1
    out['T3 the fields the second revision adds are exactly the two marked descriptive'] = (ok, '%d score files' % n)
    texts = {r.name: (r / 'RESULTS.json').read_text(encoding='utf-8') for r in (r1, r2, r3)}
    out['T4 the statistics name no endpoint error'] = (not any(w in t for t in texts.values() for w in (*NAMES, 'endpoint_3s', '描述用')), '%d files' % len(texts))
    where = {k: sorted({p for p in paths(json.loads(t)) if 'endpoint' in p.rsplit('.', 1)[-1]}) for k, t in texts.items()}
    out['T5 the word endpoint is a column name at one place only'] = (all(v == ['.sentences.endpoints'] for v in where.values()), json.dumps(where))
    return out


def dump(path, x):
    path.write_text(json.dumps(x, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')


def faults(runs, work):
    """five faults put into copies; each must turn the named condition false"""
    def first_has_it(d):
        p = d / 'join_r1_good/scores' / ('formal_%d.npz' % SEEDS[1])
        with np.load(p) as z: a = {k: z[k] for k in z.files}
        np.savez(p, arms_endpoint_3s_mm=np.zeros(1), **a)
    def one_byte(d):
        p = d / 'join_r2_good/RESULTS.json'; b = bytearray(p.read_bytes()); b[len(b) // 2] ^= 1; p.write_bytes(bytes(b))
    def mark_gone(d):
        p = d / 'join_r2_partial/SCORES.json'; x = json.loads(p.read_bytes()); x['descriptive_fields'].pop('arms_endpoint_3s_mm'); dump(p, x)
    def mark_other(d):
        p = d / 'join_r2_good/SCORES.json'; x = json.loads(p.read_bytes()); x['descriptive_fields']['top1_endpoint_3s_mm'] = '登记指标'; dump(p, x)
    def into_stats(d):
        p = d / 'join_r2_partial/RESULTS.json'; x = json.loads(p.read_bytes()); x['top1_endpoint_3s_mm'] = 1.0; dump(p, x)
    for name, make, want in (('a field in the first revision', first_has_it, ('T1',)), ('one byte of the statistics', one_byte, ('T2',)), ('a mark missing', mark_gone, ('T3',)),
                             ('a mark that does not say descriptive', mark_other, ('T3',)), ('an endpoint error in the statistics', into_stats, ('T4', 'T5'))):
        d = Path(tempfile.mkdtemp(dir=work)); shutil.copytree(runs, d / 'runs', ignore=shutil.ignore_patterns('std*.txt', 'events.jsonl', 'identity.json', 'PUBLIC.json'))
        make(d / 'runs')
        try: bad = tuple(k[:2] for k, v in verdicts(d / 'runs').items() if not v[0])
        except (ValueError, UnicodeDecodeError) as e: bad = ('unreadable: ' + type(e).__name__,)
        check('SELFTEST %s is refused' % name, set(want) <= set(bad), 'false: %s' % ' '.join(bad))


if __name__ == '__main__':
    runs, work = Path(sys.argv[1]), Path(sys.argv[2])
    for k, (ok, more) in verdicts(runs).items(): check(k, ok, more)
    small = work / 'small'                       # the self-tests change copies that hold a few actions only
    for r in ('join_r1_good', 'join_r2_good', 'join_r2_partial'):
        (small / r / 'scores').mkdir(parents=True)
        for f in ('RESULTS.json', 'SCORES.json'): shutil.copyfile(runs / r / f, small / r / f)
        for s in SEEDS:
            with np.load(runs / r / 'scores' / ('formal_%d.npz' % s)) as z:
                np.savez(small / r / 'scores' / ('formal_%d.npz' % s), **{k: (z[k] if k in ('scalar_names', 'arm_names') else np.zeros(1)) for k in z.files})
    check('the small copies give the same five answers', {k: v[0] for k, v in verdicts(small).items()} == {k: v[0] for k, v in verdicts(runs).items()})
    faults(small, work)
    print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
    raise SystemExit(bool(failed))
