"""run_refuse34.py: the endpoint aggregates join every fault, write and change test."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from edit34a import rename, F
t = rename((F / 'run_refuse33.py').read_text('utf-8'))
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90])
    t = t.replace(a, b)
sub("import profile33\n", "import profile33\nimport endpoint34\n")
sub("ALL = ARMS + ('F_projection', 'F_profile', 'C_profile')", "ALL = ARMS + ('F_projection', 'F_profile', 'F_endpoint', 'C_profile')")
sub("body = {k: J(root / N[k]) for k in ('projection', 'profile')}", "body = {k: J(root / N[k]) for k in ('projection', 'profile', 'endpoint')}")
sub("S, X, Z = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006'\n",
    "S, X, Z, W = 'projection 20261006', 'item 12b, arm F, 20261006', 'item 12b, arm C, 20261006', 'endpoint 20261006'\n")
sub("REC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile'}", "REC = {S: 'F_projection', X: 'F_profile', Z: 'C_profile', W: 'F_endpoint'}")
sub("('cert_call', 'not run', 'unexpected_ValueError', Z)):", "('cert_call', 'not run', 'unexpected_ValueError', Z),\n"
    "        ('ends_stream', 'stream', 'unexpected_ValueError', W), ('ends_compute', 'compute', 'unexpected_ValueError', W),\n"
    "        ('ends_call', 'call', 'unexpected_ValueError', W)):")
sub("same bytes, item 12b of C alone named", "same bytes, item 12b of C alone named")
sub("F side and both F analyses same bytes", "F side and the three F analyses same bytes")
sub("('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile')],\n         x['handed']['failure'], code, absent), ([True] * 5,",
    "('F', 'F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint')],\n         x['handed']['failure'], code, absent), ([True] * 6,")
sub("(['C_profile', 'F_profile', 'F_projection', 'F_statistics'], ['C_profile_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2'])",
    "(['C_profile', 'F_endpoint', 'F_profile', 'F_projection', 'F_statistics'],\n         ['C_profile_2', 'F_endpoint_2', 'F_profile_2', 'F_projection_2', 'F_statistics_2'])")
sub("J(root / N['projection'])['records']['20261006']), ([0] + main, [True, True], {'F_projection': 'OSError'}))",
    "J(root / N['projection'])['records']['20261006']), ([0] + main, [True] * 3, {'F_projection': 'OSError'}))")
sub("for w in (S, X, Z)], x['reads']['F'],", "for w in (S, X, Z, W)], x['reads']['F'],")
sub("(0, True, 1, [True] * 3, d.n, ['F_projection', 'F_profile', 'C_profile']))", "(0, True, 1, [True] * 4, d.n, ['F_projection', 'F_profile', 'F_endpoint', 'C_profile']))")
sub("# 2. the write of the two records", "# 2. the write of the records")
sub("for k in ('projection', 'profile'):\n    for name, kw", "for k in ('projection', 'profile', 'endpoint'):\n    for name, kw")
sub("e['projection_note'], e['profile_note']), ('interrupt passed on', True, 'record raised KeyboardInterrupt', 'recorded'))",
    "e['projection_note'], e['profile_note'], e['endpoint_note']),\n        ('interrupt passed on', True, 'record raised KeyboardInterrupt', 'recorded', 'recorded'))")
sub("the later member and the exit record are written", "the later members and the exit record are written")
sub("del bare.projection, bare.profile\n", "del bare.projection, bare.profile, bare.endpoint\n")
sub("for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z)):", "for arm, which in (('F_projection', S), ('F_profile', X), ('C_profile', Z), ('F_endpoint', W)):")
sub("fault, projection33.together = projection33.together, lambda *a: 1 / 0\n", '''fault, endpoint34.together = endpoint34.together, lambda *a: 1 / 0
q, t, z = joint(good)
endpoint34.together = fault
rc, root, e = write('2 endpoint beside raises', q, t)
d.check('2 the joint step of the endpoint aggregates raises: tables, projection and item 12b kept, acceptance refuses',
        (rc, four(root) == main, [J(root / N[k]) == body[k] for k in ('projection', 'profile')], check_extra34.verdict(root, d.n)[0]),
        (0, True, [True, True], 1))
fault, projection33.together = projection33.together, lambda *a: 1 / 0
''')
sub("def accept(name, x):\n    \"\"\"The two members", "statistics = (out / 'ok' / N['statistics']).read_bytes()\n\n\ndef accept(name, x):\n    \"\"\"The three members")
sub("    (folder / N['exit']).write_bytes(", "    (folder / N['statistics']).write_bytes(statistics)\n    (folder / N['exit']).write_bytes(")
sub("d.check('3 the unchanged pair is accepted'", "d.check('3 the unchanged members are accepted'")
sub("        ('a cell of item 12b gone',", '''        *[('endpoint %s of one seed gone' % f, 'endpoint', lambda x, f=f: P(x)['cells'].pop(f)) for f in endpoint34.NATIVE + endpoint34.PAIRS],
        *[('endpoint %s pooled gone' % f, 'endpoint', lambda x, f=f: x['pooled'].pop(f)) for f in endpoint34.NATIVE + endpoint34.PAIRS],
        ('endpoint pooled moved by 1e-9', 'endpoint', lambda x: x['pooled']['W2_FDE'].update(point=x['pooled']['W2_FDE']['point'] + 1e-9)),
        ('endpoint pooled is one seed', 'endpoint', lambda x: x['pooled']['H_FDE'].update(point=P(x)['cells']['H_FDE']['point'])),
        ('endpoint pooled absent', 'endpoint', lambda x: x.update(pooled=None)),
        ('endpoint band reversed', 'endpoint', lambda x: x['pooled']['E_FDE']['ci95'].reverse()),
        ('endpoint band absent', 'endpoint', lambda x: x['pooled']['E_FDE'].pop('ci95')),
        ('endpoint standard error absent', 'endpoint', lambda x: P(x)['cells']['W4_FDE'].pop('se_mm')),
        ('endpoint gain above the error', 'endpoint', lambda x: P(x)['cells']['H_FDE'].update(point=1e6)),
        ('endpoint seeds swapped', 'endpoint', swap),
        ('endpoint one seed twice', 'endpoint', lambda x: x['seeds'].update({s6: x['seeds'][s7]})),
        ('endpoint one seed twice, renamed', 'endpoint', lambda x: x['seeds'].update({s6: dict(x['seeds'][s7], seed=a)})),
        ('endpoint E moved', 'endpoint', lambda x: P(x)['cells']['E_FDE'].update(point=P(x)['cells']['E_FDE']['point'] + 1e-6)),
        ('endpoint seed failed', 'endpoint', lambda x: x['seeds'].update({s7: endpoint34.not_run(b, 'made up')})),
        ('endpoint gate mark gone', 'endpoint', lambda x: P(x).pop('gate')),
        ('endpoint one window fewer', 'endpoint', lambda x: P(x).update(windows=d.n - 1)),
        ('endpoint note gone', 'endpoint', lambda x: x.update(note='')),
        ('endpoint another program', 'endpoint', lambda x: P(x).update(adapter_sha256='f' * 64)),
        ('a cell of item 12b gone',''')
sub("             [('complete', 'passed' if j < k else 'failed: archived, not interpreted') for j in range(3)]))\n",
    '''             [('complete', 'passed' if j < k else 'failed: archived, not interpreted') for j in range(3)]))
    y = J(root / N['endpoint'])
    d.check('4 %s: three endpoint fields of every seed, W4 and W2 only of a passing one, nothing pooled, the reason given' % name,
            ([len(v['cells']) for v in y['seeds'].values()], y['pooled'], bool(y['reason'])), ([5 if j < k else 3 for j in range(3)], None, True))
''')
sub("for key in ('projection', 'profile'):\n    rc, root, e = write('4b", "for key in ('projection', 'profile', 'endpoint'):\n    rc, root, e = write('4b")
(F / 'run_refuse34.py').write_text(t, 'utf-8', newline='\n')
