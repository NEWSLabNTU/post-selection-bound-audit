"""What the first reviewer of version 40 and the refusal test found. Each replacement must occur exactly once."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('check_extra40.py',
    ("        if isinstance(x, list) and len(x) > LONGEST:\n",
     "        names_of_cells = kind == 'projection' and k == 'suppressed' and isinstance(x, list) and set(x) <= set(R.MARKS)      # what the small-cell rule holds back\n"
     "        if isinstance(x, list) and len(x) > LONGEST and not names_of_cells:\n"))
sub('check_records40.py',
    ("from fit29 import features\n", "from fit29 import features, items18_k31\n"),
    ("    F_statistics  same gate as F_product; every name", "    F_statistics  same gate as F_product, and the one the registered rule gives on its own row model_minus_CV; every name"),
    ("M1 acts where N6 does; C-train wherever there is an input to\n                  replace, no arm elsewhere;", "M1 acts where N6 does; C(F0) wherever there is an input to\n                  replace, no arm elsewhere;"),
    ("on C, S and N6 differ from\n                  C-eval only where they acted\n",
     "on C, S and N6 differ from\n                  C-eval only where they acted. An arm other than S said to have acted where its gain is that of C-eval bit for\n                  bit cannot be refused, since an act may change nothing: the number of such windows is told in a HELD line\n"),
    ("those of the F\n                  journal; a value is held back", "those of the F\n                  journal; switch and stay add up to the primary version, no more hits than losses or actions; a value is held back"),
    ("companion and raw-ID tables of the projection, the counts of hits, and which draw",
     "companion and raw-ID tables of the projection, its counts of hits, its split into switch and stay, and which draw"),
    ("        bad.append(who + 'another gate than F_product')\n",
     "        bad.append(who + 'another gate than F_product')\n"
     "    if t and t['model_minus_CV']['n'] > 4 and h['gate'] != fields31.gate(items18_k31.usability_gate(t)):\n"
     "        bad.append(who + 'the gate is not the one its own row model_minus_CV gives')\n"),
    ("        bad.append(who + 'C-train acts wherever it can, M1 where N6 does')\n", "        bad.append(who + 'C(F0) must act wherever it can, and M1 where N6 does')\n"),
    ("    one, six = on['N6-1se'], on['N6|F0']\n",
     "    for k, x in on.items():\n"
     "        same = int((x & (t[k] == t['baseline'])).sum())\n"
     "        if same and k != 'C|F0':\n"
     "            held.append(who + '%s is said to have acted in %d windows where its gain is that of C-eval bit for bit: acts that changed nothing, or abstentions told as acts' % (k, same))\n"
     "    one, six = on['N6-1se'], on['N6|F0']\n"),
    ("    r = d['raw_id']\n    for k in RAW:\n",
     "    a, b, c = p['variants']['switch'], p['variants']['stay'], p['primary']\n"
     "    for k in ('losses', 'actions', 'loss_hits', 'certified', 'agreement_hits'):\n"
     "        if None not in (a[k], b[k], c[k]) and a[k] + b[k] != c[k]:\n"
     "            bad.append(who + 'switch and stay do not add up to the primary version: ' + k)\n"
     "    for at, c in [('primary', c), *p['variants'].items()]:\n"
     "        if any(None not in (c[x], c[y]) and c[x] > c[y] for x, y in (('loss_hits', 'losses'), ('certified', 'actions'), ('agreement_hits', 'actions'))):\n"
     "            bad.append(who + 'more hits than losses or actions in ' + at)\n"
     "    r = d['raw_id']\n    for k in RAW:\n"))
sub('endpoint40.py',
    ("        if absent:\n            out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))\n",
     "        if absent and out['failure'] is None:                         # an absent record is named under its seed in any case\n            out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))\n"),
    ("category=PS.category_of(e)))\n    return writers._clean(out)\n",
     "category=PS.category_of(e)))\n    if out['pooled'] is None and out['reason'] is None:\n        out['reason'] = 'no pooled value: ' + out['failure']['category']\n    return writers._clean(out)\n"))
t = (F / 'run_records40.py').read_text('utf-8')
assert t.count("'C-train' if k == 'C|F0'") == 1 and t.count("'C-train acts wherever it can'") == 2
t = t.replace("'C-train' if k == 'C|F0'", "'C(F0) must act' if k == 'C|F0'").replace("'C-train acts wherever it can'", "'M1 where N6 does'")
a = "    variant('a flag in a window without an input to replace', 'F_acted',"
assert t.count(a) == 1
t = t.replace(a, '''    # An abstention told as an act, for the arms whose choice is stored nowhere else. It may be a true act that changed nothing: accepted, but told.
    tau = {k: [K.fields31.back(r['chosen'])['tau'] for r in x] for k, x in json.loads((folder / 'F_statistics').read_bytes().partition(b'\\n')[0])['choices'].items() if k != 'C|F0'}
    fold = [K.features.scenario_fold(x) for x in d.ids]
    def free(k, i):                                      # a window where no other rule forbids the act: finite threshold, and for N6 one below that of N6-1se
        return flags['replaceable'][i] == 1 and flags[k][i] == 0 and (k not in tau or tau[k][fold[i]] < np.inf) and (k[:2] != 'N6' or tau['N6-1se'][fold[i]] > tau[k][fold[i]])
    d.check('no act of the good seed has the gain of C-eval bit for bit', [x for x in K.verdict(folder)[4] if 'is said to have acted' in x], [])
    for k in ('CG|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'M2', 'N6|F0 and M1'):
        arms = k.split(' and ')
        i = next((i for i in range(d.n) if free(arms[0], i)), None)
        if i is None:
            print('       no such window for', k)
            continue
        f = out / ('told as an act ' + k.replace('|', ' '))
        shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*'))
        (f / 'F_acted').write_bytes(flag(lambda v: [v[q].__setitem__(i, 1.) for q in arms] and None, True)((folder / 'F_acted').read_bytes()))
        v = K.verdict(f)
        d.check('one abstention of %s told as an act, the counts too: accepted, and told' % k, (v[:4], sorted(x for x in v[4] if 'is said to have acted' in x)),
                ((0, [], 'accepted', []), sorted('F_acted: %s is said to have acted in 1 windows where its gain is that of C-eval bit for bit: acts that changed nothing, or abstentions told as acts' % x for x in arms)))
''' + a)
a = "    f = out / 'no F_acted'\n"
assert t.count(a) == 1
t = t.replace(a, '''    trio = ('F_statistics', 'F_product', 'F_acted')
    variant('upper limit of the gate moved in all three records', trio, head(lambda x: x['gate'].update(high=-.5)), 'its own row model_minus_CV')
    variant('point of the gate moved in all three records', trio, head(lambda x: x['gate'].update(point=x['gate']['point'] - 100)), 'its own row model_minus_CV')
    variant('windows of the gate changed in all three records', trio, head(lambda x: x['gate'].update(n=x['gate']['n'] - 1)), 'its own row model_minus_CV')
    variant('switch and stay exchanged for a copy of the Top-1 version', 'F_projection', document(lambda x: x['point']['variants'].update(switch=x['point']['variants']['top1'])), 'do not add up to the primary version')
    variant('five hits more than losses', 'F_projection', document(lambda x: (lambda c: c.update(loss_hits=c['losses'] + 5, L=(c['losses'] + 5) / c['losses']))(x['point']['variants']['switch'])), 'more hits than losses')
''' + a)
(F / 'run_records40.py').write_text(t, 'utf-8', newline='\n')
