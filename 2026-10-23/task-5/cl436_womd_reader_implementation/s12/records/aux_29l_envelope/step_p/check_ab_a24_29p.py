"""Acceptance of the new two-stream AutoBot adapter with a fabricated menu."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
for path in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / path))
sys.path.insert(0, str(HERE))

import numpy as np
import autobot_a24_29p as adapter
from a24_m import Selection, Window, Scope, axis_nd, cell_k, entry29l


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def trial(route, swap=None):
    keys = ('fabricated-29p-usable', 'fabricated-29p-unusable')
    drawn = np.tile(np.array([[0, 1]], dtype='<i8'), (20000, 1))
    drawn.flags.writeable = False
    header = entry29l.Header('fabricated-29p', 'AutoBot', 'fabricated-same-batch',
                            axis_nd.ordered_sha(keys), sha256(memoryview(drawn).cast('B')).hexdigest(),
                            entry29l.SEEDS, (True, False, True), tuple(range(len(drawn))), drawn, keys)
    active = Window(keys[0], cell_k.fold_of(keys[0]), True, 14, 1, 29, 'fabricated-active-order')
    inactive = Window(keys[1], cell_k.fold_of(keys[1]), False, 2, 0, 3, 'fabricated-inactive-order')
    scope = Scope((active, inactive), 1, route)
    physical = (0,) + tuple(range(15, 29))
    swapped = (0, 16, 15) + tuple(range(17, 29))
    coords = np.zeros((15, 30, 2), dtype=np.float64)
    coords[:, :, 0] = np.arange(15)[:, None]
    saved = Selection(14, (0, 14, 7, 3, 10, 5, 12, 1), 28)
    values = coords if route == 'top1' else saved

    def seed_inputs():
        for i, (seed, passed) in enumerate(zip(header.seeds, header.passed)):
            stamp = (header.batch, header.model, header.version, seed,
                     active.key, active.fold, active.menu_ref)
            err = adapter.Block(stamp, physical, np.array([10] + [7] * 14))
            choice = adapter.Block(stamp, physical, values)
            if i == 0 and swap == 'error':
                err = replace(err, physical_rows=swapped)
            if i == 0 and swap == 'choice':
                choice = replace(choice, physical_rows=swapped)
            yield adapter.SeedInput(seed, passed, iter((err,)), iter((choice,)))

    return adapter.evaluate(header, replace(header), scope, seed_inputs())


def main():
    for route in ('columns', 'top1'):
        result = trial(route)
        check(route + '_through_common_entry',
              (result['n'], result['greedy']['point'], result['locked_random']['point'], result['H']['point']),
              (1, 3., 3., 3.))
    for route, side in (('columns', 'choice'), ('top1', 'error')):
        try:
            trial(route, swap=side)
        except ValueError as exc:
            check(route + '_only_' + side + '_physical_order_changed', str(exc), side + '-physical-order')
        else:
            raise AssertionError(route + ' accepted a swapped physical order')


if __name__ == '__main__':
    main()
