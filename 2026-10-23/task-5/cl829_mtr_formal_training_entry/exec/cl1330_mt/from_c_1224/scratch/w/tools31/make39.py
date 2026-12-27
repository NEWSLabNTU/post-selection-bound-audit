"""projection39.py, endpoint39.py, profile39.py, mtr_sink39.py from the versions they supersede (kept)."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def make(old, new, *pairs):
    t = (F / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (old, a[:70], t.count(a))
        t = t.replace(a, b)
    (F / new).write_text(t, 'utf-8', newline='\n')
    print(new, len(t.splitlines()))
PAGE = 'REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'
make('projection33.py', 'projection39.py',
('''"""MTR WOMD (241), CL1334 supplement 02. CANDIDATE, not installed, issues nothing. Supersedes projection32.py (kept):
the note states the definitions, raw-ID counts keep a true zero and name what is held back. No number changes.
Projection and sign, extension site S7: arm F, S0 and every deletion. No predictor, no provider, no opening of labels.
''', '''"""MTR WOMD (241). CANDIDATE, not installed, issues nothing. Supersedes projection33.py (kept): the note, the reasons for
what is not computed and this text follow the registration page; the joint document says itself what is absent. No number
changes.
Projection and sign, extension site S7: arm F, S0 and every deletion. No predictor, no provider, no opening of labels.
Governing: ''' + PAGE + ''', Part A (275fcb66 when this was written; not signed yet).
'''),
('What is defined here is what differs for MTR, supplement 02 section 2:', 'What is defined here is what differs for MTR, section A3 of the page:'),
('''  - of the older companion table only top1 and min6 over deletions exist. fixed6, the replacement group and the two
    columns against six-mode movement have no definition for MTR and are given as absent.
''', '''  - of the older companion table only top1 and min6 over deletions are computed. fixed6 (a choice of scope), the
    replacement group and the two columns against six-mode movement are given as absent.
'''),
('''ABSENT = {'fixed6': 'no definition for MTR', 'replace': 'no definition for MTR',
          'magnitude_motion and sign_motion': 'movement over six matched modes has no definition for MTR'}
''', '''MOTION = 'absent: it averages over six matched modes, and every MTR input returns its own six raw IDs'
ABSENT = {'fixed6': 'absent: not computed, a choice of scope', 'replace': 'absent: the signed plan defines no replacement entry',
          'magnitude_motion': MOTION, 'sign_motion': MOTION}
'''),
('''NOTE = ('Site S7, MTR: an architecture-secondary extension site added by supplement 02 of CL1334, not one of the '
        'registered confirmatory sites S1 and S2, on the same scenes as they are. Arm F only, S0 and every deletion. '
''', '''NOTE = ('Site S7, MTR: an architecture-secondary extension site, not an original confirmatory site; definitions and '
        'readings: registration supplement MTR WOMD S7, Part A. S1, S5, S6 and S7 are read on one set, the WOMD evaluation '
        'set, and are not independent replications. Arm F only, S0 and every deletion. '
'''),
("    head, stage = dict(analysis=name(site), site_index=site, note=NOTE), 'wording'\n", "    head, stage = dict(analysis=name(site), site_index=site, note=NOTE, absent=ABSENT), 'wording'\n"))
make('profile33.py', 'profile39.py',
('CANDIDATE, not installed, issues nothing. Supersedes\nprofile32.py (kept). Item 12b,', 'CANDIDATE, not installed, issues nothing. Supersedes\nprofile33.py (kept; only the module it takes its helpers from has another name). Item 12b,'),
('from projection33 import', 'from projection39 import'))
make('endpoint36.py', 'endpoint39.py',
('''"""MTR WOMD (241), CL1334 supplement 04. CANDIDATE, not installed, issues nothing. Supersedes endpoint34.py (kept): the
numbers are the same; together() keeps the pooled values when only a seed that failed its gate is missing. Five descriptive endpoint
aggregates, arm F only, mm. Fields and definitions are those of the signed reader amendment 02 r5 (3f0745ea) section 1.
''', '''"""MTR WOMD (241). CANDIDATE, not installed, issues nothing. Supersedes endpoint36.py (kept): each seed's record holds the digest of
the ordered window list its rows came from, and passing seeds with different lists give no pooled band. The numbers are the
same. Five descriptive endpoint aggregates, arm F only, mm.
Governing: ''' + PAGE + ''', Part B (275fcb66 when this was written; not signed yet); its
fields and definitions are those of the signed reader amendment 02 r5 (3f0745ea) section 1.
'''),
('''equal weight, when at least two passed. Band of the pooled value: the reader's inherited scene bootstrap
(cl197_bootstrap): the first 2,000 rows of the shared draws, 2.5% and 97.5% quantiles; the seeds share each draw.
''', '''equal weight, when at least two passed. Band of the pooled value: the reader's inherited scene bootstrap
(cl197_bootstrap): the first 2,000 rows of the shared draws, 2.5% and 97.5% quantiles; the seeds share each draw, so
their ordered window lists must be the same. If they are not, the points stay, there is no band and the reason is given.
'''),
('''as such. But the draws are fixed and public to the reader of the file, so the means are 2,000 equations: where fewer than
2,000 windows can differ from zero, their single values can be solved from them. The records stay in the private folder.
''', '''as such. But the draws are fixed and public to the reader of the file, so the means are 2,000 equations: where 2,000
windows or fewer can differ from zero, their single values can be solved from them. The means stay in the seed's private
record and never enter the joint document.
'''),
('from projection33 import C, PS, need, writers', 'from projection39 import C, PS, need, writers'),
('''    """E, H, Hdel of one window; then its endpoints minus the truth, S0 and the replacements in menu order."""''',
 '''    """Name, E, H, Hdel of one window; then its endpoints minus the truth, S0 and the replacements in menu order."""'''),
("    return (q['S0_top1'], q['H_top1'], q['Hdel_top1']), end[0], end[kind == 2]\n", "    return m.sid, (q['S0_top1'], q['H_top1'], q['Hdel_top1']), end[0], end[kind == 2]\n"),
('    for i, (_, s0, swaps) in enumerate(rows):\n', '    for i, (_, _, s0, swaps) in enumerate(rows):\n'),
('''def seed(number, n, held, M, fit=None):
    """fit: the fitted seed, only when it passed the gate."""
''', '''def seed(number, ids, held, M, fit=None):
    """ids: the ordered window list. fit: the fitted seed, only when it passed the gate."""
'''),
("        rows = held.rows\n        need(len(rows) == n == M.shape[1] and len(M) >= REPLICATES, 'one row per window')\n        X = np.array([r[0] for r in rows])\n",
 "        rows, ids, n = held.rows, list(ids), len(ids)\n        need([r[0] for r in rows] == ids and n == M.shape[1] and len(M) >= REPLICATES, 'one row per window, in order')\n        X = np.array([r[1] for r in rows])\n"),
("        doc.update(windows=n, cells=cells,", "        doc.update(windows=n, order_sha256=C.ids_digest(ids), cells=cells,"),
("if k not in ('windows', 'cells', 'columns', 'replicates')}", "if k not in ('windows', 'order_sha256', 'cells', 'columns', 'replicates')}"),
('''def pooled(docs, passers, n):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT:
''', '''def pooled(docs, passers, n, band):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw and one window list."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT and band:
'''),
("        need(all(d['seed'] == s for s, d in have.items()) and len({d['windows'] for d in have.values()}) <= 1, 'one window list')\n",
 "        need(all(d['seed'] == s for s, d in have.items()), 'each record of its seed')\n"),
('''            out['pooled'] = pooled(have, passers, have[passers[0]]['windows'])
        absent =''', '''            need(len({have[s]['windows'] for s in passers}) == 1, 'one number of windows')
            same = len({have[s]['order_sha256'] for s in passers}) == 1
            out['pooled'] = pooled(have, passers, have[passers[0]]['windows'], same)
            if not same:
                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ_no_band'))
        absent ='''))
make('mtr_sink34.py', 'mtr_sink39.py',
('Supersedes mtr_sink32.py,', 'Supersedes mtr_sink34.py (this text only), mtr_sink32.py,'),
('''The same holds for the two members of supplement 02, MTR_F_PROJECTION_PRIVATE.json and MTR_F_PROFILE_PRIVATE.json,
and MTR_F_ENDPOINT_PRIVATE.json of supplement 04. They follow the statistics and take result.projection, .profile and
.endpoint as staged_r6.beside() left them.
''', '''The same holds for MTR_F_PROJECTION_PRIVATE.json and MTR_F_ENDPOINT_PRIVATE.json (registration supplement MTR WOMD S7, Parts A
and B) and MTR_F_PROFILE_PRIVATE.json (item 12b, evaluation side). They follow the statistics and take result.projection,
.profile and .endpoint as staged_r9.beside() left them.
'''),
('# The statistics tables, then supplements 02 and 04. Written', '# The statistics tables, then the three members beside them. Written'))
