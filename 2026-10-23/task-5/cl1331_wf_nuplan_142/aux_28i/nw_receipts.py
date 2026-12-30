"""28I. Administrative joins for one development cell. No files, values or actions.

Only the holder can authenticate the two projections. A slot is a statement
covered by a receipt, not a demand for a separate file or a separate read.
"""
from dataclasses import dataclass, fields

CELL = ('Wayformer', 'nuPlan', 'development')
SEEDS = ('06', '07', '08')
B4 = ('B4_SAME_FIRST', 'B4_PAIRED_DIFFERENCE')
SLOTS = {
    'N04': ('positive07', 'zero06', 'zero07', 'zero08', 'item_custody'),
    'N05': tuple(f'{method}.{i}' for method in ('N1', 'N1b') for i in range(1, 5)) + ('U32',),
    'N06': ('N2.1', 'N2.2', 'C.original_winner', 'C.in.1', 'C.in.2'),
    'N12': B4,
    'A04': ('primary_view', 'eval_order', 'eligible_order', 'pool_before_truncation',
            'history_only', 'anchor_including_missing', 'recording_vehicle_day',
            'menu06', 'menu07', 'menu08'),
}


@dataclass(frozen=True)
class Scope:
    row: str
    cell: tuple
    batch: str
    version: str
    members: tuple
    support: str     # parent scope, not a common intersection or a marginal count
    primary_view: str = ''    # A04 only, shared by the original evidence components


@dataclass(frozen=True)
class Pin:
    scope: Scope
    slot: str
    subject: str     # original amplitude, direction, field, view, or manifest reference
    coverage: str    # exact component support, including ordered members or item manifest
    writer: str
    transfer: str
    holder: str
    receipt: str
    u32: str = ''    # N05 only: the same fixed U32 reference for all nine slots


@dataclass(frozen=True)
class Receipt:
    pin: Pin
    event: str
    authenticated: bool
    complete: bool
    summary_status: str = ''  # N12 only, bound inside the attested event


class Mismatch(ValueError):
    pass


def need(cond, code):
    if not cond:
        raise Mismatch(code)


def exact(x, cls):
    need(type(x) is cls and set(vars(x)) == {f.name for f in fields(cls)}, 'schema')


def token(x):
    return type(x) is str and bool(x.strip())


def _scope(s):
    exact(s, Scope)
    need(token(s.row) and s.row in SLOTS and s.cell == CELL, 'cell')
    need(all(map(token, (s.batch, s.version, s.support))), 'batch')
    need(type(s.members) is tuple and s.members and all(x in SEEDS for x in s.members)
         and len(set(s.members)) == len(s.members), 'members')
    if s.row in ('N04', 'A04'):
        need(set(s.members) == set(SEEDS), 'three-member-scope')
    need(token(s.primary_view) if s.row == 'A04' else s.primary_view == '', 'view')


def _pin(s, p):
    exact(p, Pin)
    exact(p.scope, Scope)
    need(p.scope == s, 'scope')
    need(token(p.slot) and p.slot in SLOTS[s.row], 'slot')
    need(all(map(token, (p.subject, p.coverage, p.writer, p.transfer, p.holder, p.receipt))),
         'provenance')
    need(p.writer != p.receipt, 'self-receipt')
    need(token(p.u32) if s.row == 'N05' else p.u32 == '', 'fixed-u32')
    if p.slot == 'primary_view':
        need(p.subject == s.primary_view, 'view')


def _axes(s, pins):
    # Symbols refer to separately attested axes, never to measured values.
    if s.row == 'N05':
        need(len({p.u32 for p in pins.values()}) <= 1, 'fixed-u32')
        if 'U32' in pins:
            need(pins['U32'].subject == pins['U32'].u32, 'fixed-u32')
        levels = []
        for i in range(1, 5):
            pair = [pins[k].subject for k in (f'N1.{i}', f'N1b.{i}') if k in pins]
            need(len(set(pair)) <= 1, 'amplitude-pair')
            if pair:
                levels.append(pair[0])
        need(len(levels) == len(set(levels)), 'amplitude-alias')
    if s.row == 'N06':
        for k, j in (('N2.1', 'N2.2'), ('C.in.1', 'C.in.2')):
            if k in pins and j in pins:
                need(pins[k].subject != pins[j].subject, 'axis-alias')
    if s.row == 'N12' and all(k in pins for k in B4):
        need(pins[B4[0]].subject != pins[B4[1]].subject, 'column-alias')


def _event(row, slot):
    if row == 'N04':
        return 'ITEM_CUSTODY_ACCEPTED' if slot == 'item_custody' else 'PRODUCTION_ACCEPTED'
    if row == 'N05':
        return 'U32_ACCEPTED' if slot == 'U32' else 'NOISE_SCORE_ACCEPTED'
    if row == 'N06':
        return 'RETEST_ACCEPTED' if slot.startswith('N2.') else 'C_REFERENCE_ACCEPTED'
    if row == 'A04':
        return 'SOURCE_ACCEPTED'
    return 'EXISTING_SUMMARY_ACCEPTED'


def reconcile(scope, expected, received):
    """Match against independently established pins, separately for each row.

    expected may be partial. received must only contain named, attested slots.
    No source tokens are returned. Missing pins/receipts never prove absence.
    N12: the custodian binds the matching status5.compare field to each receipt.
    Never pass the old evidence objects, a detached dictionary or a value.
    """
    _scope(scope)
    row = scope.row
    need(type(expected) is tuple and type(received) is tuple, 'sequence')
    pins = {}
    for p in expected:
        _pin(scope, p)
        need(p.slot not in pins, 'duplicate-pin')
        pins[p.slot] = p
    _axes(scope, pins)
    seen = set()
    states = dict.fromkeys(SLOTS[row], 'UNVERIFIED')
    for r in received:
        exact(r, Receipt)
        p = r.pin
        _pin(scope, p)
        k = p.slot
        need(k not in seen, 'duplicate-receipt')
        seen.add(k)
        need(k in pins and pins[k] == p, 'binding')
        need(r.authenticated is True and r.complete is True, 'attestation')
        need(r.event == _event(row, k), 'event')
        if row == 'N12':
            need(type(r.summary_status) is str and r.summary_status in
                 ('UNVERIFIED', 'NOT_IN_NAMED_SUMMARY', 'EXISTING_VERIFIED'), 'summary-status')
            states[k] = r.summary_status
        else:
            need(r.summary_status == '', 'wrong-lane')
            states[k] = 'ADMIN_MATCH'
    return states
