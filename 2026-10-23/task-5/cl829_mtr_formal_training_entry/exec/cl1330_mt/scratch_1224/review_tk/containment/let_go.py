"""Are the menus and errors really let go: behind loose(), and behind the stage when neither record could be made? Label-free sink too. Made-up data; writes below this folder."""
import gc
import os
import sys
import weakref
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
W = BASE / 'first_read_two_kept'
sys.path[:0] = [str(W / 'rehearsal'), str(W / 'code')]
import direct41 as D
import kept43
import prelabel41
import staged_r11 as staged

RUN, DATA = BASE / 'scratch_1224/w/run41/v2/plain_06/root', BASE / 'scratch_1224/w/run41/v2/varied_ppp'
OUT = HERE / sys.argv[1]
OUT.mkdir()
right_loose, right_build, right_stage = staged.loose, dict(kept43.BUILD), staged.seed_stage
gc.disable()


def try_(name, build, sink):
    refs, kept = [], {}

    def loose(out, private, z, menus):
        refs.extend(weakref.ref(a['Y']) for a in menus['acts'].values())
        refs.append(weakref.ref(menus['E']))
        right_loose(out, private, z, menus)
        print('  behind loose(): %d of %d arrays still there, box %s' % (sum(r() is not None for r in refs), len(refs), sorted(menus)))

    def stage(*a, **k):
        kept['out'] = right_stage(*a, **k)
        return kept['out']
    print(name)
    staged.loose, staged.seed_stage, kept43.BUILD = loose, stage, dict(right_build, **build)
    if sink:
        D.Plain = sink
    (OUT / name).mkdir()
    D.one(str(DATA), str(RUN), str(OUT / name), 20261006, False)
    print('  behind the stage, its state still held: %d of %d; unrecorded %s' % (sum(r() is not None for r in refs), len(refs), kept['out'].unrecorded))
    staged.loose, staged.seed_stage, kept43.BUILD = right_loose, right_stage, right_build


def broken(*a):
    raise MemoryError('made-up')


try_('stored', {}, None)
try_('label_free_sink', {}, lambda _: prelabel41.Nowhere())
try_('never_made', dict(F_gain=broken, F_pick=broken), lambda _: prelabel41.Nowhere())
