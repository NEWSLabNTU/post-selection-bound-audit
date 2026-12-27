from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/trial_numbers41.py')
t = p.read_text('utf-8')
a = "(R / 's13_look_a03_2.txt').read_text('utf-8') + '\\n' + text, re.M)"
assert t.count(a) == 1
p.write_text(t.replace(a, "(R / 's13_look_a03_2.txt').read_text('utf-8') + '\\n' + (R / 's15_look_both_2.txt').read_text('utf-8').split('== a03')[1], re.M)"), 'utf-8', newline='\n')
