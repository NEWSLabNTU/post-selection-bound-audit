"""Synthetic contract check for the new callback only."""
from dataclasses import replace
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[7]
for p in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / p))
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parents[1]), str(HERE.parents[2])]

from authorize_ab_a24 import (Member, PURPOSE, VerifiedGrant, WHOLE_CONTROL, WHOLE_ERROR,
                              WHOLE_FORWARD, bind_authorizer)

PIN = 'b' * 64


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def main():
    error = Member('mixed-error-store', '/fabricated/seed06/store_20261006.npz', PIN, '20261006')
    granted_error = VerifiedGrant(PURPOSE, WHOLE_ERROR, error)
    check('whole mixed archive decision', bind_authorizer(lambda _: granted_error)(error), PIN)
    projected = replace(granted_error, access='only-decode-approved-arrays')
    check('projected arrays grant cannot authorize archive bytes',
          bind_authorizer(lambda _: projected)(error), None)
    moved = replace(granted_error, member=replace(error, path='/fabricated/other/store_20261006.npz'))
    check('same digest at different path', bind_authorizer(lambda _: moved)(error), None)
    stale = replace(granted_error, member=replace(error, pin='c'*64))
    check('different admitted SHA', bind_authorizer(lambda _: stale)(error), None)
    foreign = replace(granted_error, purpose='fabricated-other-purpose')
    check('different purpose', bind_authorizer(lambda _: foreign)(error), None)

    control = Member('original-status', '/fabricated/run/STATUS.json')
    admitted_control = VerifiedGrant(PURPOSE, WHOLE_CONTROL, replace(control, pin=PIN))
    check('custodian resolves original trust-root SHA',
          bind_authorizer(lambda _: admitted_control)(control), PIN)

    forward = Member('label-free-forward', '/fabricated/ledger_06/w/scene.npz', PIN,
                     '20261006', 'synthetic-key')
    admitted_forward = VerifiedGrant(PURPOSE, WHOLE_FORWARD, forward)
    check('only the attested eligible leaf', bind_authorizer(lambda _: admitted_forward)(forward), PIN)
    other_key = replace(forward, key='different-key')
    check('same leaf with a different registered key',
          bind_authorizer(lambda _: admitted_forward)(other_key), None)


if __name__ == '__main__':
    main()
