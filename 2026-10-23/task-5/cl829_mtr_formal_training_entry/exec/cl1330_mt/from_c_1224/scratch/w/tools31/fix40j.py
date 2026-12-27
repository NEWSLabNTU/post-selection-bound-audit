"""What the reader of the last changes found: texts, one test that could pass for another reason, one arm more in a loop."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('check_extra40.py',
    ("members are asked whether they hold a list longer than any registered one (a value or a flag per window, the replicate\nmeans) or the name of a window,",
     "members are asked whether they hold a list longer than any registered one (a value or a flag per window, the replicate\nmeans; apart from the registered names of the small cells, which the projection lists) or the name of a window,"),
    ("LONGEST = 5                                                          # the pooled fields; the registered ones have 2 or 3 entries",
     "LONGEST = 5                                                          # the pooled fields; the registered ones have 2 or 3 entries, but for the names of the small cells"),
    ("""        names_of_cells = kind == 'projection' and k == 'suppressed' and isinstance(x, list) and set(x) <= set(R.MARKS)      # what the small-cell rule holds back
""", """        names_of_cells = (kind == 'projection' and k == 'suppressed' and isinstance(x, list) and all(isinstance(v, str) for v in x)
                          and x == sorted(set(x)) and set(x) <= set(R.MARKS))                                   # what the small-cell rule holds back
"""))
sub('check_records40.py',
    ("""                  E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal
""", """                  windows and mean of E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal
"""),
    ("""Tied to the seed by the header alone, not by value: the rows of the table other than the seven above, the other arms, the choices,
W3 and the native S FDE of F_product, item 12a, the executed share, item 12b, H_FDE, Hdel_FDE, W4_FDE and W2_FDE of F_endpoint, the
donor, companion and raw-ID tables of the projection, its B, D and zero counts, its counts of hits, its split into switch and stay,
and which draw a replicate row belongs to. The counts in the header of F_acted are made from its flags, so they do not check the flags.
""", """Tied to the seed by the header alone, not by value: of the seven rows of the statistics table above everything but windows and mean
(the limits of model_minus_CV go through the gate), the other rows, the other arms, the choices, W3, eps and the native S FDE of
F_product, item 12a, the executed share, item 12b, H_FDE, Hdel_FDE, W4_FDE and W2_FDE of F_endpoint and the standard error of E_FDE;
of the projection the donor, companion and raw-ID tables, B, D and zero counts, the hits, the split into switch and stay, the gain
side, the contributing windows, the largest violation of a bound, the two TV columns with their intervals; and which draw a replicate
row belongs to. The counts in the header of F_acted are made from its flags, so they do not check the flags; an act whose gain is
exactly zero told as an abstention is seen for S, and for N6 or M1 alone, but not for another arm.
"""))
sub('run_refuse40.py',
    ("""    d.check('3 acceptance, %s: refused, named' % name, (code, len(absent) > 0), (1, True))
""", """    why = 'what is not computed is not named as absent' if name.startswith('one reason taken out') else ''
    d.check('3 acceptance, %s: refused, named' % name, (code, any(why in y for y in absent)), (1, True))
"""))
sub('run_records40.py',
    ("(k[:2] != 'N6' or tau['N6-1se'][fold[i]] > tau[k][fold[i]])\n", "(k != 'N6|F0' or tau['N6-1se'][fold[i]] > tau[k][fold[i]]) and (k != 'N6-1se' or flags['N6|F0'][i] == 1)\n"),
    ("# a window where no other rule forbids the act: finite threshold, and for N6 one below that of N6-1se", "# no other rule forbids the act: finite threshold; N6 and N6-1se stay nested"),
    ("'N5|F0', 'M2', 'N6|F0 and M1'):", "'N5|F0', 'M2', 'N6-1se', 'N6|F0 and M1'):"))
sub('ACCEPTANCE_PLAN_r10.md',
    ("For the other arms, and for N6 and M1 together, that last case cannot be refused, since an act may change nothing: accepted, and the number of such windows is told in a HELD line. ",
     "For the other arms, and for N6 and M1 together, that last case cannot be refused, since an act may change nothing: accepted, and the number of such windows is told in a HELD line "
     "(N6-1se: refused unless N6 acted there and the threshold is finite). "),
    ("no list in a joint file is longer than five |", "no list in a joint file is longer than five, but for the registered names of the small cells |"))
