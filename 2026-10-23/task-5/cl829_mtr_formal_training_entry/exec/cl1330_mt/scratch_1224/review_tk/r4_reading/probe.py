"""Own scenarios on made-up data through the unchanged programs of W. Usage: probe.py <my folder> <counts|close>"""
import json, os, subprocess, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent / 'pkg'
sys.path[:0] = [str(W / 'rehearsal')]
import run41 as R
import issue41
base, case = Path(sys.argv[1]).resolve(), sys.argv[2]
assert base.name == 'r4_reading'
FAULTS = dict(
    # 06: stage 1 breaks before F is sealed, stage 2 seals F first, C breaks, stage 3 says another table. 07: stage 1 breaks behind the records, 2 differs, C breaks, 3 differs from 2
    # 08: F_gain cannot be written in stage 1, C breaks off twice: stage 1 counts, F_gain lies in stage 2
    counts=({'seed_20261006': ['marks', 'C_breaks:1', 'moved_table'], 'seed_20261007': ['after_records', 'moved_table', 'C_breaks:1'], 'seed_20261008': ['write:F_gain:2', 'C_breaks:2']},
            {'20261006': ['stage', 'stage', 'accept'], '20261007': ['stage', 'accept', 'stage', 'accept'], '20261008': ['stage', 'accept']}),
    # each dies before its acceptance and is closed below
    close=({'seed_20261006': ['lasting', 'die'], 'seed_20261007': ['C_breaks:1', 'die'], 'seed_20261008': ['die']}, {'20261006': ['accept'], '20261007': ['stage']}))
FAULTS['rest'] = ({'seed_20261006': ['after_records', 'late_gain'], 'seed_20261007': ['after_records', 'moved_table', 'refuse:1'], 'seed_20261008': ['C_breaks:1', 'moved_gain', 'die']},
                  {'20261006': ['stage'], '20261007': ['stage', 'accept', 'accept'], '20261008': ['stage']})
faults, orders = FAULTS[case]
k = 1
while (base / ('%s_%02d' % (case, k))).exists():
    k += 1
here = base / ('%s_%02d' % (case, k))
here.mkdir()
parts, hooks = R.data(base, 'ppp'), R.HERE / 'hooks41.py'
release, sha = issue41.issue(here / 'issue', R.Q / 'code', parts, root=str(here / 'root'), run=case, expires_ns=time.time_ns() + 172800 * 10 ** 9, rehearsal=dict(
    root=str(base), files='disk', module=dict(path=str(hooks), sha256=R.H(hooks.read_bytes())), args=dict(faults=faults, generated='none', note=str(here / 'opened_labels.txt'))))
root = here / 'root'
a = root / 'admin'


def line(step='all'):
    code, said, err, _ = R.play(root, R.entry(release, sha, step), orders)
    print('   the line gives', code, [(x.get('step'), x.get('state'), x.get('category')) for x in said][-3:], err[-500:], flush=True)
    return code


def last(seed):
    p = sorted(a.glob(seed + '_*.out'))[-1]
    print('   ', p.name)
    for x in p.read_text('utf-8').splitlines()[-2:]:
        print('      ', x)


def look(seed):
    r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(W / 'watch/look41.py'), str(root)], capture_output=True, text=True, encoding='utf-8')
    print('    look exits', r.returncode, r.stderr[-300:])
    print('\n'.join('      | ' + w for w in r.stdout.splitlines() if 'seed ' + seed in w or 'it said' in w or 'EVENT' in w or 'counts' in w or 'differs' in w))


def handed(seed):
    p = a / ('HANDED_%s.json' % seed)
    if p.exists():
        x = R.J(p)
        print('    ', p.name, dict(folders=[Path(f).name for f in x['folders']], open=x['open'], judged=x['judged'][:8], differs=x['differs'], acceptance=x['acceptance'], changed=x.get('changed'), unlogged=x.get('unlogged')))
    else:
        print('    ', p.name, 'is not there')


def places(seed, arm):
    print('     where %s lies:' % arm, {p.relative_to(root).as_posix(): R.H(p.read_bytes())[:12] for p in (root / ('records_' + seed)).glob('*/' + arm + '*') if '.' not in p.name})


def flip(p):
    b = p.read_bytes()
    p.write_bytes(b[:-9] + bytes([b[-9] ^ 1]) + b[-8:])


print('==', case, here.name)
line()
if case == 'rest':
    for h in sorted(a.glob('HOLD_*')):
        x = R.J(h)
        print(h.name, {k: x.get(k) for k in ('state', 'differs', 'counts', 'allowed')}, 'folders', [Path(f).name for f in x['folders']])
    handed('20261006'); handed('20261007'); places('20261006', 'F_gain')
    v = lambda f: R.H((root / 'records_20261006' / f).read_bytes().split(b'\n', 1)[1])[:12]
    print('     arrays of F_gain:', {p.relative_to(root / 'records_20261006').as_posix(): v(p.relative_to(root / 'records_20261006')) for p in (root / 'records_20261006').glob('*/F_gain*') if '.' not in p.name})
    look('20261006')
    print('-- 08 died, stage_02 counts, F_gain came out otherwise in it; the F_gain of stage_01 is put in its place')
    places('20261008', 'F_gain')
    g = root / 'records_20261008/stage_02/F_gain'
    os.rename(g, here / 'F_gain.away'); g.write_bytes((root / 'records_20261008/stage_01/F_gain').read_bytes())
    line(); last('20261008'); handed('20261008')
elif case == 'counts':
    for h in sorted(a.glob('HOLD_*')):
        x = R.J(h)
        print(h.name, {k: x.get(k) for k in ('state', 'differs', 'counts', 'allowed')}, 'folders', [Path(f).name for f in x['folders']], 'category', x['fault'].get('category'))
    for s in R.SEEDS:
        handed(s)
    for s, arm in (('20261006', 'F'), ('20261006', 'F_statistics'), ('20261007', 'F_statistics'), ('20261008', 'F_gain')):
        places(s, arm)
    look('20261008')
else:
    print('-- 06: closing asks for the open F_endpoint; the order is given for that state; then one byte of F_gain changes')
    line(); last('20261006')
    s = sorted(a.glob('STATE_20261006_*.json'))[-1]
    (root / 'orders/ORDER_20261006_close.json').write_bytes(R.wire(dict(seed=20261006, hold=R.H(s.read_bytes()), action='accept', by='rehearsal')))
    g = [p for p in (root / 'records_20261006').glob('*/F_gain')][0]
    was = g.read_bytes(); flip(g)
    line(); last('20261006'); handed('20261006')
    g.write_bytes(was)
    print('-- 06: F_gain as it was, the same order'); line(); last('20261006'); handed('20261006')
    print('     what the STATEs say:', [(q.name[-7:-5], R.H(q.read_bytes())[:8], R.J(q).get('changed'), R.J(q)['open']) for q in sorted(a.glob('STATE_20261006_*.json'))])
    s = sorted(a.glob('STATE_20261006_*.json'))[-1]
    (root / 'orders/ORDER_20261006_close.json').write_bytes(R.wire(dict(seed=20261006, hold=R.H(s.read_bytes()), action='accept', by='rehearsal')))
    print('-- 06: a second order, for the newest state'); line(); handed('20261006')
    print('-- 07 died (stage_02 counts, F_gain the same in both); one byte of stage_02/F_gain changes')
    places('20261007', 'F_gain'); flip(root / 'records_20261007/stage_02/F_gain')
    line(); handed('20261007'); look('20261007')
    print('-- 08 died, one stage; F_decision is gone')
    d = root / 'records_20261008/stage_01/F_decision'
    os.rename(d, here / 'F_decision.away'); line(); last('20261008'); handed('20261008'); look('20261008'); os.rename(here / 'F_decision.away', d)
    print('-- 08: F_decision is back, F_gain is gone')
    g = root / 'records_20261008/stage_01/F_gain'
    os.rename(g, here / 'F_gain.away'); line(); last('20261008'); handed('20261008'); look('20261008')
print('label files opened', len((here / 'opened_labels.txt').read_text().splitlines()))
