"""PC cost illustration. Verifies historical width 1. Estimates other widths against an independent scheduling recurrence. No new ticket."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
from types import SimpleNamespace
import hashlib,ast,json
T=Path(__file__).resolve().parents[1]
D=T/'cl1330_keyan10/ndp/s5_staged'
def read(path,expected):
    b=path.read_bytes()
    h=hashlib.sha256(b).hexdigest()
    print(path.name,h,'expected',expected)
    assert h==expected
    return b
g=json.loads(read(D/'E9-S5-125705-a01-r3/grant.json','c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819'))
z=json.loads(read(T/'cl131_post_seed2_tools/phase_b/ssh_log/10477_10.4.42.241/stdout.txt','8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c'))
src=read(D/'code/parent.py','1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9')
t=SimpleNamespace(**g['ticket'])
assert t.parallel==3 and t.factor_permille==1250 and t.reserve_ns==21600*10**9
assert t.context==z['context'] and z['stopped']['finished']==[]
nodes=[n for n in ast.parse(src).body if (isinstance(n,ast.FunctionDef) and n.name=='forecast') or
       (isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='ORDER')]
assert len(nodes)==2
ctx={}
src2=read(D/'code/first_bucket.py','883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9')
need_node,=[x for x in ast.parse(src2).body if isinstance(x,ast.FunctionDef) and x.name=='need']
exec(compile(ast.Module(body=[need_node],type_ignores=[]),'first_bucket.py','exec'),ctx)
exec(compile(ast.Module(body=nodes,type_ignores=[]),'parent.py','exec'),ctx)
assert list(ctx['ORDER'])==list(range(1,20))+[0]
hour=3600*10**9
delta=z['outer']['end_ns']-z['outer']['launch_ns']
p=z['p0']; step=(5*p['group_ns']+3)//4
setup=p['total_ns']-p['group_ns']
print('cutoff Taipei',datetime.fromtimestamp(t.end_ns//10**9,timezone(timedelta(hours=8))).isoformat())
print('prior wall h',delta/hour,'hypothetical 3 x wall h scheduling charge',delta*3/hour,'nominal planning balance h',(t.cpu_budget_ns-3*delta)/hour)
for w in range(1,4):
    a=ctx['forecast'](t,p,w,z['outer']['end_ns'])
    R=[(11*step,0)]+[(0,i) for i in range(1,w)]
    for count in [12,12]+[4]*16+[7]:
        v,i=min(R)
        R[i]=(v+count*step+setup,i)
    wall=p['total_ns']+max(R)[0]+t.reserve_ns
    cpu=p['total_ns']+106*step+19*setup+t.reserve_ns
    print('width',w,'projected h incl setup, P0 and tail',(p['total_ns']+a['remaining_wall'])/hour,'expected',wall/hour,'projected CPU h',a['projected_cpu']/hour,'expected',cpu/hour)
    assert a['projected_cpu']==cpu and p['total_ns']+a['remaining_wall']==wall
    if w==1:
        for k in ('width','step_ns','projected_cpu','remaining_wall'):assert a[k]==z['decision']['forecast'][k]
print('Assumes new complete cycle with identical first group and setup, fixed width after P0, no extra stalls. Not measured CPU, a quota, ETA or authority.')
