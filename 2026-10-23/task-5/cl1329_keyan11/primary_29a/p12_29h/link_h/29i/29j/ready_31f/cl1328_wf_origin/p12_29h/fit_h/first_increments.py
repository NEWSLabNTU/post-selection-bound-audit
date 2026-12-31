"""In-memory projection for a holder-authorized first-read wf_site_l.Cursor.

The holder binds the original seed commit and fields before providing the
cursor. No opener, fitting, result persistence or 29L dispatch here.
"""
from math import isfinite

from ..wire29h import SEEDS, need


def first_increments(cursor, *, tag, cell):
    """Return full-axis signed mm increments, never substitute a fitted arm.

    Use the holder's single verified buffer. No private action vector, target,
    fitted parameter, speed, or per-window gate is decoded.
    """
    c = cursor
    names = tuple(s[-2:] for s in SEEDS)
    need(cell.name == "Wayformer" and tag in names, "WF_FIRST_VIEW")
    j = names.index(tag)
    rows, axis = cell.records[j], cell.keys
    n = len(axis)
    need(n == len(rows) and n > 0, "WF_FIRST_AXIS")
    for part in c.sequence(b't', 12):
        if part == 0:
            seed = c.scalar()
            need(type(seed) is int and seed == int(SEEDS[j]), "WF_FIRST_SEED")
        elif part == 3:
            for key in c.selected((b'gate', b'duals')):
                if key == b'gate':
                    for _ in c.selected((b'pass',)):
                        need(c.scalar() is True, "WF_FIRST_GATE")
                else:
                    # ingress_r3.first_seed -> SeedSink -> three.compact -> dual.one.
                    for i in c.sequence(size=3):
                        if i == 2:
                            tol_mm = c.scalar()
                            need(type(tol_mm) in (int, float) and isfinite(tol_mm)
                                 and tol_mm >= 0, "WF_FIRST_TOL")
                        else:
                            c.skip()
        elif part == 10:
            layout = c.layout(n, 18)
        elif part == 11:
            for i in c.sequence(b't', n):
                key, length = c.b7row(False)
                need(key == axis[i] == rows[i].key and
                     31 * length == len(rows[i].positions), "WF_FIRST_ROW")
        else:
            c.skip()
    need(c.pos == c.end and c.block == len(c.raw), "WF_FIRST_END")
    # wf16/contrast.keep, zero-based. C is the ungated arm, not the baseline.
    gain_mm = {}
    for arm, col in (("S", 2), ("CG", 1), ("N6", 12), ("C", 0)):
        values = c.column(layout, col, n)
        values.setflags(write=False)
        gain_mm[arm] = values
    return dict(tag=tag, axis=axis, gain_mm=gain_mm, tol_mm=tol_mm)
