from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def ch(n,a,b,k=1):
    p=R/n; t=p.read_text('utf-8'); assert t.count(a)==k,(n,t.count(a)); p.write_text(t.replace(a,b),'utf-8',newline='\n')
ch('rehearsal/run41.py',"(x['state'], x['fault']['category'], x['differs']) for x in asked","(x['state'], x['fault']['category'], x.get('differs', [])) for x in asked")
import re
t=(R/'records/unit25.py').read_text('utf-8')
print(re.findall(r'.*unannotated.*',t))
