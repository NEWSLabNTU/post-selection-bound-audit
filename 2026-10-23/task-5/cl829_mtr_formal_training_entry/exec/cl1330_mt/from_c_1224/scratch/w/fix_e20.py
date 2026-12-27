from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
a=".pop(src.menu[0]['slot_ids'][1] if hasattr(src, 'menu') else next(k for k in scenes[0]['tracks'] if k != scenes[0]['metadata']['sdc_id']))))"
b=".pop(next(k for k in scenes[0]['tracks'] if k != scenes[0]['metadata']['sdc_id']))))"
for n in ('records/edits/e20_tests.py','rehearsal/labels_try42.py'):
    p=R/n; t=p.read_text('utf-8'); assert t.count(a)==1,n; p.write_text(t.replace(a,b),'utf-8',newline='\n')
