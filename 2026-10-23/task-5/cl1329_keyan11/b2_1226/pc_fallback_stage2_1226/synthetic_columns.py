"""Stage 2 only. New AutoBot counterexamples, no production launchers or inputs."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import csv, io, json, math, sys

D=Path(__file__).resolve().parent
P=D.parent/'pc_fallback_1226'
files={D/'columns_ab02.py':'6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066',
       P/'fallback.py':'f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b'}

def ck(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected: raise SystemExit(1)

def verify(when):
    for p,h in files.items(): ck(when+' '+p.name,sha256(p.read_bytes()).hexdigest(),h)

verify('pre')
sys.path[:0]=[str(D),str(P)]
import fallback as F
import columns_ab02 as C
ck('bindings',[Path(x.__file__).resolve() for x in (C,F)],list(files))

names=('CG','S','Sdonor','N6')
keys=tuple(k+'|F0' for k in names)
ck('order',F.ARMS,keys)
def csv_bytes(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode('ascii')

def window(key,f,b,srow,cbit,nbit,totals,direct):
    row=dict(scenario_id=key,fold=f,replaceable=1,C_eval_minus_S0_mm=b,
             S_F0_action_row=srow,test_c=cbit,test_n=nbit)
    for k,t,x in zip(names,totals,direct):
        row[k+'_F0_total_mm']=t
        row[k+'_F0_increment_mm']=x
    return row

# Manually specified columns. Two genuinely open zeroes on A, one on Z.
main=[window('A',3,32,2,1,1,(32,39,31,32),(0,7,-1,0)),
      window('B',0,-8,1,0,1,(-8,-11,-7,-6),(0,-3,1,2)),
      window('Z',4,16,0,0,0,(16,16,16,16),(0,0,0,0))]
proxy=[window('P',2,32,0,0,0,(32,37,32,32),(0,5,0,0))]
def example(rows,flags):
    # Flags are synthetic fields only when the fixture explicitly supplies them.
    rows=deepcopy(rows)
    if not flags:
        for r in rows:
            for name in ('test_c','test_n'): del r[name]
    policy={k:dict(mode='absent',proof=sha256(('test '+k).encode()).hexdigest(),
                   absence_confirmed=True,counts={},counts_reviewed=True) for k in keys}
    policy['S|F0'].update(mode='record',absence_confirmed=False)
    if flags:
        for k,name in [('CG|F0','test_c'),('N6|F0','test_n')]:
            policy[k].update(mode='flag',path=[name],absence_confirmed=False)
    return rows,policy

def evaluate(example):
    rows,p=example
    agg=dict(n=len(rows),gate={'pass':True},arms=dict(acted_counts={},per_fold={}))
    buffers=[json.dumps(agg).encode('ascii'),csv_bytes(rows),
             csv_bytes([dict(window_id=r['scenario_id'],L_w=1) for r in rows])]
    return C.extract('AutoBot',20261006,buffers,p,[r['scenario_id'] for r in rows],
                     [r['fold'] for r in rows],True,None)

def reject(name,x,required):
    try:
        evaluate(x)
    except F.Stop as e:
        actual=e.args[0]
    else:
        actual='accepted'
    ck(name,actual,required)

def change(x,k,v,i=0):
    y=deepcopy(x)
    y[0][i][k]=v
    return y

t=example(main,True)
p=example(proxy,False)
a=evaluate(t)
ck('true incremental',a['inc'].tolist(),[[0,0,0],[7,-3,0],[-1,1,0],[0,2,0]])
ck('true gates',a['on'].astype(int).tolist(),[[1,0,0],[1,1,1],[1,1,0],[1,1,0]])
ck('paired',F.paired(a['inc'],a['on']).tolist(),[[0,-3,0],[0,-4,0],[0,-5,0],[-7,0,0]])
ck('legacy',[v.tolist() for v in a['old']],[[7,-3,0],[0,2,0],[False,True,False]])
ck('legacy control',F.control([a]).tolist(),[7,0,0])
b=evaluate(p)
ck('proxy gates',b['on'].astype(int).tolist(),[[0],[1],[0],[0]])
ck('proxy effects',F.paired(b['inc'],b['on']).tolist(),[[5],[5],[5],[0]])
tiny=2.0**-54
higher=math.nextafter(32.,math.inf)
ck('lost in addition',(tiny!=0,(32.+tiny)-32.),(True,0.))
ck('reverse within tolerance',0<higher-32.<0.001,True)
for k in ('CG','Sdonor','N6'):
    reject(k+' stored only',change(p,k+'_F0_increment_mm',tiny),'ab-zero')
    reject(k+' derived only',change(p,k+'_F0_total_mm',higher),'ab-zero')
for k in names:
    field=k+'_F0_increment_mm'
    reject(k+' amount',change(p,field,p[0][0][field]+0.25),'ab-W')
    y=deepcopy(p)
    del y[0][0][field]
    reject(k+' missing',y,'ab-column')
reject('true closure lost increment',change(t,'CG_F0_increment_mm',tiny,1),'closed')
q=deepcopy(p)
q[1]['CG|F0']['absence_confirmed']=False
reject('unknown',q,'absence')
q=deepcopy(t)
q[1]['S|F0']['mode']='absent'
reject('record priority',q,'prefer-bit')
# Within original amount tolerance with the same nonzero mask, retain separate operands.
z=evaluate(change(p,'S_F0_increment_mm',5.0005))
ck('independent roles',(z['inc'][1,0].item(),F.control([z])[0].item()),(5.,5.0005))
verify('post')
print('Stage 2 synthetic AutoBot columns only.')
