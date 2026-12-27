"""Edit 6: more ties of F_decision to the other sealed records, from the reader's draft: N6-1se, and the lengths against the arms that decide by them."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
p = R / 'code/check_records42.py'
t = p.read_text('utf-8')
for a, b in ((
"""                bad.append(who + 'the choices of ' + arm + ' are not those of F_statistics')
""", """                bad.append(who + 'the choices of ' + arm + ' are not those of F_statistics')
    if s is None or flags is None:
        return
    chosen = {k: [fields31.back(r['chosen']) for r in x] for k, x in s[0]['choices'].items()}
    t = np.array([c['tau'] for c in chosen['N6-1se']])
    if not np.array_equal(axis & (x != 0) & (abs(x) > t[fold]), flags[1]['N6-1se'] == 1):
        bad.append(who + 'N6-1se did not act where the projection is above its own threshold, and only there')
    for a in range(5):                                   # one fit has one length, and N1, N2 and CG decide by it
        at, long = can & (fold == a), {chosen['N6|F0'][a]['alpha']: v['residual_N6_mm']}
        if chosen['S|F0'][a]['alpha'] in long and not np.array_equal(v['residual_S_mm'][at], v['residual_N6_mm'][at]):
            bad.append(who + 'one fit and two lengths in fold %d' % a)
        long[chosen['S|F0'][a]['alpha']] = v['residual_S_mm']
        for k in ('N1|F0', 'N2|F0', 'CG|F0'):
            if chosen[k][a]['alpha'] in long:
                d = chosen[k][a].get('lam', 1.) * long[chosen[k][a]['alpha']] - chosen[k][a]['tau']
                clear = at & (abs(d) > 1e-6)             # lambda before or after the mean: the last digits
                if not np.array_equal(flags[1][k][clear] == 1, d[clear] > 0):
                    bad.append(who + '%s did not act in fold %d where the length of its fit is above its threshold, and only there' % (k, a))
"""),):
    assert t.count(a) == 1
    t = t.replace(a, b)
a = "    F_projection  intervals = the registered function on the stored replicates;"
assert t.count(a) == 1
t = t.replace(a, """    F_decision    not asked for: if it is absent a HELD line says so. If it is there: windows and folds are those of the F journal; N6 acted exactly
                  where the size of the projection is above the threshold of its fold, N6-1se above its own; thresholds and choices are those
                  of F_statistics; a projection stands also where N6 did not act, so no gain can take its place, and is no longer than the
                  residual allows; where N6 and S chose one fit their lengths are equal, and N1, N2 and CG acted by that length
""" + a)
p.write_text(t, 'utf-8', newline='\n')
print('done')
