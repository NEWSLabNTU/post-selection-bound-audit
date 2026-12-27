"""Version 34 of the acceptance programs, the made-up data and the simpler tests, from version 33."""
import re
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')

def rename(t):
    t = re.sub(r'\b(made|check_extra|check_records|check_code|ndpnet|old_journal|drive|run_[a-z]+)33\b', r'\g<1>34', t)
    return t.replace('staged_r5', 'staged_r6').replace('mtr_sink32', 'mtr_sink34')

def put(new, old, pairs, start=rename):
    t = start((F / old).read_text('utf-8'))
    for a, b in pairs:
        assert t.count(a) == 1, (new, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / new).write_text(t, 'utf-8', newline='\n')

if __name__ == '__main__':
  put = put
put('made34.py', 'made33.py', [
("Supersedes made32.py (kept)", "Supersedes made33.py (kept; its window with\nframe 19 missing had no acceleration, so both constant velocities were equal there)"),
("    if i == 7:\n", "    if i == 9:\n")])
put('old_journal34.py', 'old_journal33.py', [
('def without_fde(blob):', 'def without_fde(blob, formal=None):\n    """formal: digest of the new F journal, which the header of a C journal names."""'),
("    out = [wire(dict(h, version=2, columns=[c for c in h['columns'] if 'FDE' not in c]))]\n",
 "    assert (h['formal'] is None) == (formal is None)\n    out = [wire(dict(h, version=2, formal=formal, columns=[c for c in h['columns'] if 'FDE' not in c]))]\n")])
put('ndpnet34.py', 'ndpnet33.py', [])
put('run_ndpnet34.py', 'run_ndpnet33.py', [])
put('run_memory34.py', 'run_memory33.py', [])
put('run_reference34.py', 'run_reference33.py', [])

put('run_seed34.py', 'run_seed33.py', [
('  shift_FDE                     the per-window FDE number is moved by one window\n',
 '  ends_stream, ends_compute, ends_call   the same three places for the endpoint aggregates\n'
 '  FDE_column    an array with one FDE per window is added to F_statistics\n'),
('import profile33\n', 'import profile33\nimport endpoint34\n'),
('''if 'shift_FDE' in faults:
    right = staged.endpoint_gain
    staged.endpoint_gain = lambda fit, ends: d.np.roll(right(fit, ends), 1)
''', '''if 'ends_stream' in faults:
    endpoint34.window = tenth(endpoint34.window, stop)
if 'ends_compute' in faults:
    endpoint34.EP.scene_summary = stop
if 'FDE_column' in faults:
    right = staged.statistics_record
    staged.statistics_record = lambda out, z: (lambda h, v: (h, dict(v, x=out.errors)))(*right(out, z))
'''),
("t = time.time()\nz = staged", '''real_ends = endpoint34.seed


def keep_fit(number, n, held, M, fit=None):
    if fit is not None:                                  # for the independent comparison, made-up data only
        saved.update(calibration=fit.calibration.tolist(), n6=fit.n6_fixed.tolist(), s_choice=[int(k) for k in fit.s_choice],
                     acted={k: [bool(x) for x in fit.acted[k + '|F0']] for k in ('S', 'N6')})
    return real_ends(number, n, held, M, fit)


endpoint34.seed = stop if 'ends_call' in faults else keep_fit
t = time.time()
z = staged'''),
("'| unrecorded', z.unrecorded,\n", "'| endpoints', z.endpoint['status'], z.endpoint['failure'], '| unrecorded', z.unrecorded,\n"),
])

put('run_joint34.py', 'run_joint33.py', [
("always = {'F', 'F_product', 'F_statistics', 'F_projection', 'F_profile'}", "always = {'F', 'F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'}"),
("('primary', 'supplement', 'certificate', 'statistics', 'projection', 'profile', 'exit')]", "('primary', 'supplement', 'certificate', 'statistics', 'projection', 'profile', 'endpoint', 'exit')]"),
("            [(f / a).read_bytes() == without_fde((ref / s / a).read_bytes()) for a in ('F', 'C') if (f / a).exists()],\n",
 "            [(f / a).read_bytes() == without_fde((ref / s / a).read_bytes(), d.H((f / 'F').read_bytes()) if a == 'C' else None)\n             for a in ('F', 'C') if (f / a).exists()],\n"),
("    d.check(s + ': F and C journals", "    if x['passed']:\n        d.check(s + ': each C journal names its own F journal', [json.loads((g / 'C').read_bytes().split(b'\\n', 1)[0])['formal'] ==\n                d.H((g / 'F').read_bytes()) for g in (f, ref / s)], [True, True])\n    d.check(s + ': F and C journals"),
("d.check('exit record: pins and notes of the two new members, no second read',\n        ([e[k] == d.H((origin.root / N[k]).read_bytes()) for k in ('projection', 'profile')], e['projection_note'],\n         e['profile_note'], e['second_read_requested']), ([True, True], 'recorded', 'recorded', False))",
 "d.check('exit record: pins and notes of the three new members, no second read',\n        ([(e[k] == d.H((origin.root / N[k]).read_bytes()), e[k + '_note']) for k in ('projection', 'profile', 'endpoint')],\n         e['second_read_requested']), ([(True, 'recorded')] * 3, False))"),
("acceptance of the two new members", "acceptance of the three new members"),
("for q in ('projection', 'profile')] + [", "for q in ('projection', 'profile', 'endpoint')] + ["),
("for a in ('F_projection', 'F_profile', 'C_profile') if (f / a).exists()]", "for a in ('F_projection', 'F_profile', 'F_endpoint', 'C_profile') if (f / a).exists()]"),
("only pairs, triples, five metrics, 1000 replicates',\n        set(sizes) <= {0, 1, 2, 3, 5, 1000}", "only pairs, triples, five metrics, replicates',\n        set(sizes) <= {0, 1, 2, 3, 5, 1000, 2000}"),
])

put('run_missing34.py', 'run_missing33.py', [
("shutil.copy(here / 'projection33.py', scratch)\n", "for p in ('projection33.py', 'profile33.py', 'endpoint34.py'):\n    shutil.copy(here / p, scratch)\n")])
put('check_code34.py', 'check_code33.py', [
("('orig/staged.py', 'staged_r6.py', 7)", "('orig/staged.py', 'staged_r6.py', 7)")])
put('run_scale34.py', 'run_scale33.py', [
('import profile33\n', 'import profile33\nimport endpoint34\n'),
('p, q = projection33.Held(K), profile33.Held(profile33.window)\n', 'p, q, u = projection33.Held(K), profile33.Held(profile33.window), profile33.Held(endpoint34.window)\n'),
('    q.add(a, w, m.history, 1.)\n', '    q.add(a, w, m.history, 1.)\n    u.add(m, a, w)\n'),
("counters = (ctypes", '''ends = profile33.Held(None)
ends.rows = [((1000., 10., 5.), rng.normal(size=2), rng.normal(size=(62, 2))) for _ in range(n)]
fit = NS(calibration=.01 * rng.normal(size=(n, 30, 2)), n6_fixed=.01 * rng.normal(size=(n, 30, 2)), s_choice=np.arange(n) % 62,
         acted={'S|F0': np.ones(n, bool), 'N6|F0': np.ones(n, bool)})
t = time.time()
z = endpoint34.seed(20261006, n, ends, draws, fit)
print('endpoint aggregates %s %s in %.1f s' % (z['status'], z['failure'], time.time() - t))
counters = (ctypes'''),
("d.check('both complete', (x['status'], y['status']), ('complete', 'complete'))", "d.check('all complete', (x['status'], y['status'], z['status']), ('complete',) * 3)")])

put('check_extra34.py', 'check_extra33.py', [
('"""Acceptance of the two members of supplement 02 and reply 03 in the private folder. Supersedes check_extra32.py (kept),\nwhich let incomplete files pass. Opens the two members, the exit record and KEYS33.txt; no seed record.\n',
 '"""Acceptance of the three members of supplements 02 and 04 and reply 03 in the private folder. Supersedes\ncheck_extra33.py (kept): the endpoint aggregates are new, the rest is unchanged. Opens the three members, the statistics\nmember (S0 FDE of the native totals), the exit record and KEYS33.txt; no seed record.\n'),
('  - identity: seed, site, donors,', '  - endpoint aggregates: five fields, points and pooled points by the registered program, H and Hdel between 0 and E,\n    E equal to the S0 FDE of the native totals;\n  - identity: seed, site, donors,'),
("The 1000 replicates are not in these files. They are in each seed's sealed F_projection,", "The replicates are not in these files. They are in each seed's sealed F_projection and F_endpoint,"),
('import projection33 as P3\nimport profile33 as P2\n', 'import projection33 as P3\nimport profile33 as P2\nimport endpoint34 as P4\n'),
("profile='MTR_F_PROFILE_PRIVATE.json')\n", "profile='MTR_F_PROFILE_PRIVATE.json', endpoint='MTR_F_ENDPOINT_PRIVATE.json')\nSTATISTICS = 'MTR_F_STATISTICS_PRIVATE.json'\n"),
("def verdict(folder, windows):\n", '''def endpoint(d, windows, passers, native):
    """native: per seed the totals of the statistics member."""
    bad, held, cells = [], [], {}
    if d.get('status') != 'complete':
        f = d.get('failure') or {}
        bad.append('endpoint aggregates, joint step: %s %s' % (f.get('stage'), f.get('category')))
        bad += ['endpoint %s: %s%s' % (s, x['failure']['category'], ''.join(' (%s: %s)' % kv for kv in (d.get('records') or {}).get(s, {}).items()))
                for s, x in (d.get('seeds') or {}).items() if x['status'] != 'complete']
        return bad, held
    if (d['analysis'], d['note'], d['frame'], d['passing'], sorted(d['seeds'])) != (P4.ITEM, P4.NOTE, 30, passers, sorted(SEEDS)):
        bad.append('endpoint aggregates: name, note, frame or passing seeds')
    for s in SEEDS:
        x, who, ok = d['seeds'][s], 'endpoint ' + s, int(s) in passers
        if (x['status'], x['seed'], x['arm'], x['unit'], x['windows'], x['adapter_sha256']) != ('complete', int(s), 'F', 'mm', windows, P4.ADAPTER):
            bad.append(who + ': another seed, arm, unit, window list or program')
        if x['gate'] != ('passed' if ok else 'failed: archived, not interpreted'):
            bad.append(who + ': gate mark')
        c = cells[int(s)] = x['cells']
        try:
            P4.EP.check_seed(c, windows, ok)
        except Exception:
            bad.append(who + ': fields')
            continue
        if windows <= 4:
            held += ['%s: %s' % (who, k) for k in c]
        elif not all(0 <= c[k]['point'] <= c['E_FDE']['point'] for k in ('H_FDE', 'Hdel_FDE')):
            bad.append(who + ': a gain below zero or above the error')
        elif ok and abs(c['E_FDE']['point'] - native[s]['S0_FDE30_mm']) > 1e-9:
            bad.append(who + ': E_FDE is not the S0 FDE of the native totals')
    if len({json.dumps(c, sort_keys=True) for c in cells.values()}) != len(SEEDS):
        bad.append('endpoint: the cells of one seed stand twice')
    p = d['pooled']
    if len(passers) < 2:
        bad += [] if p is None and d['reason'] else ['endpoint: a pooled value without two passing seeds']
    elif not bad:
        want = P4.pool(cells, passers, windows)
        if {k: {q: v for q, v in x.items() if q != 'ci95'} for k, x in p.items()} != want:
            bad.append('endpoint: pooled value is not the mean over the passing seeds')
        elif windows > 4:
            bad += ['endpoint: band of ' + k for k, x in p.items() if not band(x.get('ci95'))]
        if d['reason'] is not None or d['label'] != (P4.TWO if len(passers) == 2 else None):
            bad.append('endpoint: label')
    return bad, held


def verdict(folder, windows):
'''),
("    for k, check in (('projection', lambda d: projection(d, windows, passers)), ('profile', lambda d: profile(d, windows, passers, e))):\n",
 "    native = lambda: json.loads((folder / STATISTICS).read_bytes())['beside_the_tables']['native_top1']\n"
 "    for k, check in (('projection', lambda d: projection(d, windows, passers)), ('profile', lambda d: profile(d, windows, passers, e)),\n"
 "                     ('endpoint', lambda d: endpoint(d, windows, passers, native()))):\n"),
])
put('drive34.py', 'drive33.py', [
("records/r4/", "records/r5/"), ("'records/r4'", "'records/r5'"),
("'C_breaks', 'shift_FDE'):", "'C_breaks', 'ends_stream',\n          'ends_compute', 'ends_call', 'FDE_column'):"),
("'F_statistics', 'F_projection', 'F_profile', 'C_profile')", "'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile')"),
("                           'C_profile', 'C_profile_2')", "                           'F_endpoint', 'F_endpoint_2', 'C_profile', 'C_profile_2')"),
("'records_shifted': ['check_records34.py', *D('s06_shift_FDE')],\n", "'records_column': ['check_records34.py', *D('s06_FDE_column')],\n"),
("name == 'records_shifted'", "name == 'records_column'"),
("lines = [time", '''third = {'endpointA': ['run_endpoint34.py', *D('jointA/aggregate', 's06', 's07', 's08')],
         'endpointB': ['run_endpoint34.py', *D('jointB/aggregate', 's06', 's07_refused', 's08')]}
lines = [time'''),
("for group in (first, second):", "for group in (first, second, third):"),
])
