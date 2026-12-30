"""Administrative evidence only. Never execute a prior test or inspect custody."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b or type(a)!=type(b):raise ValueError(k)
p=json.loads((D/'boundary_inputs.json').read_bytes())
def read(k):return (T/p[k][0]).read_bytes()
for doc,rc in [('PORT','PORT_RC'),('BOUND','BOUND_RC'),('PRE','PRE_RC')]:
    lines=read(rc).decode('utf-8-sig').splitlines()
    eq(rc+' tail',lines[-1],'RESULT: PASS')
    eq(rc+' filled',lines[1],'draft sha256 after fill: '+p[doc][1])
    eq(rc+' location',(T/p[rc][0]).parent==(T/p[doc][0]).parent,True)
for k,(n,h) in p.items():
    eq(k,hashlib.sha256(read(k)).hexdigest(),h)
eq('ordinary references',len(p),27)
first=read('C6746').decode().splitlines()
eq('first failure in worker projection','(-4096, 0)' in first[4] and first[12]=='exit observed=1 expected=0',True)
eq('old input preserved','free_bytes=10*M+8192,free_inodes=13' in read('C6748').decode(),True)
eq('old standby link','def reconcile(*,expected,local,wrapper_exit,parent_exit,**proof):' in read('C6745').decode(),True)
print('STEP ZERO BOTH ITEM TWO ORDERS PASS')
