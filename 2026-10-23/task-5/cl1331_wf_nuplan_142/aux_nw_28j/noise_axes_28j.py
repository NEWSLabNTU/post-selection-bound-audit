"""Physical axes only, upstream of the existing 28I comparison.

Only registered arguments and externally supplied administrative attestations
are used. No noise serialisation format or production ordinal is inferred.
"""
from decimal import Decimal, InvalidOperation

import nw_receipts as previous
from nw_receipts import need

# policy31/common.py SYSTEMS. Scope.members uses suffixes in 28I.
SYSTEM = {20261006: '06', 20261007: '07', 20261008: '08'}
# 28I local slot numbers follow the printed list, not a generator seed offset.
AXES = {1: ('N05', 'N1', ('0.1', '0.3', '1.0', '3.0')),
        3: ('N05', 'N1b', ('0.1', '0.3', '1.0', '3.0')),
        2: ('N06', 'N2', ('0.01', '0.1'))}


def _member(system):
    need(type(system) is int and system in SYSTEM, 'system')
    return SYSTEM[system]


def production_member(scope, expected, receipt, *, system):
    """Bind the original member code. Sign and completeness come ONLY from the receipt."""
    seed = _member(system)
    need(scope.row == 'N04' and receipt.pin.slot in ('zero'+seed, 'positive'+seed),
         'production-member')
    return previous.reconcile(scope, expected, (receipt,))


def amplitude(scope, expected, receipt, *, system, experiment, metres):
    """One target, one original registered method and level, no score or trial.

    'metres' is the exact decimal spelling of the registered axis, not a float
    estimated from a measurement. The 28I subject is its printed label.
    """
    need(type(experiment) is int and experiment in AXES, 'experiment')
    row, method, levels = AXES[experiment]
    need(scope.row == row and scope.members == (_member(system),), 'level-target')
    need(type(metres) is str, 'amplitude')
    try:
        x = Decimal(metres)
    except InvalidOperation:
        raise previous.Mismatch('amplitude') from None
    need(x.is_finite() and x in tuple(map(Decimal, levels)), 'amplitude')
    i = tuple(map(Decimal, levels)).index(x)
    need(receipt.pin.slot == method + '.' + str(i+1)
         and receipt.pin.subject == levels[i], 'method-level')
    return previous.reconcile(scope, expected, (receipt,))


def inward(scope, expected, received, *, target_system):
    """Either incoming reference can arrive first. No sort or implied direction.

    Use a single target scope for a single original target batch. The original
    source system in decimal text is each incoming pin's subject. The two local
    slot labels retain the independently specified assignment.
    """
    target = _member(target_system)
    need(scope.row == 'N06' and scope.members == (target,), 'direction-target')
    need(type(received) is tuple, 'sequence')
    sources = set()
    for event in received:
        p = event.pin
        need(p.slot in ('C.in.1','C.in.2'), 'direction-role')
        need(p.subject in {str(s) for s in SYSTEM if s != target_system}, 'direction-source')
        need(p.subject not in sources, 'direction-repeat')
        sources.add(p.subject)
    return previous.reconcile(scope, expected, received)
