"""staged_r8.py from staged_r7.py: what is sealed decides what is open; a second pass must be the first one again."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'staged_r7.py').read_text('utf-8')


def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)


sub('Supersedes staged_r6.py back to', 'Supersedes staged_r7.py back to')
sub('''unfinished(out) names the records that are not stored and the analyses that are stored as failed. While it is not empty
''', '''unfinished(out) names the records that are not stored and the analyses whose last stored document is a failed one or not
the present one (out.stored keeps what was sealed). While it is not empty
''')
sub('''and C opened once more, which hold no label, the collection is repeated too. No label source is opened a second time.
''', '''and C opened once more, which hold no label, the collection is repeated too. Each window of a second pass must give the
three S0 numbers of the first one bit for bit, so another seed's or arm's ledger is refused; and the draws must be the
registered ones. No label source is opened a second time. A second pass of F holds its rows beside the old ones
until it is complete: about 220 MB more at 5,858 windows.
''')
sub('''            out.receipts[name]=record(private,out.seed,name,*build())
            return
''', '''            out.receipts[name]=record(private,out.seed,name,*build())
            return True
''')
sub('''"""Two tries, each under a name not used before in this process."""''', '''"""Two tries, each under a name not used before in this process. True: it is sealed."""''')
sub('''def unfinished(out):
    """Records not stored and analyses stored as failed. The parent ends the process only when this is empty."""
    arms=('F_product','F_statistics')+THREE+(('C_product','C_profile') if 'C' in out.receipts else ())
    return [arm for arm in arms if kept(out.receipts,arm) is None or arm in WHERE and not settled(getattr(out,WHERE[arm]))]
''', '''def unfinished(out):
    """Records not stored and analyses stored as failed. The parent ends the process only when this is empty."""
    def is_open(arm):
        if arm not in WHERE:return kept(out.receipts,arm) is None
        doc=getattr(out,WHERE[arm])
        return doc is not out.stored.get(arm) or not settled(doc)
    return [arm for arm in ('F_product','F_statistics')+THREE+(('C_product','C_profile') if 'C' in out.receipts else ()) if is_open(arm)]
''')
sub('''    for arm in arms:
        keep(out,private,arm,lambda:supplement_record(out,getattr(out,WHERE[arm]),arm[0]))
''', '''    for arm in arms:
        doc=getattr(out,WHERE[arm])
        if keep(out,private,arm,lambda:supplement_record(out,doc,arm[0])):out.stored[arm]=doc
''')
sub('''def repeat(h,stream,row):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory."""
''', '''def repeat(h,stream,first,row):
    """Decoded inputs once more, in the registered order, with the truth that stayed in memory. first: ADE, weighted ADE
    and minADE of S0 as the first pass took them. Bit for bit the same, or this is not the ledger that was read."""
''')
sub('''        row(i,m,native.decode('MTR',m.slots,m.outs,m.physical,raw),h.truth[i])
''', '''        a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
        b=native.losses(a,h.truth[i])
        need(np.array_equal((b.J[0],b.weighted[0],b.minimum[0]),first[i]))
        row(i,m,a,h.truth[i])
''')
sub('''    need(h is not None)
    todo=''', '''    need(h is not None)
    main.independent.compare_indices(draws,len(h.ids))
    todo=''')
sub("repeat(h,again,lambda i,m,a,y", "repeat(h,again,out.F_native,lambda i,m,a,y")
sub("repeat(h,certificate,lambda i,m,a,y", "repeat(h,certificate,out.C.native,lambda i,m,a,y")
sub("projection=None,profile=None,profile_C=None,endpoint=None,held=None)\n", "projection=None,profile=None,profile_C=None,endpoint=None,held=None,stored={})\n")
(F / 'staged_r8.py').write_text(t, 'utf-8', newline='\n')
