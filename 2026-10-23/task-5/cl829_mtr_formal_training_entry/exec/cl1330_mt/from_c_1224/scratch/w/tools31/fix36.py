"""Corrections to make36.py before the first run of its product: names, compute apart from write, both streams before any replacement."""
from pathlib import Path
p = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/tools31/make36.py')
t = p.read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)
sub("    ('def beside(result,parts,ids):', 'def documents(result,parts,ids):'),\n", '')
sub('def beside(rows):\n', 'def certificate_rows(rows):\n')
sub('held.beside_F=beside_F=beside(rows)', 'held.beside_F=beside_F=certificate_rows(rows)', 2)
sub("('Supersedes staged_r5.py, staged_r4.py,', 'Supersedes staged_r6.py, staged_r5.py, staged_r4.py,'),",
    "('Supersedes staged_r5.py, staged_r4.py, staged_r3.py, staged_r2.py and staged.py (167e690a), all kept. Statistics, streams, order of reading,\\ndenominators and',\n"
    "     'Supersedes staged_r6.py back to staged_r2.py and staged.py (167e690a), all kept.\\nStatistics, streams, order of reading, denominators and'),")
sub("    return doc['status']=='complete' or doc['failure']['category']=='usability_gate'",
    "    return doc is not None and (doc['status']=='complete' or doc['failure']['category']=='usability_gate')")
sub("def analyses(out,h,draws,private,arms):", "def analyses(out,h,draws,arms):")
sub('''        setattr(out,WHERE[arm],doc)
    for arm in arms:
        keep(out,private,arm,''', '''        setattr(out,WHERE[arm],doc)

def store(out,private,arms):
    for arm in arms:
        keep(out,private,arm,''')
sub('''    folder. again, certificate: (m, raw) of F and of C, opened once more by the parent; they hold no label. An exception
    here comes before anything is replaced. What is complete is not touched. Returns unfinished(out)."""''',
    '''    folder. again, certificate: (m, raw) of F and of C, opened once more by the parent; they hold no label. An exception
    from either leaves everything as it was. What is complete and stored is not touched. Returns unfinished(out)."""''')
sub('''    need(h is not None)
    if again is not None and set(open_)&{*THREE,'C_profile'}:
        rows=Rows(h.core)
        repeat(h,again,lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]))
        h.rows=rows
    if certificate is not None and 'C_profile' in open_:
        c=beside(h.rows)
        repeat(h,certificate,lambda i,m,a,y:c.add(a,y,i))
        h.beside_F=c
''', '''    need(h is not None)
    todo=[arm for arm in open_ if arm in WHERE and not settled(getattr(out,WHERE[arm]))]
    rows,c=h.rows,h.beside_F
    if again is not None and todo:
        rows=Rows(h.core)
        repeat(h,again,lambda i,m,a,y:rows.add(m,a,y,h.speeds[i]))
    if certificate is not None and 'C_profile' in todo:
        c=certificate_rows(rows)
        repeat(h,certificate,lambda i,m,a,y:c.add(a,y,i))
    h.rows,h.beside_F=rows,c
''')
sub("    analyses(out,h,draws,private,[arm for arm in open_ if arm in WHERE])\n    if not", "    analyses(out,h,draws,todo)\n    store(out,private,[arm for arm in open_ if arm in WHERE])\n    if not")
sub("    analyses(out,held,draws,private,THREE)\n", "    analyses(out,held,draws,THREE)\n    store(out,private,THREE)\n")
sub('''"        analyses(out,held,draws,private,['C_profile'])\\n''', '''"        analyses(out,held,draws,['C_profile'])\\n        store(out,private,['C_profile'])\\n''')
p.write_text(t, 'utf-8', newline='\n')
