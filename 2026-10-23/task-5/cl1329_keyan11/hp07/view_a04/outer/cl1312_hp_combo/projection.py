"""HP07-a04, PC only. Read an independently authenticated CL253 summary.

No counter, log, plan generation, signature, admission, output or transport.
The caller authenticates the complete ordered row sequence before projection.
Never pass a mapping keyed by item here: duplicate rows would already be lost.
"""
from types import SimpleNamespace


ITEMS = ("combo_20261006", "combo_20261007", "combo_20261008")


def _require(value):
    if not value:
        raise ValueError("HP07 LOCK")


def project(pc, plan, counter, continuation, source):
    """Return the combination argument for activation.pc_close, or raise to lock.

    pc is the pinned pc_link_r2. source is the CL253 administrative envelope
    after external authentication, separate from heldout and its ticket map.
    Each row is (item, phase, bindings, attempts, verified, closed, conflict).
    Counts describe the original operations and must never be added to heldout.
    """
    pre = pc.link(plan, counter, continuation)
    _require(source.authenticated is True)
    _require((source.run, source.grant, source.executor) ==
             (pre.run, pre.grant, pre.combo_holder))
    _require((source.pc_prelog, source.admission_sha256) ==
             (pre.pc_prelog, pre.admission_sha256))
    expected = {k: (phase, binding, n)
                for k, phase, binding, n in pc.obligations(plan)
                if k.startswith("combo_")}
    _require(tuple(expected) == ITEMS)
    rows = source.rows
    _require(type(rows) in (tuple, list) and len(rows) == len(ITEMS))
    tickets = {}
    for row in rows:
        _require(type(row) in (list, tuple) and len(row) == 7)
        item, phase, bindings, attempts, verified, closed, conflict = row
        _require(all(type(x) is str for x in (item, phase, bindings)))
        _require(item in expected and item not in tickets)
        _require(phase == "H" and expected[item] == (phase, bindings, 1))
        _require(all(type(v) is int and v == 1 for v in (attempts, verified, closed)))
        _require(conflict is False)
        # Same type and exactly the six fields compared by pc_reconcile.
        tickets[item] = SimpleNamespace(phase=phase, bindings=bindings,
                                        attempts=attempts, verified=verified,
                                        closed=closed, conflict=conflict)
    _require(set(tickets) == set(ITEMS))
    return SimpleNamespace(run=source.run, grant=source.grant, executor=source.executor,
                           authenticated=source.authenticated, tickets=tickets)


def close(activation, pc, reconciliation, plan, counter, continuation,
          heldout, source, outer, original_readback):
    """Single PC call site. Use instead of a separate pc_close call."""
    try:
        combination = project(pc, plan, counter, continuation, source)
        return activation.pc_close(pc, reconciliation, plan, counter, continuation,
                                   heldout, combination, outer, original_readback)
    except (ValueError, TypeError, KeyError, AttributeError, IndexError):
        return dict(run="HP07-a04", retry=False, state="LOCK", technical_independence=False)
