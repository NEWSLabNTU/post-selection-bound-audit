"""W10: in-memory, toy keys only. No production input, scoring or authority.

Positions are local to the given synthetic vectors. An original U32 token
identifies an entire supplied row and its interval. It is never a draw rule.
"""
from typing import NamedTuple


class U32(NamedTuple):
    window: str
    row: str
    interval: str


class Window(NamedTuple):
    name: str
    final: bool
    L: int
    slots: tuple          # supplied order of non-ego occupants
    outside: tuple        # supplied K31 outside order
    common: tuple         # ordered native / D / R projection of toy T1
    original: object      # independent U32 reference for a matched window


class Menu(NamedTuple):
    window: str
    n1: tuple             # ordered ("N1", slot token, draw index)
    n1b: tuple            # ordered ("N1b", global draw index)
    n2_0: tuple           # T3 arm at original N2 index 0
    n2_1: tuple           # T3 arm at original N2 index 1


class Head(NamedTuple):
    role: str
    positions: tuple


class Match(NamedTuple):
    original_window: int
    name: str
    n1: Head
    n1b: Head
    u32_position: int
    u32: U32


class Mismatch(ValueError):
    """Reports a field category, never an input key."""


def _need(condition, code):
    if not condition:
        raise Mismatch(code)


def _symbol(x):
    return type(x) is str and x.startswith("toy:") and x[4:].isascii() and x[4:].isalnum()


def _equal(actual, expected):
    # A boolean must not replace an integer index in an otherwise equal tuple.
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, tuple):
        return len(actual) == len(expected) and all(
            _equal(a, b) for a, b in zip(actual, expected))
    return type(expected) in (str, int) and actual == expected


def _n2(w, p):
    # This is a physical key set. Its order comes from the supplied common
    # comparison vector, never from a set, lexicographic sort or a new roster.
    legal = {("S0",)}
    legal.update(("D", s) for s in w.slots)
    legal.update(("R", s, o) for s in w.slots for o in w.outside)
    _need(type(w.common) is tuple and len(w.common) == len(legal)
          and all(type(k) is tuple and all(type(x) is str for x in k)
                  for k in w.common) and set(w.common) == legal, "reference_actions")
    for code, keys in (("N2_0", p.n2_0), ("N2_1", p.n2_1)):
        _need(_equal(keys, w.common), code)


def _heads(w, p):
    # Check the supplied toy coordinate system before mapping its positions.
    # The K31 slot identity is supplied, not a freshly sorted action ID.
    _need(_equal(p.n1, tuple(("N1", s, q) for s in w.slots
                             for q in range(w.L))), "N1_keys")
    _need(_equal(p.n1b, tuple(("N1b", q) for q in range(31*w.L))), "N1b_keys")
    per_slot = tuple(i*w.L + q for i in range(31) for q in range(32))
    pooled = tuple(range(992))
    return Head("N1", per_slot), Head("N1b", pooled)


def match(windows, menus, original_u32):
    """Return fixed-candidate matches in input order, without renumbering.

    Both N2 arms are checked across the supplied toy envelope before
    restricting the head comparison. The U32 vector has its own given order.
    """
    _need(type(windows) is tuple and type(menus) is tuple and
          len(windows) == len(menus), "window_scope")
    _need(type(original_u32) is tuple, "U32_source")
    pointers = {}
    for pos, row in enumerate(original_u32):
        _need(type(row) is U32 and all(_symbol(x) for x in row)
              and row.window not in pointers, "U32_source")
        pointers[row.window] = (pos, row)

    seen = set()
    matches = []
    for i, (w, p) in enumerate(zip(windows, menus)):
        _need(type(w) is Window and type(p) is Menu and _symbol(w.name)
              and w.name not in seen and _equal(p.window, w.name), "window_order")
        seen.add(w.name)
        _need(type(w.final) is bool and type(w.L) is int and w.L >= 0
              and type(w.slots) is tuple and type(w.outside) is tuple
              and len(w.slots) == 31 and len(w.outside) == w.L
              and all(_symbol(o) for o in w.slots+w.outside)
              and len(set(w.slots+w.outside)) == 31+w.L, "roster")
        _n2(w, p)
        if not w.final or w.L < 32:
            continue
        _need(w.name in pointers and type(w.original) is U32, "U32_missing")
        pos, row = pointers[w.name]
        _need(_equal(w.original, row), "U32_identity")
        n1, n1b = _heads(w, p)
        matches.append(Match(i, w.name, n1, n1b, pos, row))
    return tuple(matches)


def compare(reference, proposed):
    """Compare two toy projections by role and index, not by count."""
    _need(type(reference) is tuple and type(proposed) is tuple
          and len(reference) == len(proposed), "support")
    for a, b in zip(reference, proposed):
        _need(type(a) is Match and type(b) is Match
              and _equal((b.original_window, b.name), (a.original_window, a.name)),
              "support")
        _need(_equal(b.n1, a.n1), "N1_positions")
        _need(_equal(b.n1b, a.n1b), "N1b_positions")
        _need(_equal((b.u32_position, b.u32), (a.u32_position, a.u32)),
              "U32_positions")
    return "TOY_INDEX_MATCH"
