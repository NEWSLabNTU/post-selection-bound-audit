"""Research 11, CL1329 r2. CANDIDATE, not installed, not registered, issues nothing.
Parent-side projection, hand-over and exit status for the MTR formal-F main read.
In memory only. It reads no stream and holds no read right: the authenticated parent
that owns the read calls three.collect itself and passes the result here.

Main table: the eight registered columns of dual.COLUMNS, point and band, per passing
seed and jointly, exactly as report['decomposition'] holds them, together with the
grade that joint.summarize already assigned to the registered endpoints. Nothing is
recomputed and nothing is dropped. The certificate batch C never enters this table.
Supplement: paper29.mtr_f on the original W2 points and report['gain24'].

Order: the main table is handed over first. A failure while building or handing over
the supplement leaves the main table delivered and is reported by the exit status. It
never asks for a second read.
"""
import csv
from io import StringIO

EXIT_DONE, EXIT_ARCHIVE_ONLY, EXIT_MAIN_REFUSED, EXIT_SUPPLEMENT_ABSENT = 0, 3, 4, 5
GRADED = ('W4', 'W2', 'W1', 'W3')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def main_table(internal, columns):
    ok = tuple(internal['passers'])
    need(len(columns) == 8 and len(set(columns)) == 8, 'eight registered columns')
    dec = internal['decomposition']
    need(set(dec['per']) == set(ok), 'passing seeds')
    head = ['line', 'member', 'unit']
    for name in columns:
        head += [name + '_mm', name + '_lower_mm', name + '_upper_mm']
    head += ['state_' + k for k in GRADED] + ['Delta_mm', 'm_mm']
    rows = []

    def row(member, cells, graded):
        need(set(cells) == set(columns), 'column set')
        out = ['MTR-F', member, 'mm']
        for name in columns:
            v = cells[name]
            need(len(v) == 3, 'point and band')
            out += [repr(float(x)) for x in v]
        return out + graded

    blank = [''] * (len(GRADED) + 2)
    for s in ok:
        rows.append(row(str(s), dec['per'][s], blank))
    if len(ok) >= 2:
        need(dec['joint'] is not None, 'joint row')
        states = []
        for k in GRADED:
            e = internal['endpoint'][k]
            states.append('' if e is None or e['state'] is None else e['state'])
        rows.append(row('joint', dec['joint'],
                        states + [repr(float(internal['Delta'])), repr(float(internal['m']))]))
    dst = StringIO()
    w = csv.writer(dst, delimiter='\t', lineterminator='\n')
    w.writerow(head)
    w.writerows(rows)
    return dst.getvalue()


def supplement(internal, paper29):
    ok = tuple(internal['passers'])
    w2 = internal['endpoint']['W2']
    points = {(s,): w2['per'][s][0] for s in ok}
    if len(ok) >= 2:
        points[ok] = w2['joint'][0]
    return paper29.mtr_f(points, internal['gain24'])


def close(result, columns, paper29, sink):
    """result is the object three.collect returned. sink offers receive_primary_once(text)
    and receive_supplement_once(text), each usable once. Returns (exit status, note)."""
    internal = result.internal
    if not internal['passers']:
        return EXIT_ARCHIVE_ONLY, 'no seed passed its gate, archive only'
    main = main_table(internal, tuple(columns))
    if sink.receive_primary_once(main) is not True:
        return EXIT_MAIN_REFUSED, 'main table not received'
    try:
        text = supplement(internal, paper29)
        ok = sink.receive_supplement_once(text) is True
        note = 'supplement not received'
    except Exception as e:
        ok, note = False, 'supplement absent: ' + (str(e) or type(e).__name__)
    return (EXIT_DONE, 'main and supplement received') if ok else (EXIT_SUPPLEMENT_ABSENT, note)
