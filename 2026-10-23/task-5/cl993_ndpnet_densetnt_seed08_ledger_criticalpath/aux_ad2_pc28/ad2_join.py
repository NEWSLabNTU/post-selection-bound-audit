"""W09 / W10, AD2. Closed toy vocabulary. No reader, I/O or authority.

The tokens denote independently attested identities, not data or digests.
Labels alpha, beta and gamma stand for the three registered positions.
The common comparison map is separate from the perturbation draw menus.
"""
from typing import NamedTuple

MODEL = "toy:DenseTNT"
SEEDS = ("toy:alpha", "toy:beta", "toy:gamma")
# C146 K2/T3, check_pos.py:12. Method-local original index, never
# an ordinal assigned after filtering. N1b is not an index of N1.
ARMS = (("N1", "0"), ("N1b", "0"), ("N2", "0"), ("N2", "1"))
OK = "SYNTHETIC_MATCH_ONLY"


class Gate(NamedTuple):
    model: str
    seed: str
    proof: str
    passed: bool


class Product(NamedTuple):
    model: str
    seed: str
    method: str
    index: str
    seal: str
    members: tuple
    source: tuple
    menu: str


class Common(NamedTuple):
    # Only the T1-comparable projection. Tokens stand for ordered identities.
    scenario: str
    roster: str
    actions: tuple
    u32: tuple
    interval: str


class Main(NamedTuple):
    seed: str
    source: tuple
    complete: bool
    usable: bool
    rows: tuple


class Comparison(NamedTuple):
    seed: str
    source: tuple
    rows: tuple


class Example(NamedTuple):
    fixture: str
    target: str
    gates: tuple
    products: tuple
    main: tuple
    comparison: Comparison
    requires_curve: bool


# Independent fixed symbols. Nothing here is supplied by a candidate.
def _b(seed):
    return ("toy:formal-B", "toy:anchor:" + seed, "toy:weight:" + seed)


def _rows():
    # One wide and one narrow symbolic window. U32 belongs only to the
    # wide one. These are opaque letters, not a draw or a numeric interval.
    return (
        Common("toy:west", "toy:order-w", ("toy:S0", "toy:D:x", "toy:R:x:z"),
               tuple("toy:u:" + c for c in "abcdefghijklmnopqrstuvwxyzABCDEF"),
               "toy:original-interval"),
        Common("toy:east", "toy:order-e", ("toy:S0", "toy:D:y"), (), "toy:na"),
    )


def _same(x, y):
    """Strict equality on a fixed tree of plain symbols and ordered tuples."""
    if type(x) is not type(y):
        return False
    if type(y) is tuple or type(y) is Common:
        return len(x) == len(y) and all(_same(a, b) for a, b in zip(x, y))
    return type(x) is str and x == y


def check_synthetic(case):
    """Return a fixed test label only. No interpretation or release decision."""
    if type(case) is not Example or not _same(case.fixture, "toy:AD2"):
        return "fixture"
    if type(case.target) is not str or case.target not in SEEDS:
        return "target"
    if case.requires_curve is not False:
        return "curve_dependency"

    # Every model gate receipt is needed, independent of which seed is usable.
    needed = set(SEEDS)
    if type(case.gates) is not tuple:
        return "gate_set"
    for g in case.gates:
        if (type(g) is not Gate or not _same(g.model, MODEL)
                or type(g.seed) is not str or g.seed not in needed):
            return "gate_identity"
        if g.passed is not True or not _same(g.proof, "toy:model-pass:" + g.seed):
            return "model_pass"
        needed.remove(g.seed)
    if needed:
        return "gate_set"

    # An inventory may be listed in any order. Missing, duplicated and
    # substituted keys cannot cancel one another. Each symbolic seal binds
    # a nonempty member list and the seed-specific branch of formal B.
    remaining = {(s, m, i) for s in SEEDS for m, i in ARMS}
    if type(case.products) is not tuple:
        return "inventory"
    for p in case.products:
        if type(p) is not Product or not _same(p.model, MODEL):
            return "product_model"
        key = (p.seed, p.method, p.index)
        if not all(type(k) is str for k in key) or key not in remaining:
            return "product_key"
        remaining.remove(key)
        tag = ":".join(key)
        if not _same(p.seal, "toy:sealed:" + tag):
            return "seal"
        if not _same(p.members, ("toy:piece:" + tag,)):
            return "membership"
        if not _same(p.source, _b(p.seed)):
            return "product_B"
        if not _same(p.menu, {"N1":"toy:slot-draws", "N1b":"toy:joint-draws",
                              "N2":"toy:S0+D+R"}[p.method]):
            return "arm_menu"
    if remaining:
        return "inventory"

    # Only the proposed seed must have completed, usable T1 here.
    # Non-target main records may be absent. No all-seed conclusion follows.
    if type(case.main) is not tuple:
        return "main_identity"
    seen = set()
    target = None
    for row in case.main:
        if (type(row) is not Main or type(row.seed) is not str
                or row.seed not in SEEDS or row.seed in seen):
            return "main_identity"
        seen.add(row.seed)
        if row.seed == case.target:
            target = row
    if target is None:
        return "main_identity"
    if target.complete is not True:
        return "main_incomplete"
    if target.usable is not True:
        return "main_unusable"
    if not _same(target.source, _b(case.target)):
        return "main_B"
    if not _same(target.rows, _rows()):
        return "main_keys"
    joined = case.comparison
    if type(joined) is not Comparison or not _same(joined.seed, case.target):
        return "comparison_seed"
    if not _same(joined.source, target.source):
        return "comparison_B"
    if type(joined.rows) is not tuple or len(joined.rows) != len(target.rows):
        return "comparison_scope"
    for a, b in zip(joined.rows, target.rows):
        if type(a) is not Common or not _same(a.scenario, b.scenario):
            return "scenario_order"
        if not _same(a.roster, b.roster) or not _same(a.actions, b.actions):
            return "action_keys"
        if not _same(a.u32, b.u32) or not _same(a.interval, b.interval):
            return "U32"
    return OK
