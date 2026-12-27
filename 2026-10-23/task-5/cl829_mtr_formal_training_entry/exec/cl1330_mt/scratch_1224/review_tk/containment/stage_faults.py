"""One seed's stage on the made-up data through the real store41.Sink, with faults in the two new records. Writes only below this folder."""
import json
import os
import sys
import time
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
W = BASE / 'first_read_two_kept'
RUN = BASE / 'scratch_1224/w/run41/v2/plain_06/root'
DATA = BASE / 'scratch_1224/w/run41/v2/varied_ppp'
sys.path[:0] = [str(W / 'rehearsal'), str(W / 'code')]
import numpy as np
import check_records42 as K
import common41 as c
import direct41 as D
import kept43
import seed41
import staged_r11 as staged
import store41

SEED = 20261006
J = lambda p: json.loads(Path(p).read_bytes())
OUT = HERE / sys.argv[1]
OUT.mkdir()
there = {p.name: p.read_bytes() for f in J(RUN / ('admin/HANDED_%d.json' % SEED))['folders'] for p in Path(f).iterdir()}
right_build, right_stage, begin, failed = dict(kept43.BUILD), staged.seed_stage, store41.Sink.begin_exclusive, store41.Sink.failed
NOTE = {}


def stage(name, build=None, begin_=None, failed_=None, more=None):
    where = OUT / name
    where.mkdir()
    folder = where / 'stage_01'
    folder.mkdir()
    kept43.BUILD = dict(right_build, **(build or {}))
    store41.Sink.begin_exclusive, store41.Sink.failed = begin_ or begin, failed_ or failed
    D.Plain = lambda _: store41.Sink(folder, c.line(where / 'STORE.jsonl'))
    box = {}

    def keeping(*a, **k):
        box['args'], box['out'] = a, right_stage(*a, **k)
        return box['out']
    staged.seed_stage = keeping
    t = time.time()
    try:
        D.one(str(DATA), str(RUN), str(where), SEED, False)
        said = 'through'
    except BaseException as e:
        said = 'raised ' + type(e).__name__
    finally:
        staged.seed_stage = right_stage
    x = box.get('out')
    print('\n%s: %s, %.1f s' % (name, said, time.time() - t))
    if x is not None:
        print('  unfinished', staged.unfinished(x), '| held', x.held is not None, '| failure of C', x.failure, '| record_error', x.record_error, '| unrecorded', x.unrecorded)
        if more:
            more(x, where, box['args'])
    if said == 'through':
        here = {p.name: p.read_bytes() for f in where.iterdir() if f.is_dir() for p in f.iterdir()}
        both = set(here) & set(there)
        print('  sealed here only', sorted(set(here) - set(there)), '| not here', sorted(set(there) - set(here)), '| other bytes', sorted(k for k in both if here[k] != there[k]))
        v = K.verdict(*[f for f in where.iterdir() if f.is_dir()])
        print('  acceptance', v[0], v[1], v[2], v[3], [h for h in v[4] if 'gain:' in h or 'pick:' in h or 'no records' in h][:4])
    kept43.BUILD = right_build
    store41.Sink.begin_exclusive, store41.Sink.failed = begin, failed


def raises(e, n=99):
    left = [n]

    def act(*a, **k):
        if left[0]:
            left[0] -= 1
            raise e
        return NOTE['right'](*a, **k)
    return act


stage('plain')
stage('both_MemoryError', build=dict(F_gain=raises(MemoryError('x')), F_pick=raises(MemoryError('x'))))
NOTE['right'] = right_build['F_gain']
stage('gain_once', build=dict(F_gain=raises(MemoryError('x'), 1)))


def no_room(self, seed, arm):
    """The disk takes nothing for the two names; the log line fails as well."""
    h = begin(self, seed, arm)
    if arm.startswith(('F_gain', 'F_pick')):
        def write(b):
            raise OSError(28, 'made-up')
        h.write = write
    return h


def no_line(self, seed, arm, kind):
    if arm.startswith(('F_gain', 'F_pick')):
        raise OSError(28, 'made-up')
    return failed(self, seed, arm, kind)


stage('no_room_no_line', begin_=no_room, failed_=no_line)


def cannot_begin(self, seed, arm):
    if arm.startswith(('F_gain', 'F_pick')):
        raise OSError(24, 'made-up')
    return begin(self, seed, arm)


stage('cannot_begin', begin_=cannot_begin)

# finish(): the endpoint record fails twice in the stage; F_gain also; finish() on a new folder writes both
tries = []


def first_two(self, seed, arm):
    h = begin(self, seed, arm)
    base = '_'.join(arm.split('_')[:2])
    if base in ('F_gain', 'F_endpoint') and tries.count(base) < 2:
        tries.append(base)

        def write(b):
            raise OSError(28, 'made-up')
        h.write = write
    return h


def finishing(x, where, a):
    h = x.held
    print('  before finish: menus held', sorted(h.menus), sorted(x.receipts))
    f = where / 'finish_01'
    f.mkdir()
    parts = D.made(str(DATA))
    ms, L = D.load(parts), parts['ledgers'][str(SEED)]
    left = staged.finish(x, store41.Sink(f, c.line(where / 'STORE.jsonl')), a[4], zip(ms, D.shards(L['F'])), zip(ms, D.shards(L['C'])))
    print('  finish gives', left, '| held', x.held is not None, '| menus', sorted(h.menus), '| receipts', sorted(x.receipts))
    for k in ('F_gain', 'F_endpoint', 'F_pick'):
        name = staged.kept(x.receipts, k)
        p, = [q for q in where.glob('*/' + name)]
        b, w = p.read_bytes().partition(b'\n'), there[k].partition(b'\n')
        print('   ', k, 'under', name, 'in', p.parent.name, 'arrays as in the plain run', b[2] == w[2], '| header', {q: 1 for q, v in json.loads(b[0]).items() if v != json.loads(w[0])[q]})


stage('finish', begin_=first_two, more=finishing)
