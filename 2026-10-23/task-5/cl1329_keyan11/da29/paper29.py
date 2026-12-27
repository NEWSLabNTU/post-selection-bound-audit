"""CL1329 candidate. Final table with the signed executed-window columns appended.
Takes the finished paper24 text and the separate executed rows. The 18 original
columns are copied through unchanged. No file or experiment access.
"""
import csv
from io import StringIO
import paper23 as p
import paper24

SIGNED = ('D_A_mm', 'D_off_mm', 'N_A_vs_C_mm', 'S_acted', 'windows', 'D_A_status')


def member(k):
    k = tuple(k)
    return 'mean' if len(k) > 1 else str(k[0])


def join(text, line, executed, status):
    stream = csv.reader(StringIO(text), delimiter='\t')
    head = tuple(next(stream))
    p.require(head == p.HEAD + paper24.EXTRA)
    name = p.LINES[line]
    by = {}
    for r in (executed or ()):
        p.require(len(r) == 8 and r[0] == line and r[2] == 'mm' and member(r[1]) not in by)
        by[member(r[1])] = tuple(r[3:])
    dst = StringIO()
    w = csv.writer(dst, delimiter='\t', lineterminator='\n')
    w.writerow(head + SIGNED)
    reason = status if str(status).startswith('absent:') else 'absent:not supplied'
    for r in stream:
        p.require(len(r) == len(head) and tuple(r[:2]) == name)
        cell = by.pop(r[2], None)
        if cell is None or cell[0] is None:
            w.writerow(tuple(r) + ('',) * 5 + (reason,))
            continue
        on, off, borrowed, acted, windows = cell
        p.require(type(acted) is int and type(windows) is int and 0 <= acted <= windows)
        p.require(r[3] != '')
        p.close(on + off, float(r[3]))
        if acted == 0:
            p.require(on == 0.)
        w.writerow(tuple(r) + (on, off, borrowed, acted, windows, 'same_read'))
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
    return safe(paper24.t1(receiver), receiver.model, side)


def mtr_f(points, side):
    return safe(paper24.mtr_f(points, side), 'MTR-F', side)
