from pathlib import Path
W = Path(__file__).resolve().parent
p = W / 'common_odd.py'; t = p.read_text('utf-8')
for a, b in (("sys.path[:0] = [str(HERE / 'code'), str(HERE / 'rehearsal')]", "FINAL = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')\nsys.path[:0] = [str(FINAL / 'code'), str(FINAL / 'rehearsal')]"),
             ("(T5 / 'cl1316_wf_main/bound.py')", "(HERE / 'bound_copy.py')")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
print('patched')
