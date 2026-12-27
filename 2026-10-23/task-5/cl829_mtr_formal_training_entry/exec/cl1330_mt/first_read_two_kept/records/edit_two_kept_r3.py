"""Third step of the change of 2026-12-25, after the second review: what is said about the three records of staged_r11.LOOSE, no rule of the read. Every place is found exactly once or nothing is written.
Usage: edit_two_kept_r3.py <folder with code and watch>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
EDITS = {
    'code/seed41.py': [
        ("decide nothing. If another one does not: F_differs, accept (the first F, without C)",
         "decide nothing, live and at a closing. If another one does not: F_differs, accept (the first F, without C)"),
        ("""C broke off. Asks until a person lets the seed go without it, or a stage given again has C and the same F: (its state, None) or
        (None, the order).""", """C broke off. Asks until a person lets the seed go without it, or a stage given again has C and the same F, those in staged.LOOSE
        apart: (its state, None) or (None, the order)."""),
        ("**(dict(counts='the F sealed first, without C') if state == 'F_differs' else {}))", "**(dict(counts='the F sealed first, without C') if state == 'F_differs' or self.differs else {}))"),
        ("state='stage over, F as before', open=staged.unfinished(out), C='sealed')", "state='stage over, the registered F as before', open=staged.unfinished(out), C='sealed', differs=self.differs)"),
        ("only if it has the product of C and the same F. Where their F differ, 'differs' names it.", "only if it has the product of C and the same F, those in staged.LOOSE apart. Where their F differ, 'differs' names it."),
        ("""    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if x.get(a)}
""", """    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if (weighs(x[a]) if a == 'differs' and a in x else x.get(a))}
"""),
    ],
    'code/check_records42.py': [
        ("which input S_donor chose where it acted; the values of F_gain where S did not act and its largest shift;",
         "which input S_donor chose where it acted; the values of F_gain but the one at the place S chose where it acted (the others only within the largest shift its header tells), and that shift;"),
        ("for p in Path(x).iterdir() if p.is_file() and not re.fullmatch(r'(F|C|F_decision|F_gain|F_pick|%s)(_\\d+)?' % '|'.join(ALL), p.name)})",
         "for p in Path(x).iterdir() if not re.fullmatch(r'(F|C|F_decision|F_gain|F_pick|%s)(_\\d+)?' % '|'.join(ALL), p.name) and p.is_file()})"),
        ("'its values are compared with nothing, F_product or F_statistics is not there'", "'its values are compared with nothing, F_product or F_statistics is not there or was refused'"),
        ("held.append(who + 'S acted in no window, so no value is compared with W1')", "held.append(who + 'no value could be compared with W1')"),
        ("bad.append(who + 'in %d of %d windows where S acted, its gain at the place S chose is not W1' % (off.sum(), len(at)))", "bad.append(who + 'its gain at the place S chose is not W1')"),
        ("'its number of draws is compared with nothing, F_projection is not there'", "'its number of draws is compared with nothing, F_projection is not there or was refused'"),
    ],
    'watch/look41.py': [
        ("What the acceptance says about F_decision, F_gain and F_pick is printed for each seed; it is no event and does not keep the next seed from starting, but it is told to the owner.",
         "F_gain and F_pick refuse nothing, F_decision only when it is absent. That one of the three is absent, not to be used or came out otherwise in a stage given again is printed for each seed;\n"
         "it is no event and does not keep the next seed from starting, but it is told to the owner. Only names are printed: why it is so may say something about the labels. A F_decision that is\n"
         "there and wrong refuses F like any other record."),
        ("BESIDE = tuple('HELD ' + x + y for x in ('', 'NOT TO BE USED, ') for y in ('F_decision', 'F_gain', 'F_pick'))      # three records that refuse nothing",
         "LOOSE = ('F_decision', 'F_gain', 'F_pick')                # as in staged_r11: no stage and no person waits for them\n"
         "BESIDE = {'HELD %s%s' % x: '%s is %s' % y for a in LOOSE for x, y in ((('', a + ': absent'), (a, 'absent')), (('NOT TO BE USED, ', a + ': '), (a, 'NOT TO BE USED')))}"),
        ("            lines += ['seed %s: %s   <- TELL THE OWNER, no reason to stop' % (s, w[5:]) for w in said if w.startswith(BESIDE)]\n",
         "            lines += ['seed %s: %s   <- TELL THE OWNER, no reason to stop' % (s, y) for x, y in BESIDE.items() if any(w.startswith(x) for w in said)]\n"),
        ("            last = last if last.exists() else None\n",
         "            last = last if last.exists() else None\n"
         "            lines += ['seed %s: %s came out otherwise in the stage given again   <- TELL THE OWNER, no reason to stop' % (s, y) for y in h.get('differs', []) if y in LOOSE]\n"),
    ],
}
new = {}
for f, pairs in EDITS.items():
    t = (R / f).read_bytes().decode('utf-8')
    for a, b in pairs:
        if t.count(a) != 1:
            sys.exit('%s: %d times: %s' % (f, t.count(a), a[:90]))
        t = t.replace(a, b)
    new[f] = t
for f, t in new.items():
    (R / f).write_bytes(t.encode('utf-8'))
    print(f, len(EDITS[f]), 'places')
