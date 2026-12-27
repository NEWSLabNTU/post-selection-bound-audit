"""Test only. Lists every differing leaf of the two hosts' READBACK.json, unmodified."""
import sys,json
from common import *
a,b=map(Path,sys.argv[1:3])
def leaves(x,p=''):
    if isinstance(x,dict):
        for k in x:yield from leaves(x[k],p+'.'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x):yield from leaves(v,f'{p}[{i}]')
    else:yield p,x
for arm in ('hot/formal','cold/certificate'):
    u,v=(dict(leaves(json.loads((r/'wd/thsxw/MT139-CL1311-08-a01'/arm/'READBACK.json').read_bytes()))) for r in (a,b))
    print(arm,'leaves',len(u),len(v),'same keys',set(u)==set(v))
    for k in sorted(u):
        if u[k]!=v[k]:print('  differs',k,u[k],'<>',v[k],'| equal without the host folder name:',u[k].replace(a.name,'#')==v[k].replace(b.name,'#'))
