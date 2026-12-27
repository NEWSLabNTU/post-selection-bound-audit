from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def change(name, pairs):
    p = F / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
change('run_refuse32.py', [("chosen = int(np.flatnonzero((q[0] == w.fields['min6'].error[None] + y).all((1, 2)))[0]) if False else None\n", '')])
change('check_extra32.py', [("            absent.append('projection, joint step: %s %s' % (f.get('stage'), f.get('category')))\n",
                             "            absent.append('projection, joint step' + (': %s %s' % (f['stage'], f['category']) if f else ''))\n")])
