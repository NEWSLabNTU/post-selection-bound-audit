"""run_refuse36.py, run_endpoint36.py, run_scale36.py, check_code36.py and drive36.py: the parts that are new."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
name = 'run_refuse36.py'
t = (F / name).read_text('utf-8')


def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (name, t.count(old), old[:90])
    t = t.replace(old, new)


sub('''def joint(folders, change=lambda f, arm, b: b):
    parts = {}
    for f in folders:
        x = staged.restore(J(f / 'receipts.json')['handed'], lambda arm: change(f, arm, (f / arm).read_bytes()), d.index)
''', '''def joint(folders, change=lambda f, arm, b: b, state='receipts.json'):
    """state='finished.json': a seed that the parent finished later; its new records stand in <folder>/later."""
    parts = {}
    for f in folders:
        done = state if (f / state).exists() else 'receipts.json'
        place = lambda arm: f / arm if (f / arm).exists() or done == 'receipts.json' else f / 'later' / arm
        x = staged.restore(J(f / done)['handed'], lambda arm: change(f, arm, place(arm).read_bytes()), d.index)
''')
sub("four = lambda root:", "where = lambda folders: [[f] + [f / 'later'] * (f / 'later').exists() for f in folders]\nfour = lambda root:")
sub("check_extra36.verdict(root, d.n)[:2][1]), (0, []))", "check_extra36.verdict(root, d.n, where(good))[:2]), (0, (2, [])))")
sub("    d.check('1 %s: what it was given stays in the process, and the parent is told' % name, 'held' in x['unfinished'], True)\n", '''    also = ['C_profile'] * (name in ('bias_stream', 'bias_compute'))
    d.check('1 %s: what it was given stays in the process, and the parent is told which' % name, (x['held'], x['unfinished']), (True, [REC[which]] + also))
''')
sub("    code, absent, held = check_extra36.verdict(root, d.n)\n    d.check('1 %s: tables,", "    code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])\n    d.check('1 %s: tables,")
sub("            (0, True, False, 1, True))\n    print('       named:', absent)\n", '''            (0, True, False, 1, True))
    print('       named:', absent)
    x = J(f / 'finished.json')
    late = sorted(p.name for p in (f / 'later').iterdir())
    q, t, _ = joint([f] + good[1:], state='finished.json')
    rc, root, e = write('1 finished ' + name, q, t)
    d.check('1 %s: finished later in the same process, on a fresh folder: nothing open, no source with truth opened again' % name,
            (x['left'], x['held'], late, x['reads']), ([], False, sorted(a + '_2' for a in [REC[which]] + also), dict(reads_ok)))
    d.check('1 %s: and then every member has the bytes of the good run and is accepted' % name,
            (rc, four(root) == main, [J(root / N[k]) == body[k] for k in body], check_extra36.verdict(root, d.n, where([f] + good[1:]))[:2],
             check_records36.verdict(f, f / 'later')), (0, True, [True] * 3, (2, []), (0, [])))
    if x['refused']:
        d.check('1 %s: a second pass that stops early or is out of order is refused and changes nothing' % name, x['refused'],
                [['stops early', 'refused', True], ['out of order', 'refused', True]])
''')
sub("            ([True] * 5, {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}, {}))", "            ([True] * 5, reads_ok, {}))")
sub("# 1. a fault inside", "reads_ok = {'F': d.n, 'second view': d.n, 'C': d.n, 'O_CERT': d.n}\n# 1. a fault inside")
sub("code, absent, held = check_extra36.verdict(root, d.n)\nd.check('1 the C stream breaks", "code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])\nd.check('1 the C stream breaks")
sub("([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))", "([True] * 6, 'ValueError', 1, [Z + ': C_failed_ValueError']))\nd.check('1 the C stream breaks: nothing of F is open, C is not offered again', (x['unfinished'], x['held']), ([], False))")
sub("code, absent, held = check_extra36.verdict(root, d.n)\nd.check('2 both writes", "code, absent, held = check_extra36.verdict(root, d.n, [[f], [good[1]], [good[2]]])\nd.check('2 both writes")
sub("print('       named:', absent)\nfor k in ('projection', 'profile', 'endpoint'):\n", '''print('       named:', absent)
# finished later: these four, then a seed of which nothing but the two journals was stored
for g, arms in ((f, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']), (runs / 's06_write_none', [a for a in ALL if a not in ('F', 'C')])):
    x, y = J(g / 'receipts.json'), J(g / 'finished.json')
    d.check('2 %s: these exist only in the process, and the parent is told' % g.name, (sorted(x['unfinished']), x['held'],
            sorted(a for a in x['handed']['receipts'] if a in arms or a[:-2] in arms)), (sorted(arms), True, []))
    q, t, _ = joint([g] + good[1:], state='finished.json')
    rc, root, e = write('2 finished ' + g.name, q, t)
    d.check('2 %s: written later on a fresh folder: the seven tables and members as in the good run, accepted' % g.name,
            (y['left'], sorted(p.name for p in (g / 'later').iterdir()), rc, four(root) == main, [bare(J(root / N[k])) == bare(body[k]) for k in body],
             check_extra36.verdict(root, d.n, where([g] + good[1:]))[:2], check_records36.verdict(g, g / 'later')),
            ([], sorted(a + '_3' for a in arms), 0, True, [True] * 3, (2, []), (0, [])))
    d.check('2 %s: each array and document has the bytes of the good record' % g.name, [a for a in arms if (g / 'later' / (a + '_3')).read_bytes().replace(
            (a + '_3').encode(), a.encode(), 1) != (good[0] / a).read_bytes()], [])
f = runs / 's06_no_status'
x, y = J(f / 'receipts.json'), J(f / 'finished.json')
q, t, _ = joint([f] + good[1:], state='finished.json')
rc, root, e = write('2 finished no_status', q, t)
d.check('2 all four analyses return something that is not a document: the seed goes on, C is read, all four named, finished later',
        ([(f / a).read_bytes() == (good[0] / a).read_bytes() for a in ARMS], x['reads'], x['unfinished'], y['left'], rc, four(root) == main,
         [J(root / N[k]) == body[k] for k in body]),
        ([True] * 5, reads_ok, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile'], [], 0, True, [True] * 3))
for k in ('projection', 'profile', 'endpoint'):
''')
sub("check_extra36.verdict(root, d.n)[0]", "check_extra36.verdict(root, d.n, where(good))[0]", 4)
sub("check_extra36.verdict(root, d.n)[1]", "check_extra36.verdict(root, d.n, where(good))[1]")
sub('''    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    (folder / N['statistics']).write_bytes(statistics)
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return check_extra36.verdict(folder, d.n)


d.check('3 the unchanged members are accepted', accept('unchanged', body)[:2], (2, []))
''', '''    pins = {}
    for key in x:
        (folder / N[key]).write_bytes(sink.wire(x[key]))
        pins[key] = d.H((folder / N[key]).read_bytes())
    (folder / N['exit']).write_bytes(sink.wire(dict(exit_ok, **pins)))
    return check_extra36.verdict(folder, d.n, where(good))


body['statistics'] = J(out / 'ok' / N['statistics'])
d.check('3 the unchanged members are accepted', accept('unchanged', body)[:2], (2, []))
ROWS = [1.] * d.n
R = {s: np.array(json.loads((f / 'F_endpoint').read_bytes().partition(b'\\n')[0])['document']['replicates']) for s, f in zip(d.SEEDS, good)}
Q = lambda x: np.quantile(x, [.025, .975]).tolist()
''')
sub("statistics = (out / 'ok' / N['statistics']).read_bytes()\n", '')
sub("        ('empty disclosure', 'projection', lambda x: x.update(disclosure=''))):", '''        ('empty disclosure', 'projection', lambda x: x.update(disclosure='')),
        # a list with one value per window, under a neutral name, a known one, and by window name
        *[('list per window, %s, %s' % (k, at), k, lambda x, c=c: c(x).update(last=ROWS)) for k, at, c in (
            ('projection', 'top', lambda x: x), ('projection', 'inside a seed', P), ('projection', 'inside raw_id', lambda x: P(x)['raw_id']),
            ('projection', 'inside records', lambda x: x['records']), ('projection', 'inside site', lambda x: x['site']),
            ('profile', 'top', lambda x: x), ('profile', 'inside a seed', P), ('profile', 'inside C', lambda x: x['certificate'][s7]),
            ('profile', 'inside records', lambda x: x['records']), ('endpoint', 'top', lambda x: x), ('endpoint', 'inside a seed', P),
            ('endpoint', 'inside a cell', lambda x: P(x)['cells']['E_FDE']), ('endpoint', 'inside the pooled part', lambda x: x['pooled']),
            ('endpoint', 'inside records', lambda x: x['records']), ('statistics', 'top', lambda x: x),
            ('statistics', 'beside the tables', lambda x: x['beside_the_tables']), ('statistics', 'inside a table', lambda x: x['gates'][s7]),
            ('statistics', 'inside native_top1', lambda x: x['beside_the_tables']['native_top1'][s7]))],
        *[('list per window under a known name, ' + k, k, lambda x: x.update(records=ROWS)) for k in ('projection', 'profile', 'endpoint')],
        ('one number per window by window name', 'endpoint', lambda x: P(x).update(windows=dict(zip(d.ids, ROWS)))),
        ('replicates left in the member', 'endpoint', lambda x: P(x).update(replicates=R[b].tolist())),
        ('endpoint band moved by 1 m', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=[v + 1000 for v in x['pooled']['E_FDE']['ci95']])),
        ('endpoint band of H given to E', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=x['pooled']['H_FDE']['ci95'])),
        ('endpoint band of one seed', 'endpoint', lambda x: x['pooled']['E_FDE'].update(ci95=Q(R[a][:, 0]))),
        ('endpoint band of two of the three', 'endpoint', lambda x: x['pooled']['H_FDE'].update(ci95=Q((R[a][:, 1] + R[b][:, 1]) / 2))),
        ('joint interval of the projection moved', 'projection', lambda x: x['site']['intervals']['L'].update(interval=[0., 1.])),
        ('support counts blank', 'projection', lambda x: P(x).update(support=None)),
        ('12b unit gone', 'profile', lambda x: P(x).pop('unit')),
        ('12b unit changed', 'profile', lambda x: P(x).update(unit='mm')),
        ('12b band of another cell', 'profile', lambda x: P(x)['cells']['mean64_30_all'].update(A95=P(x)['cells']['CV_30_all']['A95'])),
        ('12b one seed twice, renamed, both arms', 'profile', lambda x: [x[q].update({s6: dict(x[q][s7], seed=a)}) for q in ('seeds', 'certificate')]),
        ('a table value moved', 'statistics', lambda x: x['gates'][s7]['E'].update(mean=x['gates'][s7]['E']['mean'] + 1e-9)),
        ('native totals of one seed gone', 'statistics', lambda x: x['beside_the_tables']['native_top1'].pop(s7))):''')
sub("# 4. gates: one seed passes, none passes", '''exit_ok, right = dict(exit_ok, second_read_requested=True), exit_ok
d.check('3 an exit record that asks for a second read: refused', accept('second read', body)[:2], (1, ['exit record: a second read']))
exit_ok = right
d.check('3 the sealed records of two seeds exchanged: refused', check_extra36.verdict(out / 'ok', d.n, where([good[1], good[0], good[2]]))[0], 1)
d.check('3 no sealed records given: refused', check_extra36.verdict(out / 'ok', d.n, [[], [], []])[0], 1)

# 3b. two seeds passed, the endpoint record of the third is absent: the pooled values stay, the document is not complete
ends = lambda f: json.loads((f / 'F_endpoint').read_bytes().partition(b'\\n')[0])['document']
docs = {a: ends(good[0]), b: ends(runs / 's07_refused'), c: ends(good[2])}
whole, less, none = (endpoint36.together(dict(docs, **x), [a, c]) for x in ({}, {b: None}, {a: None}) for x in [{k: v for k, v in x.items()}]) if False else (
    endpoint36.together(docs, [a, c]), endpoint36.together({**docs, b: None}, [a, c]), endpoint36.together({**docs, a: None}, [a, c]))
d.check('3b record of the refused seed absent: pooled values unchanged, document failed, the seed named',
        (whole['status'], less['status'], less['pooled'] == whole['pooled'], less['failure']),
        ('complete', 'failed', True, dict(stage='joint', category='seed_record_absent', seeds=[s7])))
d.check('3b record of a passing seed absent: nothing pooled', (none['status'], none['pooled'], none['failure']['seeds']), ('failed', None, [s6]))

# 4. gates: one seed passes, none passes''')
sub('''whole, less, none = (endpoint36.together(dict(docs, **x), [a, c]) for x in ({}, {b: None}, {a: None}) for x in [{k: v for k, v in x.items()}]) if False else (
    endpoint36.together(docs, [a, c]), endpoint36.together({**docs, b: None}, [a, c]), endpoint36.together({**docs, a: None}, [a, c]))
''', '''whole, less, none = (endpoint36.together({**docs, **x}, [a, c]) for x in ({}, {b: None}, {a: None}))
''')
sub("    code, absent, held = check_extra36.verdict(root, d.n)\n    d.check('4 %s: complete", "    code, absent, held = check_extra36.verdict(root, d.n, where(folders))\n    d.check('4 %s: complete")
sub("import check_extra36\n", "import check_extra36\nimport check_records36\n")
sub("bare = lambda z:", "bare = lambda z:")
(F / name).write_text(t, 'utf-8', newline='\n')
print('verdict calls without records:', t.count('verdict(root, d.n)'))

name = 'run_endpoint36.py'
t = (F / name).read_text('utf-8')
sub("K.record((folder", "K.X.record((folder")
(F / name).write_text(t, 'utf-8', newline='\n')

name = 'drive36.py'
t = (F / name).read_text('utf-8')
sub("ONE = dict(os.environ, **{", "REG = Path(__file__).resolve().parents[4] / 'cl1329_keyan11/da29/r2/collect_01'                  # holds fit29\nONE = dict(os.environ, PYTHONPATH=str(REG), **{")
sub("          'ends_compute', 'ends_call', 'FDE_column'):", "          'ends_compute', 'ends_call', 'no_status', 'FDE_column'):")
sub("D = lambda *names:", '''runs['s06_write_none'] = (six, 'good', 'raw', *[a + q for a in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint',
                                                                 'C_product', 'C_profile') for q in ('', '_2')])
D = lambda *names:''')
sub("for s in ('06', '07', '08')},\n          'records_refused'", "for s in ('06', '07', '08', '07_refused')},\n          'records_refused'")
sub("third = {", '''A = ('s06', 's07', 's08')
third = {'extraA': ['check_extra36.py', *D('jointA/aggregate'), '25', *D(*A)],
         'extraB': ['check_extra36.py', *D('jointB/aggregate'), '25', *D('s06', 's07_refused', 's08')],
         'extra_wrong': ['check_extra36.py', *D('jointB/aggregate'), '25', *D(*A)],
         'extra_late': ['check_extra36.py', *D('refuse/1 finished paths_stream'), '25', *D('s06_paths_stream', 's07', 's08')],
         'extra_late2': ['check_extra36.py', *D('refuse/1 finished paths_stream'), '25', '%s,%s' % tuple(D('s06_paths_stream', 's06_paths_stream/later')), *D('s07', 's08')],
         ''')
sub("    want = 1 if name == 'records_column' else 0\n", "    want = {'records_column': 1, 'extra_wrong': 1, 'extra_late': 1, 'extraA': 2, 'extraB': 2, 'extra_late2': 2}.get(name, 0)\n")
(F / name).write_text(t, 'utf-8', newline='\n')

name = 'run_scale36.py'
t = (F / name).read_text('utf-8')
print(t[-1900:])
