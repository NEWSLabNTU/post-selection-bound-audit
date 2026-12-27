"""CPU synthetic only. Exercise the receiver after mock parent and choice completion."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from six import Six, SEEDS
import hashlib,ast
root=Path(__file__).resolve().parents[5]
fp=root/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22/fullpass.py'
src=fp.read_bytes()
assert hashlib.sha256(src).hexdigest()=='35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b'
tree=ast.parse(src)
tree.body=[v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name=='all_metrics']
assert len(tree.body)==1
def need(v):assert v
exec(compile(tree,str(fp),'exec'))
def freeze(v):
    w=v.copy()
    w.flags.writeable=False
    return w
gen=np.random.default_rng(716)
packages={}
stream=[]
rows=[dict(key='mock',excess=1)]
y=gen.uniform(-2.,2.,(30,2)).astype(np.float32)
truth=freeze(y)
for t,s in enumerate(SEEDS):
    tr=gen.uniform(-20.,20.,(63,6,80,4)).astype(np.float32)
    tr[:,:,30:,:]=np.nan
    tr[:,:,:30,2:]=np.nan
    p=gen.uniform(.02,.2,(63,6)).astype(np.float32)
    p[0]=[.05,.3,.3,.15,.1,.1]
    p[62]=[.01,.04,.1,.2,.5,.15]
    k=np.argmax(p,axis=1)
    assert k[0]==1 and k[62]==4
    cp=tuple(freeze(v) for v in (tr[:,:,:30,:2],p,k))
    m=freeze(all_metrics((tr,p,k),y.astype(float),len(k)))
    native=tr[0,1,:30,:2].astype(float)
    cm=native-gen.normal(size=(30,2))
    step=gen.normal(size=(30,2))
    active=t!=1
    g=t!=0
    path=[cm,cm-step if g else cm,cm-step,cm+(tr[62,4,:30,:2].astype(float)-native) if active else cm,
          cm+gen.normal(size=(30,2)) if g else cm,cm+gen.normal(size=(30,2))]
    a=dict(S0=[native],C_med=[cm],N6=dict(output=[path[1]],ungated_step=[step]),
           S=dict(output=[path[3]],acted=[active],ungated_row=[62]),
           M1=dict(output=[path[4]]),M2=dict(output=[path[5]]),window_id=['w'])
    packages[s]=dict(system=s,metadata=dict(rows=rows),private=a,
        windows=[dict(actions=range(63),candidate_ids=[50],window_id='w')])
    stream.append((s,cp,m,path,active))
    tr.fill(np.nan)
    p.fill(0)
    k.fill(-1)
y.fill(np.nan)
primary_done=choice_done=True
out={}
def take(s,i,key,m,rc,sse,arms,why):
    assert primary_done and choice_done and key=='mock' and why is None
    _,(v,p,k),orig,path,active=stream[SEEDS.index(s)]
    assert orig is m
    native=v[0,k[0]].astype(float)
    for col,x in enumerate(path):
        j=62 if col==3 and active else 0
        modes=v[j].astype(float)+(x-v[j,k[j]].astype(float))
        dist=1000*np.hypot(*(modes-truth).transpose(2,0,1))
        loss=dist.mean(1)
        np.testing.assert_allclose(arms[col],[loss[k[j]],np.average(loss,weights=p[j].astype(float)),
                                  min(loss),dist[k[j],29]],rtol=1e-13,atol=1e-9)
    np.testing.assert_allclose(sse,((native-truth)**2).sum())
    expect=[1000*np.linalg.norm(v[r,k[r]].astype(float)-native+path[0]-truth,axis=1).mean()
            for r in range(32,63)]
    np.testing.assert_allclose(rc,expect)
    out[s]=True
def oracle(s,i,key,fde,why):
    v,p,k=stream[SEEDS.index(s)][1]
    np.testing.assert_allclose(fde,[1000*np.linalg.norm(v[r,k[r],29].astype(float)-truth[29])
                                    for r in [0]+list(range(32,63))])
o=Six(packages,take,oracle)
for s,cp,m,*_ in stream:
    o.actions(s,0,'mock',m,None)
o.window(key='mock',predictions_by_seed={s:cp for s,cp,*_ in stream},target_xy=truth,mask30=np.ones(30,bool),
         mask_accepted=True,reason=None,system_reasons=dict.fromkeys(SEEDS))
assert tuple(out)==SEEDS and all(v['nonfinite']==0 for v in o.finish().values())
print('PASS mock post-parent and choice order, float32 private copies, original buffer overwritten, first tied top, R last row, distinct S probabilities, abstention, N6 off vs n6u, M1/M2, all 31 R and raw FDE, SSE in m2')
