"""Are the references of the port gone when score_ext has returned, also after a fault in take()? The collector is off: only counting frees.
Usage: check_freed.py [fault]"""
import gc
import weakref

from setup_test import *
import decision41

kept, right = [], decision41.take


def spy(seen, *rest):
    kept.extend(weakref.ref(x) for by in seen['BASEB'].values() for x in by.values())
    kept.append(weakref.ref(seen['fields']))
    if len(sys.argv) > 1:
        raise MemoryError('made-up')
    return right(seen, *rest)


decision41.take = spy
after = []
review = main.independent.review
main.independent.review = lambda *a, **k: (after.append(sum(r() is not None for r in kept)), review(*a, **k))[1]
view, cert, order, binding = d.seed_inputs(20261006, 6, True, {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}, 'raw')
gc.disable()
z = staged.seed_stage(20261006, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(Q / 'out' / ('freed' + ''.join(sys.argv[1:]))), binding)
d.check('references alive when the next step of the fit begins, of ' + str(len(kept)), after, [0])
print(sorted(z.unrecorded.items()))
sys.exit(d.done())
