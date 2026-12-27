from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import sys
sys.path.insert(0,str(D))
sw={"fallback.py":"f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b","columns.py":"044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c","run_fb.py":"e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579"}
def software():
    for k,h in sw.items():read(D/k,h)
software()
import fallback as F,columns as C,run_fb as R

import io,json,struct,contextlib,copy,os
import numpy as np
S=F.SEEDS
K=F.ARMS
ids=tuple('ABCD')
folds=(0,0,1,1)
can=[1,1,1,0]
m=np.array([[0,0,0,3],[1,1,3,3],[0,1,2,3]]*2)
base=np.array([10.,3.,-7.,12.])
def toy(i):
    x=np.array([[(0,0,-3)[i],0,3,0],[6,-3,-1,0],[3,-4,0,0],[0,1,0,0]],float)
    on=np.array([[i!=1,0,1,0],[1,1,1,0],[1,1,0,0],[1,1,0,0]],bool)
    return x,on
def reject(label,why,fn):
    try: fn()
    except F.Stop as e: got=e.args[0]
    else: got='accepted'
    ck(label,got,why)
def policy():
    return {k:dict(mode='record',proof='c'*64,counts_reviewed=True,counts={}) for k in K}
def fake_reference(model):
    old=model=='NDPNet'
    return dict(model=model,key='all/N6/comb_minus_corr',raw=[-.25,-.25,0.] if old else [1.25,0.,4.5],
                shown='-0.250 [-0.250, 0.000]' if old else '1.250 [0.000, 4.500]')
def pack(z):
    blocks=[]
    def enc(v):
        if isinstance(v,np.ndarray):
            blocks.append(v.tobytes())
            return ['a',v.dtype.str,list(v.shape)]
        if isinstance(v,dict):return ['map',[[k,enc(x)] for k,x in v.items()]]
        if isinstance(v,list):return ['l',[enc(x) for x in v]]
        return v
    h=R.enc(enc(z))
    return struct.pack('>Q',len(h))+h+b''.join(blocks)
def toy_input(model,i):
    x,on=toy(i)
    p=policy()
    meta=dict(gate={'pass':True},bootstrap=dict(sha='fake'))
    if model in C.T1:
        lines=[]
        for j,w in enumerate(ids):
            c,s,d,n=(base[j]+x[:,j]).tolist()
            f={'C_eval':base[j],'S':s,'N6':n,'W1':x[1,j],'W4':x[3,j],'W2':x[1,j]-x[3,j],
               'other_totals':{K[0]:c,K[2]:d},'S_action':['R',0,1] if can[j] else None}
            for k,v in zip(K,on[:,j]):f[k.split('|')[0]+'_abstain']=not v
            if model=='DenseTNT':
                f.pop('N6_abstain')
                p[K[3]].update(mode='absent',absence_confirmed=True)
            lines.append(R.enc({'id':w,'fold':folds[j],'index':j,'outside':[0]*can[j],'F0-29':f}))
        return [R.enc(meta),b''.join(lines)],p
    if model=='AutoBot':
        meta.update(n=4,arms=dict(acted_counts={k:int(b.sum()) for k,b in zip(K,on)},per_fold={}))
        hdr=['scenario_id','fold','replaceable','C_eval_minus_S0_mm','S_F0_action_row',
             'S_F0_increment_mm','N6_F0_increment_mm']+[k.replace('|','_')+'_total_mm' for k in K]+['flag0','flag2','flag3']
        a=[','.join(hdr)]
        wq=['window_id,L_w']
        for j in (1,3,0,2):
            wq.append(ids[j]+','+str(can[j]))
            a.append(','.join(map(str,[ids[j],folds[j],can[j],base[j],2 if can[j] else -1,x[1,j],x[3,j],
                                      *(x[:,j]+base[j]),*on[[0,2,3],j].astype(int)])))
        for l,k in enumerate(K):
            p[k]['counts']['total']=['arms','acted_counts',k]
            if l!=1:p[k].update(mode='flag',path=['flag'+str(l)])
        return [R.enc(meta),'\n'.join(a).encode(),'\n'.join(wq).encode()],p
    arm=np.zeros((4,18));arm[:,[1,2,3,12]]=x.T
    meta['duals']=[np.column_stack((base,np.zeros((4,7))))]
    for l,k in enumerate(K):p[k].update(mode='flag',path=[6,l])
    return [pack([0,0,0,meta,0,0,on,0,0,[[0,[0]*q] for q in can],arm,[[w,q] for w,q in zip(ids,can)]])],p
def take(model,i):
    buf,p=toy_input(model,i)
    return C.extract(model,S[i],buf,p,ids,folds,True,'fake')
def evaluate(model,rows,draw=m):
    return F.cell(model,rows,S,ids,folds,draw,fake_reference(model) if model in F.PUBLIC else None)

tables={}
for model in R.MODELS:
    rr=[take(model,i) for i in range(3)]
    for i,r in enumerate(rr):
        x,on=toy(i)
        if model=='DenseTNT':on[3,0]=False
        ck(model+' inc '+str(i),r['inc'].tolist(),x.tolist())
        ck(model+' on '+str(i),r['on'].tolist(),on.tolist())
    tab=tables[model]=evaluate(model,rr)
    for u,d,lo,hi in [('all',4,-1.5,1.5),('own',3,-3.,2.)]:
        ck(model+' '+u+' points',[e['point'] for e in tab[u].values()],[-1/d,2/d,-2/d,-1/d])
        ck(model+' '+u+' bands',[e['A95'] for e in tab[u].values()],
           [[lo,hi],[.5,.75],[-2.,1.5],[-3.75,0.]] if u=='all' else [[lo,hi],[2/3,1.],[-4.,2.],[-5.,0.]])
        ck(model+' '+u+' denominator',[e['n'] for e in tab[u].values()],[d]*4)
        ck(model+' '+u+' seed counts',[(z[u]['cg_closed'],z[u]['s_in_closed']) for z in tab['seeds'].values()],
           [(d-2,1),(d-1,2),(d-2,1)])
    if model in F.PUBLIC:ck(model+' N6 legacy',F.control(rr).tolist(),[0.,0.,-1.,0.] if model=='NDPNet' else [6.,0.,-1.,0.])
    else:ck('explicit proxy',tab['seeds'][str(S[0])]['source'][K[3]]['method'],'increment_nonzero')

# Each counterexample changes one coordinate or one input identity.
x,b=toy(0)
for i in range(4):
    z=F.paired(x,b); z[i,0]+=1
    reject('identity '+str(i),'identity',lambda:F.check_identity(z,x,b[0]))
bad=x.copy();bad[0,1]=1
reject('closed value','closed',lambda:F.paired(bad,b))
for key,v,why in [('seed',S[1],'roster'),('ids',tuple('BACD'),'key-fold'),('fold',[1,0,1,1],'key-fold'),('own',[1]*4,'own')]:
    q=copy.deepcopy(rr);q[0][key]=v
    reject('wrong '+key,why,lambda:evaluate('DenseTNT',q))
q=copy.deepcopy(rr);q[1]['counts'][K[0]]={'fold':{'0':0,'1':1},'total':1}
ck('exact counts',evaluate('DenseTNT',q)['all'],tables['DenseTNT']['all'])
q[1]['counts'][K[0]]['fold']['0']=1
reject('fold count','count-fold',lambda:evaluate('DenseTNT',q))
q[1]['counts'][K[0]]={'total':2}
reject('total','count-total',lambda:evaluate('DenseTNT',q))
buf,p=toy_input('NDPNet',0)
p[K[0]]['mode']='absent'
reject('cannot replace real zero','prefer-bit',lambda:C.extract('NDPNet',S[0],buf,p,ids,folds,True,'fake'))
buf,p=toy_input('DenseTNT',0)
p[K[3]]['absence_confirmed']=False
reject('unknown absence','absence',lambda:C.extract('DenseTNT',S[0],buf,p,ids,folds,True,'fake'))
q=evaluate('DenseTNT',rr,np.vstack((m,[3]*4)))
ck('empty draw',q['own']['minus_CG'],dict(n=3,point=-1/3,A95=None))
ck('empty subset',F.effect(np.full(4,np.nan),np.full(6,np.nan)),dict(n=0,point=None,A95=None))
model='NDPNet'
q=[take(model,i) for i in range(3)]
q[0]['old'][2][0]=False
reject('fake N6 gate','G-exact',lambda:evaluate(model,q))
ref=fake_reference(model)
for label,k,v,category in [('wrong column','key','all/N6/comb_minus_S','G-key'),('display','shown','wrong','G-shown')]:
    r={**ref,k:v}
    reject(label,category,lambda:F.compare_g(model,dict(point=-.25,A95=[-.25,0.]),r))
for label,v in [('wrong sign',[.25,-.25,0.]),('lower differs',[-.25,np.nextafter(-.25,-1.),0.]),('upper differs',[-.25,-.25,.01])]:
    reject(label,'G-exact',lambda:F.compare_g(model,dict(point=v[0],A95=v[1:]),ref))

def mtr(npass):
    rec={};rc={s:str(s) for s in S}
    for i,s in enumerate(S):
        u=dict(index='idx',source=rc[s],gate={'pass':i<npass})
        x,on=toy(i)
        counts={k:dict(acted=int(b.sum()),abstained=3-int(b.sum()),not_replaceable=1) for k,b in zip(K,on)}
        t=dict(zip(K,x+base));t.update(baseline=base,S_choice=on[1]*1-1,Sdonor_choice=on[2]*1-1)
        rec[s]=((dict(u,unit='mm'),t if i<npass else {}),(dict(u,order_sha256='order',counts=counts),
                                                        dict(zip(K,on),replaceable=can) if i<npass else {}))
    return dict(records=rec,passers=S[:npass],ids=ids,folds=folds,order_sha256='order',index='idx',receipts=rc,draws=F.registered(4))
for n,tag in enumerate(('no_passer','single_only','joint','joint')):
    obj=F.mtr_fallback(**mtr(n))
    ck('mtr '+str(n),obj['scope'],tag)
    if n==3:ck('mtr paired',obj['table']['all']['minus_CG']['point'],-.25)
q=mtr(3);q['draws'][0,0]=(int(q['draws'][0,0])+1)%4
reject('draw ID','mtr-draw',lambda:F.mtr_fallback(**q))
q=mtr(3);q['records'][S[0]][1][0]['order_sha256']='wrong'
reject('acted order','mtr-order',lambda:F.mtr_fallback(**q))

def routed(mode):
    root=D/'records'/('route_'+mode)
    if mode!='again':root.mkdir(mode=0o700)
    else:root=D/'records/route_ok'
    def fake(m):
        if m=='DenseTNT' and mode=='fault':raise RuntimeError('SECRET')
        return dict(tables[m],marker='SECRET' if m=='DenseTNT' else 'normal')
    out,err=io.StringIO(),io.StringIO()
    with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
        rc=R.quiet(lambda:R.deliver(root,fake))
    ck('streams '+mode,[rc,out.getvalue(),err.getvalue()],[0 if mode=='ok' else 2,'',''])
    if mode=='fault':
        ck('no release',[(root/n).exists() for n in ('three.json','complete.json')],[False,False])
        ck('no error snippet',C.parse((root/'restricted/hold.json').read_bytes()),{'category':'halt'})
    else:
        ck('private exact-match only',C.parse((root/'restricted/fallback.json').read_bytes())==dict(tables['DenseTNT'],marker='SECRET'),True)
        ck('public exact-match only',C.parse((root/'three.json').read_bytes())==[dict(tables[m],marker='normal') for m in F.PUBLIC],True)
        ck('closed',C.parse((root/'complete.json').read_bytes()),dict(complete=True))
if os.name=='posix':os.umask(0o077)
for kind in ('ok','again','fault'):routed(kind)
software()
print('SYNTHETIC ONLY. NO EXTERNAL INPUT. PASS')
