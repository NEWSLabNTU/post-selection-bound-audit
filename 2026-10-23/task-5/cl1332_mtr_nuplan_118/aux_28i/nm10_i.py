"""NM N10. Pure comparison of independent administrative projections, one seed at a time.

No file loader, scoring, thresholds, launch or authorization. A token denotes a
scoped document item, not a physical filename, digest of array bytes or row.
The caller has to authenticate the source and coverage of each projection.
"""
from dataclasses import dataclass, fields
from typing import Optional, Tuple

SEEDS = ("06", "07", "08")
USES = ("noise_score", "noise_impact")
GATES = {"N1": "R", "N2": "V"}
FAMILIES = ("N1", "N1b", "N2")


@dataclass(frozen=True)
class Scope:
    domain: str
    seed: str
    batch: str
    weights: str
    inputs: str
    view: str
    window_order: str      # original authenticated support, not scheduling order
    noise_rank: str        # noise draw order is a separate binding
    main_reference: str    # comparison anchor only, never a noise receipt


@dataclass(frozen=True)
class Item:
    name: str
    family: str
    amplitude: str         # ZERO or POS; name binds registered variant
    coverage: str          # expected windows, actions, draw slots and actual tails


@dataclass(frozen=True)
class Register:
    scope: Scope
    key: str
    applicable: Optional[bool]
    uses: Tuple[str, ...]
    inventory: Tuple[Item, ...]


@dataclass(frozen=True)
class Main:
    seed: str
    reference: str
    reserved: Tuple[str, ...]    # authenticated disallowed order/receipt identities


@dataclass(frozen=True)
class Order:
    scope: Scope
    register: str
    kind: str
    key: str
    inventory: Tuple[Item, ...]


@dataclass(frozen=True)
class Member:
    scope: Scope
    item: Item
    source: str
    evidence: str
    readback: Optional[bool]
    complete: Optional[bool]


@dataclass(frozen=True)
class Production:
    scope: Scope
    order: str
    kind: str
    key: str
    exit_ok: Optional[bool]
    accepted: Optional[bool]
    members: Tuple[Member, ...]


@dataclass(frozen=True)
class Gate:
    scope: Scope
    production: str
    item: str
    evidence: str          # exact zero member of the accepted batch
    rule: str
    passed: Optional[bool] # pre-existing verdict only, never recomputed here


@dataclass(frozen=True)
class Permit:
    scope: Scope
    register: str
    production: str
    kind: str
    key: str
    uses: Tuple[str, ...]
    positive: Tuple[str, ...]  # ordered by registration, not receive order


@dataclass(frozen=True)
class Delivery:
    scope: Scope
    permit: str
    production: str
    kind: str
    key: str
    uses: Tuple[str, ...]
    positive: Tuple[str, ...]
    accepted: Optional[bool]


@dataclass(frozen=True)
class Review:
    code: str
    @property
    def may_execute(self):
        return False


def _id(x):
    return type(x) is str and x != "" and x == x.strip()


def _ids(xs):
    return (type(xs) is tuple and bool(xs) and all(_id(x) for x in xs)
            and len(set(xs)) == len(xs))


def _same(candidate, expected):
    return type(candidate) is Scope and candidate == expected


def _flag(value, label):
    if value is None:
        return Review("PENDING_" + label)
    if value is not True:
        return Review("STOP_" + label if value is False else "BAD_" + label)
    return None


def review_nm10(seed, use, reg, main, order=None, production=None,
                gates=None, permit=None, delivery=None):
    """An absent prerequisite is not evidence of a failure or of inapplicability."""
    if type(seed) is not str or seed not in SEEDS or type(use) is not str or use not in USES:
        return Review("BAD_TARGET")
    if reg is None:
        return Review("PENDING_REGISTER")
    if type(reg) is not Register or not _id(reg.key):
        return Review("BAD_REGISTER")
    s = reg.scope
    if (type(s) is not Scope or not all(_id(getattr(s, f.name)) for f in fields(Scope))
            or s.domain != "MTR/nuPlan/dev" or s.seed != seed):
        return Review("BAD_SCOPE")
    if reg.applicable is False:
        return Review("OUTSIDE_REGISTER")
    if reg.applicable is not True:
        return Review("PENDING_APPLICABILITY" if reg.applicable is None else "BAD_APPLICABILITY")
    if not _ids(reg.uses) or not set(reg.uses) <= set(USES) or use not in reg.uses:
        return Review("BAD_USE")
    inv = reg.inventory
    if type(inv) is not tuple or not inv:
        return Review("PENDING_INVENTORY" if inv is None or inv == () else "BAD_INVENTORY")
    if (not all(type(i) is Item and _id(i.name) and _id(i.coverage)
                and i.family in FAMILIES and i.amplitude in ("ZERO", "POS") for i in inv)
            or not _ids(tuple(i.name for i in inv))):
        return Review("BAD_INVENTORY")
    zeros = {i.name: i.family for i in inv if i.amplitude == "ZERO"}
    positive = tuple(i.name for i in inv if i.amplitude == "POS")
    if not positive or not zeros or any(f not in GATES for f in zeros.values()):
        return Review("BAD_INVENTORY")
    # N07 is evidence for seed 06 only. No count is borrowed by another seed.
    if seed == "06" and (sorted(zeros.values()) != ["N1", "N2"] or len(positive) != 4):
        return Review("BAD_06_SCOPE")
    if main is None:
        return Review("PENDING_MAIN_BOUNDARY")
    if (type(main) is not Main or main.seed != seed or main.reference != s.main_reference
            or not _ids(main.reserved)):
        return Review("BAD_MAIN_BOUNDARY")
    used = set(main.reserved) | {s.main_reference}

    def fresh(key):
        if not _id(key) or key in used:
            return False
        used.add(key)
        return True

    if not fresh(reg.key):
        return Review("NOT_SEPARATE")
    if order is None:
        return Review("PENDING_ORDER")
    if (type(order) is not Order or order.kind != "noise_production"
            or not _same(order.scope, s) or order.register != reg.key or order.inventory != inv):
        return Review("BAD_ORDER")
    if not fresh(order.key):
        return Review("NOT_SEPARATE")
    if production is None:
        return Review("PENDING_PRODUCTION")
    p = production
    if (type(p) is not Production or not _same(p.scope, s)
            or p.kind != "noise_readback" or p.order != order.key):
        return Review("BAD_PRODUCTION")
    if not fresh(p.key):
        return Review("NOT_SEPARATE")
    failed = _flag(p.exit_ok, "EXIT") or _flag(p.accepted, "READBACK")
    if failed:
        return failed
    if type(p.members) is not tuple or len(p.members) != len(inv):
        return Review("BAD_COVERAGE")
    expected = {i.name: i for i in inv}
    seen = {}
    for m in p.members:
        if (type(m) is not Member or type(m.item) is not Item or not _id(m.item.name)
                or m.item.name in seen or m.item != expected.get(m.item.name)
                or not _same(m.scope, s) or m.source != "noise"):
            return Review("BAD_COVERAGE")
        if not fresh(m.evidence):
            return Review("NOT_SEPARATE")
        seen[m.item.name] = m.evidence
        failed = _flag(m.readback, "MEMBER_READBACK") or _flag(m.complete, "COMPLETE")
        if failed:
            return failed
    if gates is None:
        return Review("PENDING_ZERO")
    if type(gates) is not tuple:
        return Review("BAD_ZERO")
    checked = set()
    for g in gates:
        if (type(g) is not Gate or not _id(g.item) or g.item not in zeros
                or g.item in checked or not _same(g.scope, s) or g.production != p.key
                or g.evidence != seen[g.item] or g.rule != GATES[zeros[g.item]]):
            return Review("BAD_ZERO")
        failed = _flag(g.passed, "ZERO")
        if failed:
            return failed
        checked.add(g.item)
    if checked != set(zeros):
        return Review("PENDING_ZERO")
    if permit is None:
        return Review("PENDING_NOISE_PERMIT")
    ids = tuple(seen[k] for k in positive)
    if (type(permit) is not Permit or not _same(permit.scope, s)
            or permit.register != reg.key or permit.production != p.key
            or permit.kind != "noise_only" or not _ids(permit.uses)
            or not set(permit.uses) <= set(reg.uses) or use not in permit.uses
            or permit.positive != ids):
        return Review("BAD_PERMIT")
    if not fresh(permit.key):
        return Review("NOT_SEPARATE")
    if delivery is None:
        return Review("PENDING_SCORE_RECEIPT")
    d = delivery
    if (type(d) is not Delivery or not _same(d.scope, s)
            or d.permit != permit.key or d.production != p.key or d.kind != "noise_scores"
            or not _ids(d.uses) or not set(d.uses) <= set(permit.uses) or use not in d.uses
            or d.positive != ids):
        return Review("BAD_DELIVERY")
    if not fresh(d.key):
        return Review("NOT_SEPARATE")
    return _flag(d.accepted, "SCORE_RECEIPT") or Review("STRUCTURE_ONLY")
