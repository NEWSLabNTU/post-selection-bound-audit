from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/check_draft41.py')
t = p.read_text('utf-8')
a = "3 the entry refuses the draft and makes\nnothing; 4 filled with words it still refuses, because no label source is attached.\"\"\""
assert t.count(a) == 1
t = t.replace(a, "3 its list of programs is code/ as it is\nnow; 4 the entry refuses the draft.\"\"\"")
p.write_text(t, 'utf-8', newline='\n')
