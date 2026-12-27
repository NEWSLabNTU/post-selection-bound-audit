# resolves every row of make_delivery42.py (delivery) and prints the cited line, without writing anything outside
import re,sys,io,contextlib
from pathlib import Path
Q=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
src=(Q/'make_delivery42.py').read_text('utf-8')
src=src.split("t = IN.read_text('utf-8')")[0]
for what,name in (('delivery','DRAFT_DELIVERY_20261224.md'),('watch','WATCH_MTR_WOMD_FIRST_READ_20261224.md')):
    sys.argv=['x',str(Q/name),'nothing',what]
    g={'__file__':str(Q/'make_delivery42.py'),'__name__':'m'}
    exec(compile(src,'m','exec'),g)
    rows=g['rows'];T5=g['T5']
    t=(Q/name).read_text('utf-8')
    cited=set(re.findall(r'\[([CN]\d+)\]',t))
    print('=====',what,'cited not in rows',sorted(cited-set(rows)),'rows not cited',sorted(set(rows)-cited))
    for k in sorted(rows):
        r=rows[k]
        if r[0]=='nocode': print(k,'nocode',r[1]);continue
        at=str(r[1].relative_to(T5)).replace('\\','/')
        if r[0]=='sha': print(k,'sha',at,r[1].exists());continue
        L=[(i,x) for i,x in enumerate(r[1].read_bytes().decode('utf-8','replace').split('\n'),1) if r[2] in x]
        print(k,'line',at,[i for i,_ in L][-3:],'|',(L[-1][1].strip()[:200] if L else 'NOT THERE'))
print('open places', re.findall(r'\{\{[A-Z_0-9]+\}\}',(Q/'DRAFT_DELIVERY_20261224.md').read_text('utf-8')))
