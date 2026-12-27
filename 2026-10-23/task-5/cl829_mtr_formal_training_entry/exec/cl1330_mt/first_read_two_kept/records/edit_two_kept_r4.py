"""Fourth step of the change of 2026-12-25, after the third review. For the seed step F_gain and F_pick are as if they were not there, live and at a closing; F_decision is again treated exactly as in
the version delivered at 13:24 (the wider rule of round tk1 to tk3 was not asked for). And the question that stops the seed names the right F. Every place is found exactly once or nothing is written.
Usage: edit_two_kept_r4.py <folder with code and watch>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
EDITS = {
    'code/seed41.py': [
        ("The three of staged_r11.LOOSE are named where they differ and\ndecide nothing, live and at a closing. If another one does not: F_differs, accept (the first F, without C)\nor end.",
         "F_gain and F_pick are named where they differ,\nare damaged or gone, and decide nothing, live and at a closing. If another one does not: F_differs, accept (the F it had, without C)\nor end."),
        ("import os\nimport signal\n", "import os\nimport re\nimport signal\n"),
        ("BY_ITSELF = 2\n", "BY_ITSELF = 2\nBOTH = ('F_gain', 'F_pick')                             # kept beside the registered records; nothing in this file waits for them, asks about them or chooses by them\n"),
        ("or a stage given again has C and the same F, those in staged.LOOSE\n        apart: (its state, None) or (None, the order).", "or a stage given again has C and the same F, F_gain and F_pick\n        apart: (its state, None) or (None, the order)."),
        ("        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(category='C', **out.failure_at)\n",
         "        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(category='C', **out.failure_at)\n"
         "        keeps = 'the F %s, without C' % ('sealed first' if number_of_stage(Path(first[0])) == 1 else 'given again')      # there: the stage itself had broken off before\n"),
        ("**(dict(counts='the F sealed first, without C') if state == 'F_differs' or self.differs else {}))", "**(dict(counts=keeps) if state == 'F_differs' or self.differs else {}))"),
        ('''    """Those of them that decide which stage counts. The records in staged.LOOSE are waited for nowhere and cost nothing else."""
    return {*arms} - {*staged.LOOSE}
''', '''    """Those of these record or file names that decide anything here: all but F_gain and F_pick, with a number behind them or without."""
    return {a for a in arms if re.sub(r'_\\d+$', '', a) not in BOTH}
'''),
        ('All that one has of F is there and says the same, those in staged.LOOSE apart."""\n    return not weighs(unlike(one, two)) and weighs(said(one)) <= {*said(two)}\n',
         'All that one has of F is there and says the same, F_gain and F_pick apart. F_decision is waited for nowhere."""\n    return not weighs(unlike(one, two)) and set(said(one)) - {*staged.LOOSE} <= set(said(two))\n'),
        ("the product of C and the same F, those in staged.LOOSE apart. Where", "the product of C and the same F, F_gain and F_pick apart. Where"),
        ("            if len(s) > len(seen) or weighs(unlike(s, seen)):\n", "            if len(weighs(s)) > len(weighs(seen)) or weighs(unlike(s, seen)):\n"),
        ("    spare = 'absent' if away and (still or changed or lost) else 'there or not needed'\n", "    spare = 'absent' if away and (still or weighs(changed) or lost) else 'there or not needed'\n"),
        ("for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if (weighs(x[a]) if a == 'differs' and a in x else x.get(a))}",
         "for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if weighs(x.get(a) or ())}"),
    ],
    'code/check_records42.py': [
        ("held.append(arm + ': absent, it was not kept')", "held.append(arm + ': absent, not in these folders')"),
    ],
    'watch/look41.py': [
        ("That one of the three is absent, not to be used or came out otherwise in a stage given again is printed for each seed;",
         "That one of the three is absent or not to be used, or that F_gain or F_pick came out otherwise, was damaged or has no log line, is printed for each seed;"),
        ("            lines += ['seed %s: %s   <- TELL THE OWNER, no reason to stop' % (s, y) for x, y in BESIDE.items() if any(w.startswith(x) for w in said)]\n",
         "            lines += ['seed %s: %s%s   <- TELL THE OWNER, no reason to stop' % (s, y, ', but it was sealed: look for it in the folder of an earlier stage' if x.endswith('absent') and any(re.fullmatch(y.split()[0] + r'(_\\d+)?', w) for w in sealed) else '')\n"
         "                      for x, y in BESIDE.items() if any(w.startswith(x) for w in said)]\n"),
        ("            lines += ['seed %s: %s came out otherwise in the stage given again   <- TELL THE OWNER, no reason to stop' % (s, y) for y in h.get('differs', []) if y in LOOSE]\n",
         "            lines += ['seed %s: %s %s   <- TELL THE OWNER, no reason to stop' % (s, y, w) for k, w in (('differs', 'came out otherwise in the stage given again'), ('changed', 'was damaged or is gone since it was sealed'),\n"
         "                      ('unlogged', 'has no line in the log of the sealed records')) for y in h.get(k, []) if re.fullmatch(r'F_(gain|pick)(_\\d+)?', y)]\n"),
    ],
}
new = {}
for f, pairs in EDITS.items():
    t = (R / f).read_bytes().decode('utf-8')
    for a, b in pairs:
        if t.count(a) != 1:
            sys.exit('%s: %d times: %s' % (f, t.count(a), a[:110]))
        t = t.replace(a, b)
    new[f] = t
for f, t in new.items():
    (R / f).write_bytes(t.encode('utf-8'))
    print(f, len(EDITS[f]), 'places')
