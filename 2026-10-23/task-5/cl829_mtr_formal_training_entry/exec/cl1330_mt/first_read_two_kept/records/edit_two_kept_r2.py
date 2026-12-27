"""What the independent review of 2026-12-25 asked for, on top of edit_two_kept.py. Every place is replaced exactly once or nothing is written.
Usage: edit_two_kept_r2.py <code folder>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
OLD_PICK = "place among the replacements of the menu of the window, first of equal ones, for each donor pseudo-target of item 12a; -1 = none better than S0, none drawn, or none to replace"
NEW_PICK = "draws = how many donors item 12a drew for the window; pick = " + OLD_PICK
EDITS = {
    'kept43.py': [
        ('"""Two more private records of a seed, made after F_product is sealed and while', '"""Two more private records of a seed, made after F_product has been tried and while'),
        ("  F_pick   draws         per window the donors item 12a drew, 20 or none\n", "  F_pick   draws         per window how many donors item 12a drew, 20 or 0; the donors themselves are not kept\n"),
        ("Neither holds a truth, an error vector or an error per frame. With the F journal F_gain says as much about the truth as the journal does: it is guarded like the labels.\n",
         "Neither holds a truth, an error vector or an error per frame. Both are guarded like the labels: F_gain says as much about the truth as the F journal does, and each pick says to\n"
         "which side the error of the donor points, also for a window whose truth the journal does not give away.\n"),
        ("               F_pick='" + OLD_PICK + "')", "               F_pick='" + NEW_PICK + "')")],
    'SHAPES42.txt': [("F_pick\tmeaning\ttext " + OLD_PICK + "\n", "F_pick\tmeaning\ttext " + NEW_PICK + "\n")],
    'staged_r11.py': [
        ("                private, made after the records above and those below that begin with F, not opened by the joint step\n",
         "                private, made after the records above and those below that begin with F have been tried, not opened by the joint step\n"),
        ("joint process, with the state of C as it was. No per-window placebo value, truth or error vector is written.\n",
         "joint process, with the state of C as it was. No gain of a placebo, no truth and no error vector is written; F_pick says which replacement won for\neach window and draw.\n"),
        ("""    try:                       # a fault of the supplement leaves the main table alone; paper29 then leaves its cells blank and check_extra42 names them
        report['gain24']=three.attach_executed(dict(report,gain24=fitted24.after_joint(products,report,ids)),products,executed)
    except Exception as e:
        report['gain24']=None
        report['gain24_failure']=type(e).__name__
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C={},certificate_failed=fail)
""", """    side=fault=None            # a fault of the supplement leaves the main table alone; paper29 then leaves its cells blank and check_extra42 names them
    try:
        side=fitted24.after_joint(products,report,ids)
        side=three.attach_executed(dict(report,gain24=side),products,executed)
    except Exception as e:     # what the first of the two gave stays; joint41 says class and places
        fault=e
        if side is not None:side=dict(side,executed_mm=None,executed_status='absent:'+type(e).__name__)
    report['gain24']=side
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C={},certificate_failed=fail,supplement_fault=fault)
""")],
    'joint41.py': [
        ("    c.say(step='joint', state='written', status=rc, note=note, attempt=k)\n",
         "    lost = {} if result.supplement_fault is None else dict(supplement=c.fault(result.supplement_fault))      # the main table is there; what of the supplement is blank the acceptance names\n"
         "    c.say(step='joint', state='written', status=rc, note=note, attempt=k, **lost)\n"),
        ("    c.whole(r.path('JOINT', 'step', k), wire(dict(release=rel.sha, folder=str(folder), status=rc, note=note, pins=pins, acceptance=p.returncode,\n",
         "    c.whole(r.path('JOINT', 'step', k), wire(dict(lost, release=rel.sha, folder=str(folder), status=rc, note=note, pins=pins, acceptance=p.returncode,\n")],
    'seed41.py': [
        ("says byte for byte what the first one says, the name it was written under apart. If one does not: F_differs, accept (the first F, without C)\n",
         "says byte for byte what the first one says, the name it was written under apart. The three of staged_r11.LOOSE are named where they differ and\n"
         "decide nothing. If another one does not: F_differs, accept (the first F, without C)\n"),
        ("                    kind='none', category='F_differs' if other else 'F_not_whole',", "                    kind='none', category='F_differs' if weighs(other) else 'F_not_whole',"),
        ("            if other:\n                state, words = 'F_differs', ('accept', 'end')\n", "            if weighs(other):\n                state, words = 'F_differs', ('accept', 'end')\n"),
        ("                apart, cause = 'F_differs' if self.differs else '', dict(kind='none', where=[])\n", "                apart, cause = 'F_differs' if weighs(self.differs) else '', dict(kind='none', where=[])\n"),
        ('def gives_back(one, two):\n    """May the stage given again stand for the first? All that one has of F is there and says the same. The records in staged.LOOSE are waited for nowhere."""\n'
         "    return not unlike(one, two) and set(said(one)) - {*staged.LOOSE} <= set(said(two))\n",
         'def weighs(arms):\n    """Those of them that decide which stage counts. The records in staged.LOOSE are waited for nowhere and cost nothing else."""\n    return {*arms} - {*staged.LOOSE}\n\n\n'
         'def gives_back(one, two):\n    """May the stage given again stand for the first? All that one has of F is there and says the same, those in staged.LOOSE apart."""\n'
         "    return not weighs(unlike(one, two)) and weighs(said(one)) <= {*said(two)}\n"),
        ("            if len(s) > len(seen) or unlike(s, seen):\n", "            if len(s) > len(seen) or weighs(unlike(s, seen)):\n")],
    'check_records42.py': [
        ("    F_gain, F_pick  not asked for either, and no registered table reads them: what is absent or wrong stands in a HELD line, 'NOT TO BE USED' where it is wrong, and\n"
         "                  refuses nothing. F_gain: one number per replacement of the F journal; where S acted, the one at the place S chose is W1 within the tolerance of\n"
         "                  the two fits; no error behind C-eval is below 0 or further from that of the journal than the largest shift. F_pick: whole numbers, each a place in\n"
         "                  the menu of its window or -1; draws as in F_projection; the mean gain of item 12a came out again in every window with a donor\n",
         "    F_gain, F_pick  not asked for either, and no registered table reads them: what is absent, wrong or cannot be read stands in a HELD line, 'NOT TO BE USED'\n"
         "                  where it is wrong or cannot be read, and refuses nothing. F_gain: one number per replacement of the F journal; where S acted, the one at the place S\n"
         "                  chose is W1 within the tolerance of the two fits; no error behind C-eval is below 0 or further from that of the journal than the largest shift the\n"
         "                  header tells. F_pick: whole numbers, each a place in the menu of its window or -1; as many draws in all as in F_projection; the header says that\n"
         "                  the mean gain of item 12a came out again in every window with a donor. Where the gate is not known nothing is said about the two\n"),
        ("which input S_donor chose where it acted; the values of F_gain where S did not act, and which places F_pick names; of the projection",
         "which input S_donor chose where it acted; the values of F_gain where S did not act and its largest shift; which places F_pick names, for which windows\n"
         "donors were drawn, and the windows in which its mean came out again; of the projection"),
        ("not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back, and files in the\nfolder that are no records and were not looked at.\"\"\"\n",
         "not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back, files in the folder that\n"
         "are no records and were not looked at, and what there is to say about F_decision when it is absent and about F_gain and F_pick: 0 and 3 do not speak for these.\"\"\"\n"),
        ("def every_gain(h, v, got, ids, f, bad):\n", "def every_gain(h, v, got, ids, f, bad, held):\n"),
        ("        bad.append(who + 'nothing to compare it with, F_product or F_statistics is not there')\n", "        held.append(who + 'its values are compared with nothing, F_product or F_statistics is not there')\n"),
        ("    at = np.flatnonzero(j >= 0)\n    off = abs(", "    at = np.flatnonzero(j >= 0)\n    if not len(at):\n        held.append(who + 'S acted in no window, so no value is compared with W1')\n    off = abs("),
        ("def every_pick(h, v, got, ids, f, bad):\n", "def every_pick(h, v, got, ids, f, bad, held):\n"),
        ("    if q is not None and q[0]['document']['status'] == 'complete' and q[0]['document']['donor_sequence']['draws'] != d.sum():\n",
         "    if q is None or q[0]['document']['status'] != 'complete':\n        held.append(who + 'its number of draws is compared with nothing, F_projection is not there')\n"
         "    elif q[0]['document']['donor_sequence']['draws'] != d.sum():\n"),
        ("""            own = []
            if latest(self.folders, arm) is None:
                held.append(arm + ': absent, it was not kept')
                continue
            self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)
            self.ask(own, arm, lambda: check(*self.got[arm], self.got, self.ids, self.rows, own))
            held += ['NOT TO BE USED, ' + x for x in own]
""", """            own = []
            try:
                if latest(self.folders, arm) is None:
                    held.append(arm + ': absent, it was not kept')
                    continue
                self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)
                self.ask(own, arm, lambda: check(*self.got[arm], self.got, self.ids, self.rows, own, held))
            except Exception as e:                       # the disk does not give this one file back
                own.append('%s: not readable, %s' % (arm, type(e).__name__))
            held += ['NOT TO BE USED, ' + x for x in own]
""")]}
new = {}
for name, pairs in EDITS.items():
    t = (R / name).read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:120])
        t = t.replace(a, b)
    new[name] = t
for name, t in new.items():
    (R / name).write_bytes(t.encode('utf-8'))
    print(name, len(EDITS[name]), 'places')
