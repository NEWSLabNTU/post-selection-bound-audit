from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/edit18.py')
t = p.read_text('utf-8')
assert t.endswith("print('ok')\n") or t.endswith("print('ok')")
t = t[:t.rindex("print('ok')")] + """change('code/joint41.py', ("import Aggregate, fresh, need, put, read_json, wire", "import Aggregate, fresh, need, read_json, wire"))
for name in ('prelabel41',):
    t = (R / ('code/%s.py' % name)).read_text('utf-8')
    line, = [x for x in t.split('\\n') if x.startswith('from store41 import')]
    change('code/%s.py' % name, (line, line.replace(' put,', '').replace(', put', '')))
print('ok')
"""
p.write_text(t, 'utf-8', newline='\n')
