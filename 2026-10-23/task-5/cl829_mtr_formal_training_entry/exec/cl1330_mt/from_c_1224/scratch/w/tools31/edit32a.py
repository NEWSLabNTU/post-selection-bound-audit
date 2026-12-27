from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/make32.py')
t = p.read_text('utf-8')
for a, b in (
("""        arm=kept(receipts,part)
        if arm:
            g,_=unpack(read(arm),receipts[arm],seed,arm)
            need(g['source']==receipts['F'] and g['index']==index)
            if part=='F_statistics':out.gate=fields31.back(g['table'])
            else:setattr(out,part[2:],g['document'])
""", """        # Beside the registered tables: one that cannot be opened is named and left out, the others go on.
        arm=kept(receipts,part)
        if arm:
            try:
                g,_=unpack(read(arm),receipts[arm],seed,arm)
                need(g['source']==receipts['F'] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                else:setattr(out,part[2:],g['document'])
            except Exception as e:
                out.unrecorded[arm]='not restored, '+type(e).__name__
"""),
("    with open(HERE / new, 'xb') as f:", "    with open(HERE / new, 'wb') as f:"),
("    with open(HERE / out, 'xb') as f:", "    with open(HERE / out, 'wb') as f:"),
):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
