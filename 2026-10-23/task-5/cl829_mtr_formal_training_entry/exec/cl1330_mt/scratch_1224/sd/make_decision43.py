from pathlib import Path
V = Path(__file__).resolve().parents[2] / 'first_read_s_donor'
t = (V / 'rehearsal/decision_try42.py').read_text('utf-8')
for a, b in (('"""F_decision against other sources, on a finished made-up run. Test only.\n',
              '"""F_decision against other sources, on a finished made-up run. Test only. Supersedes decision_try42.py (kept): the run of the version before last was moved to\n'
              'another drive, and its hand-over names the old place, so every folder is looked for below the root that is given; F_statistics has one column more than there.\n'),
             ('against those the delivered program (staged_r10) wrote', 'against those of the version before last (staged_r10)'),
             ('Usage: decision_try42.py <data folder> <root of a finished run> <root of the same run by the delivered program>', 'Usage: decision_try43.py <data folder> <root of a finished run> <root of the same run by staged_r10>'),
             ("def records(root, seed):\n    return {p.name: p for f in J(root / ('admin/HANDED_%d.json' % seed))['folders'] for p in Path(f).iterdir()}\n",
              "def below(root, f):\n    \"\"\"The folder f of a hand-over, below root wherever the run now lies.\"\"\"\n    parts = Path(f).parts\n    return root.joinpath(*parts[len(parts) - parts[::-1].index('root'):])\n\n\n"
              "def records(root, seed):\n    return {p.name: p for f in J(root / ('admin/HANDED_%d.json' % seed))['folders'] for p in below(root, f).iterdir()}\n"),
             ("    return Path(J(sorted((root / 'admin').glob('JOINT_step_*'))[-1])['folder'])\n", "    return below(root, J(sorted((root / 'admin').glob('JOINT_step_*'))[-1])['folder'])\n"),
             ("print('       the exit records differ in', [k for k in x if x[k] != z.get(k)])\n", "check('the exit records differ in the time only', sorted(k for k in set(x) | set(z) if x.get(k) != z.get(k)), ['at_ns'])\n")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(V / 'rehearsal/decision_try43.py').write_text(t, 'utf-8', newline='\n')
p = V / 'records/final34.sh'
s = p.read_text('utf-8')
assert s.count('decision_try42') == 2
p.write_text(s.replace('decision_try42', 'decision_try43'), 'utf-8', newline='\n')
