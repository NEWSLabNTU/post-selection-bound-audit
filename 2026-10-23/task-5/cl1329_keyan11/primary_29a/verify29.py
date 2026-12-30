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
import sys,math,json,typing,fractions
import numpy as np
targets=[["cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"],["cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"],["cl1329_keyan11/primary_29a/p12_bridge.py","d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"]]
for p,h in targets:read(T/p,h)
sys.path[:0]=[str(D),str((T/targets[1][0]).parent)]
mode='import'
events=[]
attempts=[]
def audit(event,args):
    if event not in ('open','os.listdir','os.scandir','os.system','subprocess.Popen',
                     'socket.connect','socket.getaddrinfo','os.remove','os.rename','os.mkdir'):
        return
    if mode=='import':
        events.append((event,str(args[0]),str(args[1]) if len(args)>1 else ''))
    elif mode=='exercise':
        attempts.append(event)
        raise RuntimeError('forbidden attempt in exercise')
sys.addaudithook(audit)
import p12_bridge as api
import book16,exact16
mode='idle'
print('LOADING observations after standard library and NumPy, includes bytecode probes')
for item in events:print('load event',item)
for module,(path,h) in zip((exact16,book16,api),targets):
    ck('origin '+module.__name__,Path(module.__file__).resolve(),T/path)

models=('AutoBot','NDPNet','Wayformer','DenseTNT')
expect={'blank':(0,0),'direct':(-250,0),'move':(0,125),'both':(-250,125)}
def independently(row,model,index,seed,geometry,signed):
    # This computes the contract directly from fixture constants; no call to
    # adapter helpers, no use of an observed trajectory to construct the expected one.
    key=('toy-left','toy-right','toy-empty')[index]
    fold=int.from_bytes(hashlib.sha256(b'womd-fold-v1|'+key.encode()).digest(),'big')%5
    n=31 if model=='Wayformer' else 2
    order=tuple((j,k) for j in range(101,101+n) for k in ((800,) if n==31 else (800,801)))
    if model=='AutoBot':order=order[::-1]
    if index==2:order=()
    offsets=tuple(range(1+n,1+n+len(order)))
    plane=geometry=='plane'
    native=(2000+1000*index+125*seed,1000+250*seed if plane else 0)
    cal=(native[0]+500,native[1])
    u=[(signed,0)]*15+([(0,signed)] if plane else [(signed,0)])*15
    deltas=[]
    for j in range(len(order)):
        length=125*(j+1)
        first=(0,length) if plane and j%2 else (length,0)
        second=first[::-1] if plane else first
        deltas.append([first]*15+[second]*15)
    target=np.asarray(deltas).reshape(len(order),30,2)
    observed=(row['key']==key,row['fold']==fold,row['rows']==offsets,
        row['actions']==order,np.array_equal(row['native'],[native]*30),
        np.array_equal(row['cal'],[cal]*30),np.array_equal(row['d'],target),
        np.array_equal(row['u'],u),row['H_C']==(125 if index==1 and signed==125 else 0))
    return tuple(map(bool,observed))
def reject(name,fn,reason):
    try:fn()
    except ValueError as exc:actual=str(exc)
    else:actual='accepted'
    ck('REJECT '+name,actual,reason)
    ck('events '+name,tuple(attempts),())

print('vector: key fold physical-row ordered-pair native calibration displacement residual H_C')
mode='exercise'
cases=0
for model in models:
    for seed in (0,1,2):
        for kind in ('axial','plane'):
            for world,(left,right) in expect.items():
                rows=api.run(model,seed,kind,world)
                ck('PASS '+model+' '+str(seed)+' '+kind+' '+world,
                   (len(rows),tuple(independently(row,model,i,seed,kind,x)
                                    for i,(row,x) in enumerate(zip(rows,(left,right,0)))),tuple(attempts)),
                   (3,((True,)*9,)*3,()))
                cases+=1
ck('positive cases',cases,96)
for name,placeholder in [('ledger','fixture://mixed/blocked'),('demo','fixture://real-demo/blocked'),('target','fixture://real-label/blocked')]:
    reject(name,lambda:api.run('AutoBot',0,'axial','both',**{name:placeholder}),name)

def bad(tag,model,kind,why):
    data=api._toy(model,0,kind)
    row=data['rows'][0]
    if tag=='mixed':row['action_ade']=()
    if tag=='ab':data['offsets']=tuple(v-int(j==1) for j,v in enumerate(data['offsets']))
    if tag=='nd':data['rows'][1]['index']=row['index']
    if tag=='wf':row['b7']=(row['b7'][0],row['b7'][1]+1)
    if tag=='dt':data['edition']='A'
    if tag=='axial':row['cal_m'][0,1]=0.125
    if tag=='plane':row['top_m']=row['top_m'][:,:29]
    reject(tag,lambda:api._exercise(data,'both'),why)
bad('mixed','NDPNet','plane','columns')
bad('ab','AutoBot','plane','offsets')
bad('nd','NDPNet','plane','index')
bad('wf','Wayformer','plane','pool')
bad('dt','DenseTNT','plane','edition')
bad('axial','AutoBot','axial','axial')
bad('plane','AutoBot','plane','top-shape')
mode='idle'
ck('during exercise open/directory/write/subprocess/network attempts',attempts,[])
for p,h in targets:read(T/p,h)
print('RESULT: PASS')
