"""Check the outside review with aggregate data. No action, truth or transition files."""
from pathlib import Path
from statistics import mean
import json,math,hashlib
root=Path(__file__).resolve().parent.parent
here=Path(__file__).resolve().parent
def j(p):return json.loads((root/p).read_text(encoding='utf8'))
def show(*xs):print(" ".join(f"{x:.10f}" if type(x)==float else str(x) for x in xs))
def check(x,y):assert abs(x-y)<1e-8
ss=['20261006','20261007','20261008']
r=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
spd=j(r/'speed.json')['bands'];t=j(r/'contrasts_theta.json.indexed')['tables']
q=[tuple(spd[k][sid]['S - N6']['value'] for sid in ss) for k in ['v0<0.5','0.5<=v0<5','v0>=5']]
orig=tuple(t['S-N6'][sid]['point'] for sid in ss)
def L(z):return z[0]-.18*z[1]-1.44*z[2]
show('Speed certificate, low mid fast and overall',*map(L,q),L(orig))
show('minimax lower bound on one seed', (min(map(L,q))-L(orig))/2.62)
show('06 omitted term minimum',t['N6-C-med'][ss[0]]['point']-max(z[ss[0]]['N6 - C-med']['value'] for z in spd.values()))
s=j('cl240_placebo_truth_and_round2/results/real/out/SUMMARY.json')['summary']
show('dev H,Hneg,Hneg/H, signed-transfer LB and UB, diameter LB, fair coin oracle')
for key in ss+['mean']:
    v=s['per_seed'][key] if key!='mean' else s['three_seed']
    h,n,w=(v[k]['value'] for k in ['H','Hp_sign','W'])
    assert w>=n
    show(key,h,n,n/h,-w,-n,h+n,(h+n)/2)
v=s['three_seed']
show('rotation ratio and mean of ratios',v['Hp_rot']['value']/v['H']['value'],mean(x['Hp_rot']['value']/x['H']['value'] for x in s['per_seed'].values()))
w=j('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json')
c=Path('cl436_womd_reader_implementation/s12/records')
code=c/'cl885_candidate_and_A/candidate/dev35/womdr'
manifest=j(c/'cl436_formal_presign/issued_20261206/CODE_MANIFEST.json')['files']
for key in ['item12.py','joint_main.py','wrappers.py']:
    z=hashlib.sha256((root/code/key).read_bytes()).hexdigest()
    assert manifest['womdr/'+key]==z
    show('issued bytes match',key,z)
show('WOMD seed; H, Hneg/H, inferred Hneg; upper transfer; diameter lower; fair coin')
hs=[];ns=[]
for sid in ss:
    ref=w['n2'][sid+'|0.1']['R']
    h=ref['H_bar'];check(h,w['n2'][sid+'|0.01']['R']['H_bar'])
    ratio=w['12a']['swap|sign']['per_seed'][sid]
    assert ratio['numerator_support']==ratio['denominator_support']==ref['support']==5858
    n=ratio['point']*h
    hs.append(h);ns.append(n)
    show(sid,h,ratio['point'],n,-n,h+n,(h+n)/2)
h,n=mean(hs),mean(ns)
show('mean',h,n/h,n,-n,h+n,(h+n)/2)
show('mean of ratios',w['12a']['swap|sign']['pooled_mean_of_ratios'])
a=(here/'ANSWER.md').read_bytes()
assert hashlib.sha256(a).hexdigest()==j(here/'RECEIPT.json')['body_sha']
assert (here/'Opposite.lean').read_bytes()==a.split(b'```lean\n',1)[1].split(b'```',1)[0]
show('Lean block and model reply bytes checked')
show("S excess over M1 fractions Dev, Hold, W",2.23544299/2.50149409,3.92046224/3.79416323,.68864581/1.2086175)
from fractions import Fraction as Q
def exact(values): return [Q(str(x)) for x in values]
def diff(x,y): return [a-b for a,b in zip(x,y)]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def cross(x,y): return [x[i]*y[j]-x[j]*y[i] for i,j in [(1,2),(2,0),(0,1)]]
q0,q1,q2=[exact(band) for band in q]
obs=exact(orig)
e1,e2=diff(q1,q0),diff(q2,q0)
vec=cross(e1,e2)
vec=[x/vec[0] for x in vec]
assert dot(q0,vec)==dot(q1,vec)==dot(q2,vec)
eps=dot(diff(q0,obs),vec)/sum(map(abs,vec))
assert eps>0
y=[x+eps*(1 if u>0 else -1) for x,u in zip(obs,vec)]
d=diff(y,q0)
p1=cross(d,e2)[0]/cross(e1,e2)[0]
p2=cross(e1,d)[0]/cross(e1,e2)[0]
mass=[1-p1-p2,p1,p2]
assert min(mass)>0 and all(dot(mass,col)==z for col,z in zip(zip(q0,q1,q2),y))
assert max(map(abs,diff(y,obs)))==eps
show('Exact for decimalized inputs: normal, sharp max-error minimum, attaining weights',*map(float,vec),float(eps),*map(float,mass))
show('attaining values',*map(float,y))
show('done')
