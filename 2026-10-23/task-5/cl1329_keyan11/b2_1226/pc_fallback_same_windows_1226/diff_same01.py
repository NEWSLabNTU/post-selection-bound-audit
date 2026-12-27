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

import sys
import numpy as np
p41=pins['C41'][0]
p103=pins['C103'][0]
targets={D/'fallback.py':'f7d0deec5116e34857fcd389bd06590361eca25e35983921589d3a273efb1497',D/'columns.py':'c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976'}
def verify():
    for k in ['C41','C103','C44']:read(*pins[k])
    for p,h in targets.items():read(p,h)

import difflib
verify()
for old,new in [(p41,D/'fallback.py'),(p103,D/'columns.py')]:
    x=old.read_text('utf-8').splitlines()
    y=new.read_text('utf-8').splitlines()
    print('\n'.join(difflib.unified_diff(x,y,str(old.relative_to(T)),str(new.relative_to(T)),lineterm='')))
print('New implementation only. The reviewed run_fb.py is unchanged and is not executed here.')
verify()
