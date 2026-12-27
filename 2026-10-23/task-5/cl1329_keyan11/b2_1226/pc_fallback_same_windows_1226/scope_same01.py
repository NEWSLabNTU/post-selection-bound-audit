from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_FALLBACK_SUPP01_SAME_WINDOWS_PC_20261226.md','3767e6076ac30b3adf5ae010002002db46af82200bc5a39e79e1591f3e844416','743f42f9bd998c6d4b9c883db09f97d77ac50e1ba99915185f2c8c4e0287efc2')

pins={k:(T/p[3:],h) for k,_,p,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}

import re
checked={k:read(*pins[k]) for k in 'C01 C02 C04 C06 C07 C08 C103 C108 C117 C119 C120 C130 C131 C134 C137 C138 C17 C18 C19 C28 C29 C41 C43 C44 C58 C82 C83 C87 C88'.split()}
print('checked papers and software',len(checked))
for x,y in [('C01','C02'),('C82','C83'),('C87','C88'),('C119','C120'),('C130','C131'),('C137','C138'),('C28','C29')]:
    ck(y+' tail',checked[y][-1],'RESULT: PASS')
    ck(y+' bound',checked[y][1],'draft sha256 after fill: '+pins[x][1])
for k,pattern in [('C130','.'),('C134','.'),('C137','^(?:[0-9]+\\.|## )'),('C04',r'other_totals|_total_mm|WF_ARMS|C\|F0'),('C08',r'other_totals|_total_mm|WF_ARMS|C\|F0'),('C43','^WF_ARMS'),('C17',r'F_statistics|F_acted|C\|F0|baseline|total'),('C18',r'F_statistics|F_acted|C\|F0|baseline|total|def kept'),('C19',r'def registered|C\|F0|baseline'),('C41',r'^def |DIFF|F_statistics|total|baseline'),('C44',r'def |\.extract|cell\('),('C103',r' ^|def |inc=|total|return dict\(seed')]:
    for i,s in enumerate(checked[k],1):
        if s.startswith(chr(96)*3+'claims'):break
        if re.search(pattern,s): print(k,i,s)
print('Only local named sources. No original station logs, data, or application execution.')
