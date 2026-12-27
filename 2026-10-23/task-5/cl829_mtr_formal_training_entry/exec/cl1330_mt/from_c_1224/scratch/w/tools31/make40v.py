"""run_acted40.py in parts that can run beside each other (own draft, never run before)."""
from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/run_acted40.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub('Usage: run_acted40.py <seed folder> <new folder>\n', 'Usage: run_acted40.py <seed folder> <new folder> <fit|S|N6>\n')
sub('1  from the sealed records alone: four', 'fit  from the sealed records alone: four')
sub('2  the seed is run once more, so that the fit can be asked: the flags', '     then the seed is run once more, so that the fit can be asked: the flags')
sub('   flags and the two sealed losses of C, against', '     flags and the two sealed losses of C, against')
sub('3  the truth of one window is moved so that the arm acts there and its error stays exactly the same, once for S and once for N6.\n   The flag', 'S, N6  the truth of one window is moved so that this arm acts there and its error stays exactly the same.\n     The flag')
sub('folder, out = Path(sys.argv[1]), Path(sys.argv[2])\n', 'folder, out, part = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]\n')
sub('''# 1. sealed records alone
v, t, w2 = rec(folder, 'F_acted')[1], rec(folder, 'F_statistics')[1], mean(rec(folder, 'F_product')[1]['W2'])
''', '''v, t, w2 = rec(folder, 'F_acted')[1], rec(folder, 'F_statistics')[1], mean(rec(folder, 'F_product')[1]['W2'])
rows = [made35.window(seed, i, large, good == 'good', kind) for i in range(n)]
''')
a, b, c, e = (t.index(x) for x in ("kinds, B, D, O, G = terms(v, t)\n", "# 2. the fit itself\n", "z, box = run(out / 'again')\n", "# 3. an act that changes nothing\n"))
ind = lambda s: ''.join('    ' + l if l.strip() else l for l in s.splitlines(True))
first, define, second, third = t[a:b], t[b:c], t[c:e], t[e:]
second = second.replace("rows = [made35.window(seed, i, large, good == 'good', kind) for i in range(n)]\n", '')
third = third.replace("for arm in ('S|F0', 'N6|F0'):\n", "test = json.loads((folder / 'test_only.json').read_bytes())\nfor arm in [part + '|F0'] if part != 'fit' else []:\n")
third = third.replace("calibration, swaps = z.fit.calibration[i],", "calibration, swaps = np.array(test['calibration'][i]),").replace("j = int(z.fit.s_choice[i])", "j = test['s_choice'][i]")
third = third.replace("(Y[0] - y - calibration)[None], own[i][None])[0]", "(Y[0] - y - calibration)[None], own[None])[0]").replace("middle = Y[0] - calibration - own[i] / 2", "middle = Y[0] - calibration - own / 2")
third = third.replace("    else:\n        gain = lambda y: core.Q", "    else:\n        own = np.array(test['n6'][i])\n        gain = lambda y: core.Q")
t = t[:a] + define.replace('# 2. the fit itself\n', '') + "if part == 'fit':\n    # 1. sealed records alone\n" + ind(first).rstrip() + '\n\n    # 2. the fit itself\n' + ind(second).rstrip() + '\n\n' + third
p.write_text(t, 'utf-8', newline='\n')
d = p.with_name('drive40.py')
u = d.read_text('utf-8')
old = "          **{'acted' + s: ['run_acted40.py', *D('s' + s, 'acted' + s)] for s in ('06', '07', '08')},\n"
assert u.count(old) == 1
u = u.replace(old, "          **{'acted%s_%s' % (s, q): ['run_acted40.py', *D('s' + s, 'acted%s_%s' % (s, q)), q] for s in ('06', '07', '08') for q in ('fit', 'S', 'N6')},\n")
d.write_text(u, 'utf-8', newline='\n')
