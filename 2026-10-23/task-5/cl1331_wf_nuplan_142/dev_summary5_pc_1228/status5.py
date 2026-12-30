"""Item 5. Custodian-side comparison of attestations only, no reader, no values, no CLI.
The caller verifies authenticity and original permissions in the holding domain.
An unbound slot is never a claim of absence. Never returns source identities.
"""
from dataclasses import dataclass

DOMAIN = ('Wayformer', 'nuPlan', 'development')
PLAN = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
FIELDS = ('B4_SAME_FIRST', 'B4_PAIRED_DIFFERENCE')
KINDS = ('maximum-over-original-first-preserving-replacements',
         'replacement-vs-same-first-original-paired-vehicle-day-difference-band')
DIRECTIONS = ('ordinary-minus-same', 'same-minus-ordinary')


class Stop(Exception):
    pass


def check(condition, name):
    if not condition:
        raise Stop(name)


@dataclass(frozen=True)
class Pin:
    field: str
    domain: tuple
    plan: str
    meaning: str
    direction: str
    owner: str
    original_receipt: str
    source_version: str
    source_column: str
    member_support: str
    metric_weights: str
    location_inside_domain: str
    original_pairing: str = ''


@dataclass(frozen=True)
class Evidence:
    source: Pin
    present: bool
    # Only the already signed original pairing identity if a band is present.
    vehicle_day_pairing: str


def compare(allowed, observed, *, holder, purpose, authorized, pure, actual_exit, complete):
    """Allowed bindings are independent from observations. No read or reduction.
    Call only on already authenticated administrative envelopes. These checks
    do not authenticate a caller, provide access, or establish actual exit.
    """
    check(purpose == 'existing-summary-only', 'scope')
    check(authorized is True and pure is True, 'access')
    check(type(actual_exit) is int and actual_exit == 0 and complete is True, 'exit')
    check(type(allowed) is dict and type(observed) is dict and set(allowed) <= set(FIELDS)
          and set(allowed) == set(observed), 'columns')
    reply = {}
    for i, field in enumerate(FIELDS):
        if field not in allowed:
            reply[field] = 'UNVERIFIED'
            continue
        pin, seen = allowed[field], observed[field]
        check(type(pin) is Pin and type(seen) is Evidence and type(seen.source) is Pin, 'record')
        check(pin.domain == DOMAIN and pin.plan == PLAN, 'development')
        check(pin.field == field and pin.meaning == KINDS[i], 'definition')
        check(pin.direction in (DIRECTIONS if i else ('original',)), 'direction')
        check(type(pin.original_pairing) is str and (i or pin.original_pairing == ''), 'pair role')
        check(all(type(s) is str and s.strip() for s in (
            pin.owner, pin.original_receipt, pin.source_version, pin.source_column,
            pin.member_support, pin.metric_weights, pin.location_inside_domain)), 'provenance')
        check(pin.owner == holder, 'custodian')
        check(pin == seen.source, 'source')
        check(type(seen.present) is bool, 'presence')
        if i and seen.present:
            check(type(seen.vehicle_day_pairing) is str and seen.vehicle_day_pairing.strip()
                  and seen.vehicle_day_pairing == pin.original_pairing,
                  'pairing')
        else:
            check(seen.vehicle_day_pairing == '', 'unexpected pairing')
        reply[field] = 'EXISTING_VERIFIED' if seen.present else 'NOT_IN_NAMED_SUMMARY'
    if len(allowed) == 2:
        one, two = (allowed[f] for f in FIELDS)
        check((one.member_support, one.metric_weights) == (two.member_support, two.metric_weights),
              'same support')
        check((one.location_inside_domain, one.source_column) !=
              (two.location_inside_domain, two.source_column), 'aliased columns')
    return reply
