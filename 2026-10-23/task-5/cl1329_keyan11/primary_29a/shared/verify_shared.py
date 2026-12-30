from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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
from dataclasses import replace
import sys
import numpy as np
targets=[["cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"],["cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"],["cl1329_keyan11/primary_29a/p12_bridge.py","d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"],["cl1329_keyan11/primary_29a/shared/shared_target.py","1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"]]
for p,h in targets:read(T/p,h)
sys.path[:0]=list(dict.fromkeys(str((T/p).parent) for p,h in targets))
import shared_target as st
import p12_bridge,book16,exact16
for mod,(p,h) in zip((exact16,book16,p12_bridge,st),targets):
    ck('origin '+mod.__name__,Path(mod.__file__).resolve(),T/p)
active=False
events=[]
def monitor(event,args):
    if active and event in ('open','os.listdir','os.scandir','socket.connect','subprocess.Popen','os.system'):
        events.append(event)
        raise RuntimeError(event)
sys.addaudithook(monitor)
pins=('pin-L','pin-R','pin-E')
keys=('toy-left','toy-right','toy-empty')
folds=tuple(int.from_bytes(hashlib.sha256(b'womd-fold-v1|'+w.encode()).digest(),'big')%5 for w in keys)
signals={'blank':(0,0,0),'direct':(-250,0,0),'move':(0,125,0),'both':(-250,125,0)}
print('vector: position view keys folds pins immutable-identical y cal residual reconstruct')
active=True
seen=0
for model in ('AutoBot','NDPNet','Wayformer','DenseTNT'):
    view='F0-29' if model in ('NDPNet','DenseTNT') else 'F0'
    for geometry in ('axial','plane'):
        xy=geometry=='plane'
        for world,steps in signals.items():
            result=st.run(model,geometry,world)
            good=[]
            for j,s in enumerate(result):
                rows=s.windows
                group=[(s.seed,s.cell,s.geometry,s.world)==(j,model,geometry,world),
                       s.view==view,tuple(w.key for w in rows)==keys,
                       tuple(w.fold for w in rows)==folds,tuple(w.anchor for w in rows)==pins]
                for i,w in enumerate(rows):
                    # Independent fixed frame arithmetic, no entry/scoring helpers.
                    anchor=(5125/2+1000*i,1375 if xy else 0)
                    step=steps[i]
                    y=[(anchor[0]+step,anchor[1]) if (t<15 or not xy) else
                       (anchor[0],anchor[1]+step) for t in range(30)]
                    c=(2500+1000*i+125*j,1000+250*j if xy else 0)
                    u=[(x-c[0],v-c[1]) for x,v in y]
                    group.extend((w.target is result[0].windows[i].target and not w.target.flags.writeable,
                                  np.array_equal(w.target,y),np.array_equal(w.cal,[c]*30),
                                  np.array_equal(w.u,u),np.array_equal(w.cal+w.u,y)))
                good.append(all(group))
            ck('PASS '+model+' '+geometry+' '+world,tuple(good),(True,True,True))
            seen+=1
ck('joint groups',seen,32)
model,geometry,world='NDPNet','plane','both'
bank=st._main_view(model,geometry,world)
good=st._build(model,geometry,world,bank)
st._check(model,geometry,world,bank,good)
def bad(reason,j,s):
    rows=list(good)
    rows[j]=s
    try:st._check(model,geometry,world,bank,tuple(rows))
    except ValueError as ex:obs=str(ex)
    else:obs='accepted'
    ck('REJECT '+reason,obs,reason)
def one(**change):
    rows=list(good[1].windows)
    rows[1]=replace(rows[1],**change)
    return replace(good[1],windows=tuple(rows))
def last(a):
    x=a.copy()
    x[-1,0]+=1.
    x.setflags(write=False)
    return x
w=good[1].windows[1]
bad('shared-target',1,one(target=last(w.target)))
bad('window-order',1,replace(good[1],windows=good[1].windows[::-1]))
bad('anchor',1,one(anchor='wrong'))
bad('view',2,replace(good[2],view='F0'))
bad('world',1,replace(good[1],world='blank'))
bad('closure',1,one(u=last(w.u)))
active=False
ck('during-call monitored attempts',events,[])
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
