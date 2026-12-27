"""Independent arithmetic and administrative check. Input only PC text/approval/synthetic records. No experiment imports."""
import ast, hashlib, re, math
from pathlib import Path
T=Path(__file__).resolve().parents[2]
def same(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b: raise ValueError(k)
def pin(k,f,h):
    a=(T/f).read_bytes()
    same(k,hashlib.sha256(a).hexdigest(),h)
    return a
rep=pin('report',r'cl1332_mtr_nuplan_118\wf_final_synth26\pc01\REPORT_WF_FINAL_TWO_PC_20261226.md','9e2759c402a39261f84eff83fadbf3d59cfd186b883e9f4022669b5a3f8476b8').decode('utf-8-sig')
rc=pin('receipt',r'cl1332_mtr_nuplan_118\wf_final_synth26\pc01\CLAIMS_REPORT_WF_FINAL_TWO_PC_20261226.txt','10cbff6822417368c5e218b08bee8daed842515bd98f9cb6f235e88ec3a6883e').decode('utf-8-sig').splitlines()
same('tail',rc[-2:],['flags: 0','RESULT: PASS'])
same('stamp',rc[1],'draft sha256 after fill: 9e2759c402a39261f84eff83fadbf3d59cfd186b883e9f4022669b5a3f8476b8')
rows=[line.split(' | ') for line in rep.splitlines() if ' | sha | ' in line]
same('unique references',len(set(x[0] for x in rows)),31)
blobs={k:pin(k,f[3:],h) for k,_,f,h in rows}
raw=blobs['C63'].decode('utf-8-sig').splitlines()
same('raw length',len(raw),106)
same('synthetic end',raw[-1],'SYNTHETIC ONLY END')
def value(k):
    p=k+' observed '
    rows=[r for r in raw if r.startswith(p)]
    same('one '+k,len(rows),1)
    return ast.literal_eval(rows[0].split(' expected ')[0][len(p):])
# Original paper's simple constant 30-frame trajectories reduce to scalar distances.
for p,q,u,v,z,label in [
(4,3,(-4,2),(3,-3),(-6,-4,6,6),'Mss,Mts,Mst,Mtt=-6,-4,6,6'),
(1,4,(-1,-2),(-1,-6),(-1,1,-5,1),'Mss,Mts,Mst,Mtt=-1,1,-5,1'),
(3,5,(-5,0),(-8,-5),(-1,-5,3,3),'negative error term')]:
    a,b,c,d=[abs(x+i)-abs(x+j) for i,j in (u,v) for x in (p,q)]
    same('fixed winners',(a,b,c,d),z)
    same('independent recovery',a<=0<=d,True)
    D=(b-a+d-c)/2
    R=abs(q+v[0])-abs(q+v[1])+abs(p+u[1])-abs(p+u[0])
    same('sum',d-a,R)
    same(label,value(label),(D,R-D,max(0,R-2*abs(p-q)),abs(R-D)))
def avg(*v): return sum(v)/len(v)
def day(x,y,z,w): return avg(avg(avg(x,y),z),w)
m=abs(0-(-1))-min(abs(t-(-1)) for t in (2,4,40))
same('signed best',value('all worse'),(m,max(m,0)))
same('error zero',value('J(C)=0'),(-2,0))
for k,e in [('open no pool',(None,None)),('closed no pool',(0,None)),('short draw',(None,None)),('true zero',(0.,0.)),('positive before mean',avg(10,0)),('incorrect reversal separated',max(0,avg(10,-4)))]: same(k,value(k),e)
amount=day(m,0,0,1)
for seed in ['20261006','20261007','20261008','shared3']:
    for name,v in [('signed',amount),('denominator',amount/day(2,0,0,1)),('closed',day(0,1,0,0)),('open',day(0,0,0,1))]:
        same(seed+name,value(seed+' '+name),v)
for name in ['D_e','D_delta']:
    vals=[r for r in raw if r.startswith('synthetic '+name+' ')]
    same('three plus average '+name,len(vals),4)
    amounts=[]
    for line in vals:
        _,_,point,bounds=line.split(' ',3)
        amounts.append(float(point))
        pairs=ast.literal_eval(bounds)
        same('two finite ordered bands',len(pairs)==2 and all(math.isfinite(x) and math.isfinite(y) and x<=y for x,y in pairs),True)
    same('equal-pair point '+name,abs(avg(*amounts[:3])-amounts[3])<=1e-9,True)
for method in ['equal_count','fixed']:
    x=[ast.literal_eval(r.split(' observed ')[1].split(' expected ')[0]) for r in raw if r.startswith('group sizes ') and method in r]
    same(method+' 60 eligible',list(map(sum,x)),[60]*3)
    print(method,'groups',x)
    if method=='fixed':same('covered fixed middle',sum(y[1] for y in x),0)
print('Independent PC only. Not checking the numerical band endpoints, real bindings, or execution.')
