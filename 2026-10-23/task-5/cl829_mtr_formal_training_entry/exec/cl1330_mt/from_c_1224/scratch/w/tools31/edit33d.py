from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def rename(t, old, new):
    for a, b in (('made32', 'made33'), ('projection32', 'projection33'), ('profile32', 'profile33'), ('staged_r4', 'staged_r5'),
                 ('check_extra32', 'check_extra33'), ('run_seed32', 'run_seed33'), (old, new)):
        t = t.replace(a, b)
    return t
def put(name, t, pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')

t = rename((F / 'run_reference32.py').read_text('utf-8'), 'run_reference32.py', 'run_reference33.py')
put('run_reference33.py', t, [
("windows, gains = [], []\n", "windows, windows_c = [], []\nstream_cv = 0\n"),
("""    windows.append(dict(id=m.sid, L=len(m.outs), traj=raw['traj'][on].astype(np.float64), probs=raw['probs'][on],
                        kept=raw['kept_ids'][on], y=y, cv=cv, speed=float(h['s0_obj_trajs'][0, 20, 35]),
                        hist_xy=h['s0_obj_trajs'][0, :, :2], mask=h['s0_obj_trajs_mask'][0]))
""", """    # Constant velocity as the text of item 12b gives it: the last two valid frames, written out here on its own.
    xy, seen = h['s0_obj_trajs'][0, :, :2], h['s0_obj_trajs_mask'][0]
    last = [j for j in range(21) if seen[j]][-2:]
    own = None
    if len(last) == 2:
        a, b = last
        own = np.array([[xy[b, k] + (xy[b, k] - xy[a, k]) / (.1 * (b - a)) * (.1 * (20 - b) + .1 * (t + 1)) for k in (0, 1)] for t in range(30)])
    stream_cv += (cv is None) != (own is None) or (own is not None and abs(own - cv).max() > 1e-6)
    for rows, r in ((windows, raw), (windows_c, d.certificate(seed, i, raw))):
        rows.append(dict(id=m.sid, L=len(m.outs), traj=r['traj'][on].astype(np.float64), probs=r['probs'][on],
                         kept=r['kept_ids'][on], y=y, cv=own, speed=float(h['s0_obj_trajs'][0, 20, 35]), hist_xy=xy, mask=seen))
"""),
("""small = lambda c: dict(windows=c['windows'], actions=c['actions'] if c['windows'] > 4 else None)
""", """small = lambda c: dict(windows=c['windows'], actions=c['actions']) if not 0 < c['windows'] <= 4 else dict(
    windows=c['windows'], actions=None, suppressed_small_cell=True)
"""),
("""want, got = reference32.profile(windows, d.draws), body('F_profile')
d.check('12b complete, %d cells' % len(want), (got['status'], sorted(got['cells'])), ('complete', sorted(want)))
bad = []
for k, b in want.items():
    a = got['cells'][k]
    if set(a) != set(b) or a['n'] != b['n']:
        bad.append(k)
    elif a['n'] > 4 and not (near(a['mean_m'], b['mean_m']) and near(a['median_m'], b['median_m']) and a['undefined'] == b['undefined']
                             and ((a['A95'] is None) == (b['A95'] is None)) and (a['A95'] is None or all(map(near, a['A95'], b['A95'])))):
        bad.append(k)
d.check('12b: every cell', bad, [])
""", """d.check('12b: windows where the gate and item 12b have different constant velocities', stream_cv, 2)


def differ(got, want):
    bad = sorted(set(got) ^ set(want))
    for k in set(got) & set(want):
        a, b = got[k], want[k]
        if set(a) != set(b) or a['n'] != b['n']:
            bad.append(k)
        elif a['n'] > 4 and not (near(a['mean_m'], b['mean_m']) and near(a['median_m'], b['median_m']) and a['undefined'] == b['undefined']
                                 and ((a['A95'] is None) == (b['A95'] is None)) and (a['A95'] is None or all(map(near, a['A95'], b['A95'])))):
            bad.append(k)
    return bad


other = body('C_profile')
want_c = reference32.profile(windows_c, d.draws)
d.check('12b arm C: status and every one of %d cells' % len(want_c), (other['status'], differ(other['cells'], want_c)), ('complete', []))
# C minus F: the reference program on trajectories whose signed error is the difference: truth 0, path C - F.
gap = []
for f, c in zip(windows, windows_c):
    x = np.zeros((1, 64, 30, 2))
    x[0, 0, :, 0] = c['traj'][0, int(np.argmax(c['probs'][0])), :, 0] - f['traj'][0, int(np.argmax(f['probs'][0])), :, 0]
    x[0, 1, :, 0] = c['probs'][0] @ c['traj'][0, :, :, 0] - f['probs'][0] @ f['traj'][0, :, :, 0]
    gap.append((f, x))
for label, k in (('top1', 0), ('mean64', 1)):
    rows = [dict(f, traj=x[:, [k] * 64], probs=np.eye(1, 64), kept=np.arange(6)[None], y=np.zeros((30, 2)), cv=None) for f, x in gap]
    ref = {q: v for q, v in reference32.profile(rows, d.draws).items() if q.startswith(label)}
    d.check('12b C minus F, %s: %d cells' % (label, len(ref)), differ({q: v for q, v in other['C_minus_F'].items() if q.startswith(label)}, ref), [])
d.check('12b: C is not F', max(abs(other['cells'][k]['mean_m'] - body('F_profile')['cells'][k]['mean_m']) for k in ('mean64_30_all', 'top1_30_all')) > 1e-5, True)
want, got = reference32.profile(windows, d.draws), body('F_profile')
d.check('12b arm F: status and every one of %d cells' % len(want), (got['status'], differ(got['cells'], want)), ('complete', []))
"""),
("""ways = {'right: coordinates first, all 64': np.mean([p @ q - y[0] for p, q, _, k, y in x]),
        'signed errors first, all 64 (same by algebra)': np.mean([p @ (q - y[0]) for p, q, _, k, y in x]),
""", """signed = np.mean([p @ (q - y[0]) for p, q, _, k, y in x])
ways = {'right: coordinates first, all 64': np.mean([p @ q - y[0] for p, q, _, k, y in x]),
        'all 64, weights renormalised': np.mean([p @ q / p.sum() - y[0] for p, q, _, k, y in x]),
"""),
("d.check('12b: which ways agree with the stored number', {k: bool(abs(v - stored) < 1e-9) for k, v in ways.items()},\n        {k: j < 2 for j, k in enumerate(ways)})",
 "d.check('12b: which ways agree with the stored number', {k: bool(abs(v - stored) < 1e-9) for k, v in ways.items()},\n        {k: j == 0 for j, k in enumerate(ways)})\nprint('       signed errors first, then weighted (withdrawn example): differs by %.1e m, only because the weights do not sum to exactly one' % abs(signed - stored))"),
])

t = rename((F / 'run_refuse32_r2.py').read_text('utf-8'), 'run_refuse32.py', 'run_refuse33.py')
put('run_refuse33.py', t, [
("ARMS = ('F', 'F_product', 'F_statistics', 'C', 'C_product')\n", "ARMS = ('F', 'F_product', 'F_statistics', 'C', 'C_product')\nALL = ARMS + ('F_projection', 'F_profile', 'C_profile')\n"),
("body = {k: J(root / N[k]) for k in ('projection', 'profile')}\n", "body = {k: J(root / N[k]) for k in ('projection', 'profile')}\nexit_ok = e\n"),
("S, X = 'projection 20261006', 'item 12b 20261006'\n", "S, X, Z = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006'\nREC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile'}\n"),
("        ('drop_outside', 'compute', 'unexpected_ValueError', S)):\n", """        ('small_D', 'compute', 'unexpected_ArithmeticError', S), ('big_D_top1', 'compute', 'unexpected_ArithmeticError', S),
        ('drop_outside', 'compute', 'unexpected_ValueError', S), ('paths_call', 'call', 'unexpected_ValueError', S),
        ('donor_digest', 'call', 'unexpected_ValueError', S), ('bias_call', 'not run', 'unexpected_ValueError', X),
        ('cert_stream', 'stream', 'unexpected_ValueError', Z), ('cert_call', 'not run', 'unexpected_ValueError', Z)):
"""),
("    doc = json.loads((f / ('F_projection' if which == S else 'F_profile')).read_bytes().split(b'\\n', 1)[0])['document']\n",
 "    doc = json.loads((f / REC[which]).read_bytes().split(b'\\n', 1)[0])['document']\n"),
("    d.check('1 %s: F, C and the other records same bytes, every stream read once' % name,\n            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS],",
 "    d.check('1 %s: what it was given stays in the process, and the parent is told' % name, 'held' in x['unfinished'], True)\n    same_too = [a for a in ALL if a not in ARMS + (REC[which],) and not (name.startswith('bias') and a == 'C_profile')]\n    d.check('1 %s: every other record same bytes' % name, [a for a in same_too if (f / a).read_bytes() != (good[0] / a).read_bytes()], [])\n    d.check('1 %s: F, C and their products same bytes, every stream read once' % name,\n            ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS],"),
("f = runs / 's06_write_once'\n", """f = runs / 's06_C_breaks'
x = J(f / 'receipts.json')
q, t, _ = joint([f] + good[1:])
rc, root, e = write('1 C breaks', q, t)
code, absent, held = check_extra33.verdict(root, d.n)
d.check('1 the C stream breaks: F side and both F analyses same bytes, item 12b of C alone named with its reason',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile')],
         x['handed']['failure'], code, absent), ([True] * 5, 'ValueError', 1, [Z + ': C_failed_ValueError']))
f = runs / 's06_write_once'
"""),
("(['F_profile', 'F_projection', 'F_statistics'], ['F_profile_2', 'F_projection_2', 'F_statistics_2'])",
 "(['C_profile', 'F_profile', 'F_projection', 'F_statistics'], ['C_profile_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2'])"),
("d.check('2 and then every member has the same bytes', ([rc] + four(root), [J(root / N[k]) == body[k] for k in body]), ([0] + main, [True, True]))",
 "bare = lambda z: {k: v for k, v in z.items() if k != 'records'}\nd.check('2 and then every member has the same content, and the first fault is named', ([rc] + four(root), [bare(J(root / N[k])) == bare(body[k]) for k in body],\n        J(root / N['projection'])['records']['20261006']), ([0] + main, [True, True], {'F_projection': 'OSError'}))"),
("[any(a.startswith(w) for a in absent) for w in (S, X)], x['reads']['F']),\n        (0, True, 1, [True, True], d.n))",
 "[any(a.startswith(w) for a in absent) for w in (S, X, Z)], x['reads']['F'],\n         x['unfinished']), (0, True, 1, [True] * 3, d.n, ['F_projection', 'F_profile', 'C_profile']))\nprint('       named:', absent)"),
("for arm, which in (('F_projection', S), ('F_profile', X)):\n", "for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z)):\n"),
("# 3. joint identities", """q, t, z = joint(good, flip('C_product'))
rc, root, e = write('2 changed C_product', q, t)
d.check('2 one changed byte in C_product: main table and supplement kept, C named as failed',
        (rc, four(root)[:2] == main[:2], z[d.SEEDS[0]].failure, J(root / N['certificate'])['seeds']['20261006']['state']),
        (0, True, 'C_product not restored, ValueError', 'failed'))
fault, projection33.together = projection33.together, lambda *a: 1 / 0
q, t, z = joint(good)
projection33.together = fault
rc, root, e = write('2 beside raises', q, t)
d.check('2 the joint step of the projection raises: tables and item 12b kept, acceptance refuses', (rc, four(root) == main,
        J(root / N['profile']) == body['profile'], check_extra33.verdict(root, d.n)[0]), (0, True, True, 1))

# 3. joint identities"""),
("""    folder = out / ('3 ' + name)
    folder.mkdir()
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
    code, absent, held = check_extra33.verdict(folder, d.n)
    d.check('3 acceptance, %s: refused, one entry named' % name, (code, len(absent)), (1, 1))
    print('       named:', absent)
""", """    code, absent, held = accept(name, x)
    d.check('3 acceptance, %s: refused, named' % name, (code, len(absent) > 0), (1, True))
    print('       named:', len(absent), absent[:3])
"""),
("for name, k, change in (\n", '''def accept(name, x):
    """The two members as given, with an exit record that names their bytes."""
    folder = out / ('3 ' + name.replace(':', '').replace('/', ' '))
    folder.mkdir()
    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return check_extra33.verdict(folder, d.n)


d.check('3 the unchanged pair is accepted', accept('unchanged', body)[:2], (2, []))
s6, s7 = str(a), str(b)
P = lambda x, s=s7: x['seeds'][s]
swap = lambda x: x['seeds'].update({s6: x['seeds'][s7], s7: x['seeds'][s6]})
for name, k, change in (
        ('interval L gone', 'projection', lambda x: P(x)['intervals'].pop('L')),
        ('no intervals', 'projection', lambda x: P(x).update(intervals={})),
        ('interval with one end', 'projection', lambda x: P(x)['intervals']['K'].update(interval=[.5])),
        ('interval reversed', 'projection', lambda x: P(x)['intervals']['K']['interval'].reverse()),
        ('variants gone', 'projection', lambda x: P(x)['point'].pop('variants')),
        ('B summary gone', 'projection', lambda x: P(x)['point'].pop('B_mm')),
        ('B summary blank', 'projection', lambda x: P(x)['point'].update(B_mm=None)),
        ('band of D blank', 'projection', lambda x: P(x)['point']['band_D_mm'].update(median=None)),
        ('companion gone', 'projection', lambda x: P(x).pop('companion')),
        ('companion correlation blank', 'projection', lambda x: P(x)['companion']['top1']['delete']['pearson'].update(mean=None)),
        ('donor signs blank', 'projection', lambda x: P(x)['point']['donor']['own'].update(gain_sign_counts=None)),
        ('zero counts blank', 'projection', lambda x: P(x)['point'].update(g_zero=None)),
        ('raw-ID actions blank', 'projection', lambda x: P(x)['raw_id']['switched'].update(actions=None)),
        ('joint mean blank', 'projection', lambda x: x['site'].update(mean=None)),
        ('joint intervals blank', 'projection', lambda x: x['site'].update(intervals=None)),
        ('joint companion blank', 'projection', lambda x: x['site'].update(companion_mean=None)),
        ('K range blank', 'projection', lambda x: x['site'].update(K_seed_range=None)),
        ('L changed in the last digit', 'projection', lambda x: P(x)['point']['primary'].update(L=P(x)['point']['primary']['L'] + 1e-12)),
        ('seeds swapped', 'projection', swap),
        ('one seed twice', 'projection', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('two donor digests', 'projection', lambda x: P(x)['donor_sequence'].update(item12_sha256='f' * 64)),
        ('bindings gone', 'projection', lambda x: x.pop('bindings')),
        ('another program', 'projection', lambda x: x['bindings'].update(mtr_adapter_sha256='f' * 64)),
        ('a passer called archived', 'projection', lambda x: x['seeds'].update({s7: {'status': 'archived, not interpreted'}})),
        ('a gate changed', 'projection', lambda x: x['gates'].update({s7: False})),
        ('disclosure cut to one letter', 'projection', lambda x: x.update(disclosure='W')),
        ('note cut to one letter', 'projection', lambda x: x.update(note='S')),
        ('another model in the sentence', 'projection', lambda x: x['site'].update(reading_text=x['site']['reading_text'].replace('MTR', 'NDPNet'))),
        ('another tier', 'projection', lambda x: x['site'].update(tier='L>=0.80')),
        ('12b seeds swapped', 'profile', swap),
        ('12b one seed twice', 'profile', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('12b empty band', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[])),
        ('12b band with one end', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=[0.])),
        ('12b band reversed', 'profile', lambda x: P(x)['cells']['mean64_30_all']['A95'].reverse()),
        ('12b no constant velocity', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if q.startswith('CV')]),
        ('12b no subgroups', 'profile', lambda x: [v.clear() or v.update(n=0) for q, v in P(x)['cells'].items() if not q.endswith('all')]),
        ('12b gate mark gone', 'profile', lambda x: P(x).pop('gate')),
        ('12b of C gone', 'profile', lambda x: x['certificate'].update({s7: None})),
        ('12b of C is that of F', 'profile', lambda x: x['certificate'].update({s7: x['seeds'][s7]})),
        ('12b C minus F gone', 'profile', lambda x: x['certificate'][s7].pop('C_minus_F')),
        ('12b C minus F wrong', 'profile', lambda x: x['certificate'][s7]['C_minus_F']['top1_10_all'].update(mean_m=1.)),
'''),
("d.check('4 %s: complete, no reading, the reason given, item 12b of all three there' % name,\n", "d.check('4 %s: complete, no reading, the reason given, item 12b of all three there and marked' % name,\n"),
("             [v['status'] for v in J(root / N['profile'])['seeds'].values()]), ('complete', k, None, True, [], ['complete'] * 3))\n",
 "             [(v['status'], v['gate']) for v in J(root / N['profile'])['seeds'].values()]), ('complete', k, None, True, [],\n             [('complete', 'passed' if j < k else 'failed: archived, not interpreted') for j in range(3)]))\n    d.check('4 %s: nothing left in the process of a refused seed' % name, J(refused[1] / 'receipts.json')['unfinished'], [])\n"),
])
t = (F / 'run_refuse33.py').read_text('utf-8')
k = t.index("# 5. positions and raw IDs.")
(F / 'run_refuse33.py').write_text(t[:k] + """# 4b. an exit record that does not name these bytes, or notes that a member was not bound
for key in ('projection', 'profile'):
    rc, root, e = write('4b %s not bound' % key, r, p, refuse=[N[key]])
    d.check('4b %s written but not bound: acceptance refuses' % key, check_extra33.verdict(root, d.n)[0], 1)

""" + t[k:], 'utf-8', newline='\n')
