from pathlib import Path
p = Path(__file__).with_name('fix40e.py')
t = p.read_text('utf-8')
a, b = t.index("    def two(v):\n"), t.index("    d.check('no act of the good seed has the gain")
t = t[:a] + '''    tau = {k: [K.fields31.back(r['chosen'])['tau'] for r in x] for k, x in json.loads((folder / 'F_statistics').read_bytes().partition(b'\\\\n')[0])['choices'].items()}
    fold = [K.features.scenario_fold(x) for x in d.ids]
    def free(k, i):                                      # a window where no other rule forbids the act: finite threshold, and for N6 one below that of N6-1se
        return flags['replaceable'][i] == 1 and flags[k][i] == 0 and (k not in tau or tau[k][fold[i]] < np.inf) and (k[:2] != 'N6' or tau['N6-1se'][fold[i]] > tau[k][fold[i]])
''' + t[b:]
a, b = t.index("        if (max(tau[k[:5]])"), t.index("        f = out / ('told as an act '")
t = t[:a] + '''        arms = k.split(' and ')
        i = next((i for i in range(d.n) if free(arms[0], i)), None)
        if i is None:
            print('       no such window for', k)
            continue
''' + t[b:]
x = "flag(two if ' and ' in k else turn(k, 0), True)"
assert t.count(x) == 1
t = t.replace(x, "flag(lambda v: [v[q].__setitem__(i, 1.) for q in arms] and None, True)").replace("for x in k.split(' and '))))", "for x in arms)))")
p.write_text(t, 'utf-8', newline='\n')
