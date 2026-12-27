import re
from pathlib import Path
M=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'); R=M/'scratch_1224/review_delete'; R.mkdir()
t=(M/'c_drive/delete_c_draft2.py').read_text('utf-8')
a=t.index('ENTRIES = [\n')+len('ENTRIES = [\n'); b=t.index('\n]\n',a)
rows=t[a:b]
t2=t[:a]+"    (r'D:\\nothing\\here', 0, 0, 0, 0),"+t[b:]
t2=t2.replace("BASE = r'C:\\Users\\12254\\AppData\\Local\\Temp\\claude\\s\\424216203035\\scratchpad'","BASE = r'D:\\nothing'")
assert "BASE = r'D:\\nothing'" in t2 and 'scratchpad' not in t2
(R/'delete_copy.py').write_text(t2,'utf-8',newline='\n'); (R/'real_list.txt').write_text(rows,'utf-8',newline='\n'); (R/'try_delete.py').write_text((M/'c_drive/try_delete.py').read_text('utf-8'),'utf-8',newline='\n')
print(len(rows.splitlines()), 'rows;', t2.count('\n'), 'lines')
