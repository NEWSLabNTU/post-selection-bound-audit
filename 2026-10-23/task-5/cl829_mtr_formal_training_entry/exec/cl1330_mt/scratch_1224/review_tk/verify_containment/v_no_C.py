"""Finding 4: Seed.no_C() itself, on copies of plain_06: C of the first stage broke off, the stage given again is whole and has the same F byte for byte. Then what 'close' would take after the word end.
Only wait(), stage() and the reading of one file are made up. Writes only below argv[1]."""
import json
import os
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace as NS

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
sys.path.insert(0, str(BASE / 'first_read_two_kept/code'))
import seed41
import staged_r11 as staged

RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
SRC, SEED = RUN / 'records_20261006/stage_01', 20261006
OUT = HERE / sys.argv[1]
OUT.mkdir()
C = ('C', 'C_product', 'C_profile')
right_open, right_unfinished = seed41.opened, staged.unfinished
J = lambda p: json.loads(Path(p).read_bytes())


def case(name, sick=(), in_stage=1, flip=(), absent=(), heals=False):
    root = OUT / name
    (root / 'admin').mkdir(parents=True)
    (root / 'records').mkdir()
    first, second = root / 'records/stage_01', root / 'records/stage_02'
    first.mkdir()
    for p in SRC.iterdir():
        if p.name not in C and p.name not in absent:
            b = p.read_bytes()
            (first / p.name).write_bytes(b[:-1] + bytes([b[-1] ^ 1]) if p.name in flip else b)
    where = {1: first, 2: second}[in_stage]

    def opened(p):
        if Path(p) in [where / a for a in sick]:
            raise seed41.Refused('file')
        return right_open(p)
    seed41.opened, staged.unfinished = opened, lambda out: []
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.differs, s.folders, asked = NS(spare=None), SEED, [], [first], []

    def stage():
        second.mkdir()
        for p in SRC.iterdir():
            shutil.copyfile(p, second / p.name)
        s.folders = [second]
        return NS(failure=None)

    def wait(state, allowed, **more):
        asked.append((state, allowed, more['fault'].get('category'), more['fault'].get('records'), more['differs'], more.get('counts')))
        return dict(action='stage' if len(asked) == 1 else allowed[0])
    s.stage, s.wait = stage, wait
    new, x = s.no_C(NS(failure='OSError', failure_at=dict(kind='OSError', word='none', where=[])))
    print('\n%s\n   asked: %s\n   the stage that counts: %s, C %s' % (name, asked, [f.name for f in s.folders], 'there' if new else 'NOT handed over'))
    same = [a for a in seed41.ARMS if (first / a).exists() and (first / a).read_bytes() == (second / a).read_bytes()]
    print('   records of F with the same bytes in both stages:', len(same), '; C whole in stage_02:', all((second / a).exists() for a in C))
    if new:
        return
    # the word end instead of accept, and then the line of the seed again: close
    shutil.copyfile(RUN / 'admin/PRELABEL_20261006.json', root / 'admin/PRELABEL_20261006.json')
    lines = [json.loads(v) for v in (RUN / 'admin/STORE_20261006.jsonl').read_bytes().splitlines()]
    (root / 'admin/STORE_20261006.jsonl').write_bytes(b''.join(seed41.wire(v) for v in [v for v in lines if v['arm'] not in C] + [dict(event='failed', arm='C', kind='OSError', at='x')] + lines))
    st = J(RUN / 'admin/STATE_20261006_01.json')
    st['folders'], st['open'], st['handed']['failure'] = [str(first)], ['C'], 'OSError'
    st['handed']['receipts'] = {k: v for k, v in st['handed']['receipts'].items() if k not in C}
    (root / 'admin/STATE_20261006_01.json').write_bytes(seed41.wire(st))
    r = NS(admin=root / 'admin', spare=None, rel=NS(sha=st['release']), records=lambda s, spare=False: root / 'records', path=lambda k, s, n=None: root / 'admin' / ('%s_%s.json' % (k, s)))
    for w in ('still so', 'readable again') if sick else ('still so',):
        seed41.opened = opened if w == 'still so' else right_open
        y, k = seed41.last_state(r, SEED)
        print('   after end, close (%s): takes %s, C %s, asks a person for %s' % (w, [Path(f).name for f in y['folders']], 'there' if 'C_product' in y['handed']['receipts'] else 'NOT there', {a: y[a] for a in ('open', 'changed', 'differs', 'unlogged') if y.get(a)}))


case('sound')
case('absent_in_the_first', absent=('F_gain', 'F_pick'))
case('unreadable_first', sick=('F_gain',))
case('unreadable_second', sick=('F_gain',), in_stage=2)
case('decision_unreadable_first', sick=('F_decision',))
case('one_bit', flip=('F_gain',))
