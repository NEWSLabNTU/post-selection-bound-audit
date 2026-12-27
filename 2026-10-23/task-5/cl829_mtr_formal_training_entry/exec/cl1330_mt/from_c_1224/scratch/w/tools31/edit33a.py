"""projection33.py from projection32.py: the findings of the first review, nothing in the arithmetic."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'projection32.py').read_text('utf-8')
for a, b in (
('"""MTR WOMD (241), CL1334 supplement 02. CANDIDATE, not installed, issues nothing.\n',
 '"""MTR WOMD (241), CL1334 supplement 02. CANDIDATE, not installed, issues nothing. Supersedes projection32.py (kept):\nthe note states the definitions, raw-ID counts keep a true zero and name what is held back. No number changes.\n'),
("""NOTE = ('Site S7, MTR: an architecture-secondary extension site added by supplement 02 of CL1334, not one of the '
        'registered confirmatory sites S1 and S2.')
""", """NOTE = ('Site S7, MTR: an architecture-secondary extension site added by supplement 02 of CL1334, not one of the '
        'registered confirmatory sites S1 and S2, on the same scenes as they are. Arm F only, S0 and every deletion. '
        'Main version: of the six raw IDs each input itself retained, the one with the least true ADE; an exact tie '
        'goes to the lowest raw ID, where addendum v0.10 keeps the probability winner; switched means that the raw ID '
        'changed. Top-1 version: the most probable of all 64, retained or not. A seed listed as usability_gate did not '
        'pass the gate: nothing was computed for it, no analysis failed.')
"""),
("""def identity(rows):
    \"\"\"Raw-ID changes over all deletions. With four or fewer windows only the number of windows stays.\"\"\"
    def cell(masks):
        windows = sum(bool(m.any()) for m in masks)
        return dict(windows=windows, actions=int(sum(m.sum() for m in masks)) if windows > C.SUPPRESS_AT else None)
""", """def identity(rows):
    \"\"\"Raw-ID changes over all deletions. With one to four windows only the number of windows stays, and it says so.\"\"\"
    def cell(masks):
        windows, actions = sum(bool(m.any()) for m in masks), int(sum(m.sum() for m in masks))
        small = 0 < windows <= C.SUPPRESS_AT
        return dict(windows=windows, actions=None if small else actions, **(dict(suppressed_small_cell=True) if small else {}))
"""),
):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
(F / 'projection33.py').write_text(t, 'utf-8', newline='\n')
t = (F / 'projection33.py').read_text('utf-8')
for a, b in (
("def bindings():\n    return writers._clean(dict(PB.product_bindings(), mtr_adapter_sha256=C.sha256_file(__file__)))\n",
 "ADAPTER = C.sha256_file(__file__)                                  # on import, so before any label\n\n\ndef bindings():\n    return writers._clean(dict(PB.product_bindings(), mtr_adapter_sha256=ADAPTER))\n"),
("""def not_run(number, category, site=SITE):
    return dict(analysis=name(site), status='failed', seed=number, site_index=site,
                failure=dict(stage='gate', category=category))
""", """def not_run(number, category, stage='gate', site=SITE):
    return dict(analysis=name(site), status='failed', seed=number, site_index=site,
                failure=dict(stage=stage, category=category))
"""),
("""        out = PJ.build(PS.load_core(), words, ids, list(passers), loaded)
        for s in C.SEEDS:
            if out['seeds'][str(s)]['status'] == 'interpreted':
                out['seeds'][str(s)].update(raw_id=loaded[s][0]['raw_id'], absent=ABSENT)
        t = out['site']
        if t['sentence_B_clause']:
            line = ('On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that %s '
                    '(L = %s).' % (t['sentence_B_clause'], t['mean']['primary']['L']))
            t['reading_text'] = ' '.join(x for x in (line, t['qualifier_text'], t['label']) if x)
        return writers._clean(dict(out, bindings=bindings(), **head))
""", """        return read(words, ids, passers, loaded, head)
"""),
("""def together(docs, item12, ids, passers, site=SITE):
""", """def read(words, ids, passers, loaded, head):
    out = PJ.build(PS.load_core(), words, ids, list(passers), loaded)
    for s in C.SEEDS:
        if out['seeds'][str(s)]['status'] == 'interpreted':
            out['seeds'][str(s)].update(raw_id=loaded[s][0]['raw_id'], absent=ABSENT, seed=loaded[s][0]['seed'])
    t = out['site']
    if t['sentence_B_clause']:
        line = ('On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that %s '
                '(L = %s).' % (t['sentence_B_clause'], t['mean']['primary']['L']))
        t['reading_text'] = ' '.join(x for x in (line, t['qualifier_text'], t['label']) if x)
    return writers._clean(dict(out, bindings=bindings(), **head))


def together(docs, item12, ids, passers, site=SITE):
"""),
):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
(F / 'projection33.py').write_text(t, 'utf-8', newline='\n')
t = (F / 'profile33.py').read_text('utf-8')
for a, b in (("ITEM = 'item_12b_evaluation'\n", "ITEM = 'item_12b_evaluation'\nADAPTER = C.sha256_file(Path(__file__))                            # on import, so before any label\n"),
             ("               sign='prediction minus truth, x forward', training='not done: needs its own permission')\n    try:\n        doc['adapter_sha256'] = C.sha256_file(Path(__file__))\n",
              "               sign='prediction minus truth, x forward', training='not done: needs its own permission',\n               adapter_sha256=ADAPTER)\n    try:\n")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
(F / 'profile33.py').write_text(t, 'utf-8', newline='\n')
