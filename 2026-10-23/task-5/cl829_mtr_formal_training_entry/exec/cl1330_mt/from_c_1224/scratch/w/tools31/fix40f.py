"""What the second reviewer of version 40 found. Runs after fix40e.py. Each replacement must occur exactly once. argv[1]: the folder."""
import sys
from pathlib import Path
F = Path(sys.argv[1])
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('check_records40.py',
    ("""    F_statistics  same gate as F_product, and the one the registered rule gives on its own row model_minus_CV; every name of the whole table; mean of E = mean error; five folds per arm;
                  the inputs S chose give the native S total
""", """    F_statistics  same gate as F_product, and the one the registered rule gives on its own row model_minus_CV; every name of the
                  whole table; mean of E = mean error; five folds per arm; the inputs S chose give the native S total
"""),
    ("""                  journal; switch and stay add up to the primary version, no more hits than losses or actions; a value is held back exactly where the rule asks for it; what is not computed is absent, never a number
""", """                  journal; switch and stay add up to the primary version, no more hits than losses or actions; a value is held
                  back exactly where the rule asks for it; what is not computed is absent, never a number
"""),
    ("""Tied to the seed by the header alone, not by value: the other arms of the table, the choices, item 12a, the executed share,
item 12b, the donor, companion and raw-ID tables of the projection, its counts of hits, its split into switch and stay, and which draw a replicate row belongs to.
""", """Tied to the seed by the header alone, not by value: the rows of the table other than the seven above, the other arms, the choices,
W3 and the native S FDE of F_product, item 12a, the executed share, item 12b, H_FDE, Hdel_FDE, W4_FDE and W2_FDE of F_endpoint, the
donor, companion and raw-ID tables of the projection, its B, D and zero counts, its counts of hits, its split into switch and stay,
and which draw a replicate row belongs to. The counts in the header of F_acted are made from its flags, so they do not check the flags.
"""),
    ("        if same and k != 'C|F0':\n", "        if same and k not in ('C|F0', 'S|F0'):                                # these two are tied window by window above\n"))
sub('run_acted40.py',
    ('''    """Counts of the four kinds, B_S, D_I, O calculated on its own, G_U; v: flags, t: totals per arm."""
    A, F = v['S|F0'] == 1, v['N6|F0'] == 1
''', '''    """Counts of the four kinds, B_S, D_I, O calculated on its own, G_U; v: flags, t: totals per arm. A missing flag is no abstention."""
    A, F, notA, notF = v['S|F0'] == 1, v['N6|F0'] == 1, v['S|F0'] == 0, v['N6|F0'] == 0
'''),
    ("    U, I, Z = A & ~F, A & F, ~A & F\n", "    U, I, Z = A & notF, A & F, notA & F\n"),
    ("none=int((~A & ~F).sum())", "none=int((notA & notF).sum())"),
    ('''    # 2. the fit itself
''', '''    gone, moved = [], []
    for k in ('S|F0', 'N6|F0'):
        for i in range(n):
            x = {q: y.copy() for q, y in v.items()}
            x[k][i] = np.nan
            gone.append(sum(terms(x, t)[0].values()))
    for by in (1, -1):
        q = terms({k: np.roll(y, by) for k, y in v.items()}, t)
        moved.append(abs(w2 - sum(q[1:4])) > 1e-9)
    d.check('1 any one flag missing: the kinds add up to one window less, it is not counted as an abstention', sorted(set(gone)), [n - 1])
    d.check('1 flags moved by one window, either way: the sum does not hold', moved, [True, True])

    # 2. the fit itself
'''),
    ('''    d.check('2 N6-1se differs from N6 in some window, or the test shows nothing', bool((one != six).any()) or 'the same acts in this seed', True if (one != six).any() else 'the same acts in this seed')
''', '''    print('       ' + ('this seed shows the case for %d acts of N6-1se' % one.sum() if one.any() else 'N6-1se acts nowhere in this seed: the line above compares C-eval with itself'))
'''),
    ('''    d.check('3 %s: the records are accepted' % arm, q[:4], (0, [], 'accepted', []))
''', '''    d.check('3 %s: the records are accepted' % arm, q[:4], (0, [], 'accepted', []))
    d.check('3 %s: an act that changed nothing is told, for S it need not be: its choices are sealed' % arm, [x.split(' windows')[0] for x in q[4] if x.startswith('F_acted: %s is said' % arm)],
            [] if arm == 'S|F0' else ['F_acted: %s is said to have acted in 1' % arm])
'''),
    ('''        d.check('3 %s: flags and counts worked out from the gains, %s: that window becomes an abstention, refused' % (arm, how), (x[arm][i], q[0], len(q[1]) + len(q[3]) > 0), (0., 1, True))
''', '''        why = 'S|F0 and the inputs S chose are not the same decisions' if arm == 'S|F0' else 'M1 where N6 does'
        d.check('3 %s: flags and counts worked out from the gains, %s: that window becomes an abstention, refused for that' % (arm, how), (x[arm][i], q[0], any(why in y for y in q[1])), (0., 1, True))
'''))
sub('run_records40.py',
    ("    variant('abstained and not replaceable as one number', 'F_acted',", "    variant('a flag that is missing', 'F_acted', flag(lambda v: v['N6|F0'].__setitem__(int(np.flatnonzero(v['N6|F0'] == 0)[0]), np.nan)), 'arrays')\n    variant('abstained and not replaceable as one number', 'F_acted',"))
sub('run_refuse40.py',
    ("        ('what is absent is no longer named', 'projection', lambda x: x.pop('absent')),\n",
     "        ('what is absent is no longer named', 'projection', lambda x: x.pop('absent')),\n"
     "        *[('one reason taken out, %s' % k, 'projection', lambda x, k=k: x['absent'].pop(k)) for k in projection39.ABSENT],\n"))
gate = """    trio = ('F_statistics', 'F_product', 'F_acted')
    variant('upper limit of the gate moved in all three records', trio, head(lambda x: x['gate'].update(high=-.5)), 'its own row model_minus_CV')
    variant('point of the gate moved in all three records', trio, head(lambda x: x['gate'].update(point=x['gate']['point'] - 100)), 'its own row model_minus_CV')
    variant('windows of the gate changed in all three records', trio, head(lambda x: x['gate'].update(n=x['gate']['n'] - 1)), 'its own row model_minus_CV')
"""
turned = "variant('gate of F_acted turned round', 'F_acted', head(lambda x: x['gate'].update({'pass': not passed})), 'another gate')\n"
sub('run_records40.py', (gate, ''), (turned, turned + gate.replace('\n    ', '\n')[4:]))
