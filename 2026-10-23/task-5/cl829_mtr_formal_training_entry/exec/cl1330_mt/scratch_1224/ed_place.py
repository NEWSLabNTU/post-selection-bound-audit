from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/make_draft42.py'); t=p.read_text('utf-8')
a="need(free['kind'] == 'MTR_WOMD_LABEL_FREE_PASS' and free['code'] == code, 'the_pass_ran_with_other_programs')\n"; assert t.count(a)==1
p.write_text(t.replace(a,a+"need(place == free['code_root'], 'another_code_folder_than_the_pass')         # also a path that the shell rewrote\n"),'utf-8',newline='\n')
