from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys
import numpy as np
from copy import deepcopy
targets=[["cl1329_keyan11/aux_28i/aux_i.py","b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"],["cl1329_keyan11/aux_28i_key/aux_i_key.py","125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"],["cl1329_keyan11/aux_nd_28j/cells_j.py","8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"],["cl1329_keyan11/aux_nd_28j/reuse_j.py","1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"],["cl1329_keyan11/aux_nd_28k/cell_k.py","3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"]]
for p,h in targets:read(T/p,h)
sys.path[:0]=list(dict.fromkeys(str((T/p).parent) for p,h in targets))
import aux_i,aux_i_key,cells_j,reuse_j,cell_k
for mod,(p,h) in zip((aux_i,aux_i_key,cells_j,reuse_j,cell_k),targets):
    ck('module '+mod.__name__,Path(mod.__file__).resolve(),T/p)

keys=('p','q','r','t')
seeds=('20261006','20261007','20261008')
gates=(True,False,True)
draws=np.array([[0,1,2,3],[1,1,2,2]])
def axis(m):
    return aux_i_key.Axis(m,keys,seeds,gates,('d','e'),draws)
def fold(k):
    return int.from_bytes(hashlib.sha256(b'womd-fold-v1|'+k.encode()).digest(),'big')%5

def build(m,group=True):
    out=[]
    for j,(s,on) in enumerate(zip(seeds,gates)):
        by={}
        # failed seed differs to expose accidental inclusion; passed seeds straddle hand values
        for i,k in enumerate(keys):
            b=(7,12,20,30)[i]
            x=(0,6,9,0)[i]+(1,19,-1)[j]*(i==1)
            y=(0,0,3,4)[i]
            z=(0,1,2,3)[i]
            if m=='AutoBot':
                r=dict(scenario_id=k,fold=str(fold(k)),C_eval_minus_S0_mm=str(b),
                       S_F0_increment_mm=str(x),N6_F0_increment_mm=str(y),
                       S_F0_total_mm=str(x+b),N6_F0_total_mm=str(y+b),
                       S_F0_action_row='3' if i else '-1')
                if group:r.update(CG_F0_total_mm=str(z+b),replaceable=str(int(i>0)))
            elif m=='NDPNet':
                f=dict(C_eval=b,S=b+x,N6=b+y,W1=x,W4=y,W2=x-y,S_abstain=(i==0),N6_abstain=(i==0))
                if group:f['other_totals']={'CG|F0':z+b}
                r={'id':k,'fold':fold(k),'F0-29':f}
            else:
                row=np.full(18,77.,dtype=np.float64)
                row[2],row[1],row[12]=x,z,y
                r=((k,i),row,b)
            by[k]=r
        order=keys if j==0 and m=='NDPNet' else keys[::-1]
        payload=[by[k] for k in order]
        if m=='Wayformer':
            q,a,b=zip(*payload)
            payload=(q,np.stack(a),b if group else None)
        counts={k:(i*2,i) if m=='NDPNet' else float(i*2) for i,k in enumerate(keys)} if group else None
        out.append((s,on,payload,counts))
    return out

def no(tag,case,reason):
    try:case()
    except ValueError as ex:got=str(ex)
    else:got='accepted'
    ck('REJECT '+tag,got,reason)

def direct(m,p):
    return cell_k.direct25(axis(m),p)
def parts(t):
    return (t['sources'],)+(tuple(t[k]['point'] for k in ('B_S','D_I','O_k','S-k')))
def large(t):
    return tuple(t['large_minus_small'][k]['point'] for k in ('W2','W4','W1','S-CG'))
def gap(t):
    return tuple(t[k]['S-CG']['point'] for k in ('common','other','common_minus_other'))

ab='AutoBot'
nd='NDPNet'
wf='Wayformer'
a=axis(ab)
p=build(ab)
for _,_,rows,_ in p:
    for r in rows:del r['S_F0_action_row']
ck('PASS AB projected only gains',gap(cell_k.projected26(a,p)),(2.,5.,-3.))
bad=deepcopy(p);bad[0][3]['q']=0.
no('AB nR source',lambda:cell_k.projected26(a,bad),'eligibility')
q=[(s,g,r,None) for s,g,r,_ in p]
def split(q):
    return cell_k.split26(a,q,keys,(False,False,True,True),(False,True,False,False))
ck('PASS AB source masks no counts',gap(split(q)),(2.,5.,-3.))
bad=deepcopy(q);bad[0][2][1]['scenario_id']='t'
no('AB duplicate row',lambda:split(bad),'bijection')
p=build(ab,False)
ck('PASS AB N6 only',parts(direct(ab,p)),(('record','proxy'),1.5,0.5,0.,2.))
bad=deepcopy(p);bad[1][2][0]['S_F0_total_mm']='0'
no('AB failed seed still bound',lambda:direct(ab,bad),'ab-baseline')
p=build(ab)
ck('PASS AB keyed layers',large(cell_k.layer27(a,p)),(-10.,4.,-6.,-8.))
bad=deepcopy(p);bad[2][2][0]['fold']=str((fold('t')+1)%5)
no('AB fold',lambda:cell_k.layer27(a,bad),'fold')
p=build(nd,False)
ck('PASS ND true open zero',parts(direct(nd,p)),(('record','record'),0.,2.,0.,2.))
bad=deepcopy(p);del bad[0][2][0]['F0-29']['N6_abstain']
no('ND mixed presence',lambda:direct(nd,bad),'partial-nact')
p=build(nd)
for _,_,rows,_ in p:
    for r in rows:del r['F0-29']['N6_abstain']
nd_layers=cell_k.layer27(axis(nd),p)
ck('PASS ND loss confined',(direct(nd,p)['missing'],large(nd_layers),nd_layers['layers'][0]['rates']['N6']['source']),
   ('per-window-flags',(-10.,4.,-6.,-8.),'missing'))
bad=deepcopy(p);bad[0][2][1]['F0-29']['W2']=70
no('ND signed W2',lambda:cell_k.layer27(axis(nd),bad),'nd-W')
p=build(wf,False)
ck('PASS WF indexed proxy',parts(direct(wf,p)),(('proxy','proxy'),1.5,1.5,-1.,2.))
bad=deepcopy(p);s,g,(k,v,b),n=bad[1];bad[1]=(s,g,(k,v[:,:17],b),n)
no('WF width',lambda:direct(wf,bad),'wf-arm-shape')
p=build(wf)
ck('PASS WF CG increment',large(cell_k.layer27(axis(wf),p)),(-10.,4.,-6.,-8.))
bad=deepcopy(p);s,g,(k,v,b),n=bad[0];bad[0]=(s,g,(k,v,b[:-1]),n)
no('WF align baseline',lambda:cell_k.layer27(axis(wf),bad),'wf-baseline-shape')
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
