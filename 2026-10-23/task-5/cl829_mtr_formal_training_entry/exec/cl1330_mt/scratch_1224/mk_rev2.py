from pathlib import Path
M=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt'); R=M/'scratch_1224/review_delete3'; R.mkdir()
t=(M/'c_drive/delete_c_draft9.py').read_text('utf-8')
a=t.index('ENTRIES = [\n')+len('ENTRIES = [\n'); b=t.index('\n]\n',a)
t2=t[:a]+"    (r'D:\\nothing\\here', 0, 0, 0, 0),"+t[b:]
t2=t2.replace("BASE = r'C:\\Users\\12254\\AppData\\Local\\Temp\\claude\\s\\424216203035\\scratchpad'","BASE = r'D:\\nothing'")
t2=t2.replace("RECEIPT = r'"+str(M/'c_drive/DELETE_RECEIPT.jsonl')+"'","RECEIPT = r'D:\\nothing\\RECEIPT.jsonl'")
assert "BASE = r'D:\\nothing'" in t2 and 'scratchpad' not in t2 and "RECEIPT = r'D:\\nothing" in t2
(R/'delete_copy.py').write_text(t2,'utf-8',newline='\n'); (R/'real_list.txt').write_text(t[a:b],'utf-8',newline='\n'); (R/'try_delete.py').write_text((M/'c_drive/try_delete.py').read_text('utf-8'),'utf-8',newline='\n')
print(t2.count('\n'),'lines')
