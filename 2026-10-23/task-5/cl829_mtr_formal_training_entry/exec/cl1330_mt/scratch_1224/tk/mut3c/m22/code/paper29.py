"""CL1329 candidate r2. Final table with the executed-window columns appended.
Takes the finished paper24 text and the separate executed rows. The 18 original columns
are copied through unchanged. No file or experiment access. Supersedes ..\\paper29.py.

Carried from the read: D_A, T_off, the N6 gain against C inside executed windows,
the execution count, the verified double-fallback empty-menu count and the window count.
Derived here from those and from the original columns of the same row:
  D_off = W2 - D_A            u = (T_off - D_off)/2      v = (T_off + D_off)/2
  a_A = a + u                 b_A = b - v                R_A = R + u
  absD_A = E|D| - T_off  with E|D| = 2(p+q) - W2
  absY_A = E|Y| - T_off  with E|Y| = N_A_vs_C - D_off + 2 h_N
"""
import csv
from io import StringIO
import paper23 as p
import paper24

SIGNED = ('D_A_mm', 'T_off_mm', 'D_off_mm', 'N_A_vs_C_mm', 'u_off_mm', 'v_off_mm',
          'a_A_mm', 'b_A_mm', 'R_A_mm', 'absD_A_mm', 'absY_A_mm',
          'S_acted', 'empty_double_fallback', 'windows', 'D_A_status')
TOL = 1e-6


def member(k):
    k = tuple(k)
    return 'mean' if len(k) > 1 else str(k[0])


def derive(r, cell):
    on, t_off, borrowed, acted, empty, windows = cell
    p.require(type(acted) is int and type(windows) is int and 0 <= acted <= windows)
    p.require(empty is None or (type(empty) is int and 0 <= empty <= windows - acted))
    p.require(r[3] != '' and t_off >= 0.)
    w2 = float(r[3])
    off = w2 - on
    # The seed-level checks ran with the reader's own tolerance. These repeat them on
    # the table values with a slack far below the reported precision.
    p.require(abs(off) <= t_off + TOL)
    if acted == 0:
        p.require(on == 0. and borrowed == 0.)
    u, v = (t_off - off) / 2, (t_off + off) / 2
    rest = ('',) * 5
    if all(x != '' for x in r[4:13]):
        a, b, hs, hn, pp, q, c1, c2, big_r = (float(x) for x in r[4:13])
        p.require(t_off <= min(2 * (pp - a) + off, 2 * q - off) + TOL)
        a_on, b_on = a + u, b - v
        p.require(abs(a_on + b_on - on) <= TOL)
        gross = 2 * (pp + q) - w2
        abs_y = borrowed - off + 2 * hn
        p.require(gross - t_off >= -TOL and abs_y - t_off >= -TOL)
        rest = (a_on, b_on, big_r + u, gross - t_off, abs_y - t_off)
    return (on, t_off, off, borrowed, u, v) + rest + (acted, '' if empty is None else empty,
                                                      windows, 'same_read')


def join(text, line, executed, status):
    stream = csv.reader(StringIO(text), delimiter='\t')
    head = tuple(next(stream))
    p.require(head == p.HEAD + paper24.EXTRA)
    name = p.LINES[line]
    by = {}
    for r in (executed or ()):
        p.require(len(r) == 9 and r[0] == line and r[2] == 'mm' and member(r[1]) not in by)
        by[member(r[1])] = tuple(r[3:])
    dst = StringIO()
    w = csv.writer(dst, delimiter='\t', lineterminator='\n')
    w.writerow(head + SIGNED)
    reason = status if str(status).startswith('absent:') else 'absent:not supplied'
    for r in stream:
        p.require(len(r) == len(head) and tuple(r[:2]) == name)
        cell = by.pop(r[2], None)
        if cell is None or cell[0] is None:
            w.writerow(tuple(r) + ('',) * (len(SIGNED) - 1) + (reason,))
        else:
            w.writerow(tuple(r) + derive(r, cell))
    p.require(not by)
    return dst.getvalue()


def safe(text, line, side):
    """Never withhold the original table because of the added columns."""
    executed = None if side is None else side.get('executed_mm')
    status = 'absent:no supplement' if side is None else side.get('executed_status', 'absent:not wired')
    try:
        return join(text, line, executed, status)
    except ValueError as x:
        return join(text, line, None, 'absent:' + (str(x) or 'table join'))


def t1(receiver, side):
    """DenseTNT through t1_receiver29. NDPNet through ndp_finish below: pass the
    PaperSummary.side21 mapping itself, because receiver.side keeps the 13 projected
    columns only and would drop the added keys."""
    return safe(paper24.t1(receiver), receiver.model, side)


def ndp_finish(runtime, receiver, consume):
    """NDPNet T1. Wraps the original paper_routes23.ndp_finish unchanged and hands the
    final text to consume after the primary table was received."""
    import paper_routes23
    sink = runtime.paper_summary
    inner = paper_routes23.ndp_finish(runtime, receiver)

    def finish(model, passed, rows):
        ok = inner(model, passed, rows)
        if ok is True:
            consume(t1(receiver, getattr(sink, 'side21', None)))
        return ok
    return finish


def mtr_f(points, side):
    return safe(paper24.mtr_f(points, side), 'MTR-F', side)
