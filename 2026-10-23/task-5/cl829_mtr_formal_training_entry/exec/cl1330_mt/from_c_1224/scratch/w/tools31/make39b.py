from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = F / 'endpoint39.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub('''    if n > C.SUPPRESS_AT and band:
        R =''', '''    if n > C.SUPPRESS_AT and not band:
        for c in out.values():
            c['ci95'] = None
    elif n > C.SUPPRESS_AT:
        R =''')
sub('''                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ_no_band'))
''', '''                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ'),
                           reason='the ordered window lists of the passing seeds differ: points only, no pooled band')
''')
p.write_text(t, 'utf-8', newline='\n')
print(t[t.index('def pooled'):])
