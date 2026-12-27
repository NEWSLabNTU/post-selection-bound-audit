"""Own scenarios on made-up data, through the unchanged programs. Usage: probe.py <base> <case>"""
import json, os, sys, time
from pathlib import Path
L = Path(__file__).resolve().parent
sys.path[:0] = [str(L / 'pkg/rehearsal'), str(L / 'pkg/code')]
import run41 as R
import issue41
base, case = Path(sys.argv[1]).resolve(), sys.argv[2]
FAULTS = dict(
    counts=({'seed_20261006': ['after_records', 'moved_gain', 'C_breaks:1'], 'seed_20261007': ['after_records', 'moved_table', 'C_breaks:1'], 'seed_20261008': ['C_breaks:1', 'lost_gain']},
            {'20261006': ['stage', 'accept'], '20261007': ['stage', 'accept', 'accept'], '20261008': ['stage']}),
    late=({'seed_20261006': ['after_records', 'late_table'], 'seed_20261007': ['after_records', 'late_table', 'die']}, {'20261006': ['stage'], '20261007': ['stage']}),
    loose=({'seed_20261006': ['die']}, {}),
    length=({'seed_20261006': ['write:F_acted:2', 'after_records', 'lost_three', 'die_in_C:1']}, {'20261006': ['stage']}),
    length0=({'seed_20261006': ['write:F_acted:2', 'after_records', 'die_in_C:1']}, {'20261006': ['stage']}))
faults, orders = FAULTS[case]
k = 1
while (base / ('%s_%02d' % (case, k))).exists():
    k += 1
here = base / ('%s_%02d' % (case, k))
here.mkdir()
parts, hooks = R.data(base, 'ppp'), R.HERE / 'hooks41.py'
release, sha = issue41.issue(here / 'issue', R.Q / 'code', parts, root=str(here / 'root'), run=case, expires_ns=time.time_ns() + 172800 * 10 ** 9, rehearsal=dict(
    root=str(base), files='disk', module=dict(path=str(hooks), sha256=R.H(hooks.read_bytes())), args=dict(faults=faults, generated='none', note=str(here / 'opened_labels.txt'))))
(here / 'line.json').write_text(json.dumps([str(release), sha]))
root = here / 'root'; a = root / 'admin'
def again(step='all'):
    code, said, err, _ = R.play(root, R.entry(release, sha, step), orders)
    print('   the line gives', code, [(x.get('step'), x.get('state'), x.get('category')) for x in said][-3:], err[-800:])
    return code
def last(seed):
    p = sorted(a.glob(seed + '_*.out'))[-1]
    print('   ', p.name)
    for x in p.read_text('utf-8').splitlines()[-3:]:
        print('      ', x)
again()
for h in sorted(a.glob('HOLD_*')):
    x = R.J(h)
    print(h.name, {k: x.get(k) for k in ('state', 'differs', 'counts')}, 'folders', [Path(f).name for f in x['folders']], 'category', x['fault'].get('category'))
def handed():
    for h in sorted(a.glob('HANDED_*')):
        x = R.J(h)
        print(h.name, dict(folders=[Path(f).name for f in x['folders']], open=x['open'], judged=x['judged'][:8], differs=x['differs'], acceptance=x['acceptance'], changed=x.get('changed')), sorted(x['handed']['receipts']))
handed()
labels = lambda: print('label files opened', len((here / 'opened_labels.txt').read_text().splitlines()))
if case == 'late':
    d = {p.relative_to(root).as_posix(): R.H(p.read_bytes().split(b'\n', 1)[1])[:12] for s in ('6', '7') for p in (root / ('records_2026100' + s)).glob('*/F_statistics*') if '.' not in p.name}
    print('arrays of F_statistics', d)
    print('-- 07, whose process died before the acceptance, closed'); again(); last('20261007'); handed()
if case.startswith('length'):
    for f in sorted((root / 'records_20261006').iterdir()):
        print(f.name, sorted(p.name for p in f.iterdir() if '.' not in p.name))
    again(); last('20261006')
    x = R.J(sorted(a.glob('STATE_20261006_*'))[-1]); print('chosen', [Path(f).name for f in x['folders']], 'open', x['open'])
if case == 'loose':
    g, log = root / 'records_20261006/stage_01/F_gain', a / 'STORE_20261006.jsonl'
    was, lines = g.read_bytes(), log.read_bytes()
    look = lambda: [print('      ', x) for x in R.J(sorted(a.glob('CHECK_20261006_*'))[-1])['out'].splitlines()]
    print('-- one byte of F_gain differs'); g.write_bytes(was[:-1] + bytes([was[-1] ^ 1])); again(); last('20261006'); look(); g.write_bytes(was)
    print('-- F_gain is gone'); os.rename(g, here / 'F_gain.away'); again(); last('20261006'); look(); os.rename(here / 'F_gain.away', g)
    print('-- killed between its name and its line in the log: no line, no STATE'); (here / 'states').mkdir()
    for p in a.glob('STATE_20261006_*'):
        os.rename(p, here / 'states' / p.name)
    log.write_bytes(b''.join(x + b'\n' for x in lines.split(b'\n')[:-1] if json.loads(x)['arm'] != 'F_gain')); again(); last('20261006'); look(); log.write_bytes(lines)
    print('-- all as it was'); again(); handed()
labels()
print('root', root)
