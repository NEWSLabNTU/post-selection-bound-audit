"""New in-memory adapter cases only. No cache, model, actual inputs or sampling."""
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
from hashlib import sha256
from copy import deepcopy
import json
import sys
import traceback
import numpy as np

D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'


def check(label,want,got):
    same=want==got
    print(label,'expected',repr(want),'observed',repr(got),'MATCH' if same else 'STOP',file=out,flush=True)
    if not same:
        raise SystemExit(2)


def negative(err,fn,*args):
    try:
        fn(*args)
    except ValueError as e:
        check('refusal '+fn.__name__,err,str(e))
        return
    check('refusal '+fn.__name__,err,'accepted')


def source(name,path,h):
    raw=path.read_bytes()
    check('pinned '+name,h,sha256(raw).hexdigest())
    sys.modules[name]=m=ModuleType(name)
    exec(compile(raw,str(path),'exec'),m.__dict__)
    return m


def sig(x,suffix=b''):
    v=json.dumps(x,ensure_ascii=False,separators=(',',':'),sort_keys=True,allow_nan=False)
    return sha256(v.encode('utf8')+suffix).hexdigest()


def saved(x):
    return sig(x,b'\n')


def arrays(values,full):
    n=len(values)
    t=np.zeros((n,6,60,5) if full else (n,6,30,2),dtype=np.float32)
    p0=np.zeros((n,6),dtype=np.float32)
    # Use mode two to expose an accidental mode-zero choice.
    p0[:,2]=1.
    t[:,2,:30,0]=np.asarray(values)[:,None]
    return dict(trajectory=t,probability=p0,top1=np.full(n,2,dtype=np.int16))


def example(seed,curve=False):
    ix=(20261006,20261007,20261008).index(seed)
    routes=(('N1',1,'0.3'),('N1',2,'1.0'),('N1',3,'3.0'),
            ('N1b',1,'0.3'),('N1b',2,'1.0'),('N1b',3,'3.0')) if curve else (
            ('N1',0,'0.1'),('N1b',0,'0.1'),('N2',0,'0.01'),('N2',1,'0.1'))
    mode='BASE' if curve else ('FIRST' if ix==0 else 'LEDGER')
    model=dict(model='Wayformer',epoch=150,precision='float32/highest',deterministic=True,
               checkpoint_sha256=sig([seed,'toy']),config_sha256=sig('cfg'),source_sha256=sig('model'))
    ledger=dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,K=31,slots=32,
                store='full',code_sha256=sig('ledger'),cache_sha256=sig('cache'),model=model)
    formal=dict(header_sha256=saved(ledger),windows=[])
    gate=[]
    rows=[]
    for i in (0,1):
        sid='symbol'+str(i)
        k=0 if i else 31
        slots=['ego']+([None]*31 if i else ['v%02d'%j for j in range(1,32)])
        outs=[] if i else ['a','b']
        key=dict(recording_id=sid,anchor_us=500+i,center_id='ego')
        wid=sig(key)
        keys=[(0,-1,-1,None,None)]
        keys.extend((1,j,-1,slots[j],None) for j in range(1,k+1))
        keys.extend((2,j,l,slots[j],v) for j in range(1,k+1) for l,v in enumerate(outs))
        actions=[dict(kind=('S0','D','R')[a],slot=b,candidate=c,object_id=d,candidate_id=e)
                 for a,b,c,d,e in keys]
        shard=sig(['toy',seed,i])
        formal['windows'].append(dict(key=key,window_id=wid,slot_ids=slots,candidate_ids=outs,actions=actions,
                batches=[[0,len(keys)]],shard_sha256=shard,input_sha256=[sig(['orig',i,j]) for j in range(len(keys))]))
        frame=w.Frame(i,sid,wid)
        base=[8.] if i else [8.]+[1.]*31+[[5.,8.,8.],[10.,4.,6.],[8.,8.,6.]][ix]+[8.]*59
        if curve:
            orig=(frame,8000.,0. if i else 4000.)
        elif mode=='FIRST':
            orig=(sid,slots,outs,keys,np.asarray(base,dtype=np.float64)*1000.)
        else:
            arr=arrays(base,True)
            orig=b.LedgerRow(wid,shard,(arr['trajectory'],arr['probability'],arr['top1']))
        rows.append(b.Window(frame,np.zeros((30,2),dtype=np.float64),orig,{}))
        gate.append(dict(ordinal=i,window_id=wid,input_sha256={}))
    cw=sig([r.frame.window_id for r in rows])
    common=dict(code_sha256=sig('noise'),action_cache_index_sha256=sig('cache'))
    binding=dict(seed=seed,checkpoint_sha256=model['checkpoint_sha256'],formal_sha256=saved(formal),
                 cache_sha256=sig('cache'),code_sha256=sig('noise'),input_window_set_sha256=cw)
    params={'input_gates':sig('p'),'zero_gates':sig(['z',seed])}
    inputs=dict(common,segment='input_gates',version='R',gates=['P','T','U','K'],windows_sha256=cw,
                params_sha256=params['input_gates'],counts={'windows':2})
    zero=dict(common,segment='zero_gates',version='R',gates=['R','V'],windows_sha256=cw,
              params_sha256=params['zero_gates'],binding=deepcopy(binding),R=dict(windows=1),V=dict(windows=2,rows=95))
    positive=[]
    indices={}
    for r in routes:
        m,a,txt=r
        full=m=='N2'
        params[r]=sig([r,seed])
        fields=dict(method=m,amplitude_index=a,amplitude_m=float(txt),version='R')
        share=dict(binding,**fields,schema='cl807-noise-v1',scope='production',window_set_sha256=cw,
                   packing='formal',batch_size=128,store='full' if full else 'xy30')
        head=saved(share)
        run=dict(common,set=fields,segment='positive',windows=2,binding=deepcopy(binding),
                 params_sha256=params[r],share_header_sha256=head,rows=95 if full else 62,windows_with_rows=2 if full else 1)
        positive.append((run,share))
        index=dict(identity=deepcopy(share),header_sha256=head,windows=[])
        indices[r]=index
        for i,x in enumerate(rows):
            wid=x.frame.window_id
            seq=formal['windows'][i]['actions'] if full else list(range(0 if i else 62))
            n=len(seq)
            arrhash=[sig([r,seed,i,j]) for j in range(n)]
            gate[i]['input_sha256'][m+'_a'+str(a)]=sig(arrhash)
            if not n:
                x.positive[r]=None
                continue
            rec=dict(window_id=wid,version='R',header_sha256=head,file=wid+'.npz',bytes=9,sha256=sig(['part',seed,i,r]))
            index['windows'].append(deepcopy(rec))
            rec['meta']=dict(window_id=wid,keys=seq,input_sha256=arrhash,batches=[[0,n]],occupancy=0 if i else 31,
                    L=0 if i else 2,n_angles=(0 if i else 33) if full else (62 if m=='N1' else 1922))
            if full:
                normal=[[5.,8.,8.],[10.,4.,6.],[8.,8.,6.]]
                changed=[[4.,8.,8.],[7.,6.,3.],[8.,8.,5.]]
                vals=[8.+a] if i else [8.]+[1.]*31+(changed if a else normal)[ix]+[8.]*59
            else:
                vals=[(5. if m=='N1' else 6.)-a]+[8.]*61
            x.positive[r]=(rec,arrays(vals,full))
    heads=w.Headers(ledger,inputs,zero,tuple(reversed(positive)))
    pins=w.Pins(seed,model['checkpoint_sha256'],model['config_sha256'],model['source_sha256'],
        sig('ledger'),sig('cache'),saved(formal),sig('noise'),cw,2,params,{r:saved(v) for r,v in indices.items()})
    roster=NS(store=(1,0),ids=('symbol1','symbol0'))
    return ('W07' if curve else 'W06',pins,heads),(formal,indices,gate,roster),mode,tuple(reversed(rows))


def projected(col):
    z,s=p.point(col)
    return p.Estimate(col.route,z,{}, {},s)


def exercise():
    A,B,C=(20261006,20261007,20261008)
    cases=[example(s) for s in (A,B,C)]
    heads,meta,mode,frames=cases[1]
    cv,cm,dm,cf=example(B,True)
    plan=w.header_only(*heads)
    curve=w.header_only(*cv)
    check('routes physical / search',(4,6),(len(plan.routes),len(curve.routes)))
    for attr,name,newvalue,reason in [
        ('ledger',('model','epoch'),151,'MODEL'),('inputs',('version',),'S','GATE'),
        ('zero',('binding','seed'),C,'ZERO_BINDING'),('positive',(0,1,'store'),'xy30','SHARE'),
        ('positive',(0,0,'rows'),94,'RUN_COUNT')]:
        hh=deepcopy(heads[2])
        place=getattr(hh,attr)
        for step in name[:-1]:
            place=place[step]
        place[name[-1]]=newvalue
        negative(reason,w.header_only,heads[0],heads[1],hh)
    h=heads[2]
    for entries,reason in [(h.positive[:-1],'INCOMPLETE'),(h.positive+h.positive[:1],'DUPLICATE'),
                           (h.positive+(cv[2].positive[0],),'OUTSIDE_BATCH')]:
        negative(reason,w.header_only,'W06',heads[1],h._replace(positive=entries))
    bound=w.bind_indices(plan,*meta)
    check('ordered dense / q / selected',(2,1,(1,0)),(len(meta[1][plan.routes[2]]['windows']),
          len(meta[1][plan.routes[0]]['windows']),bound.layout.selected))
    formal,idx,gate,roster=meta
    negative('FORMAL_PIN',w.bind_indices,plan,dict(formal,header_sha256=sig('no')),idx,gate,roster)
    bad=deepcopy(idx)
    bad[plan.routes[0]]['windows'][0]['bytes']=10
    negative('SHARE_PIN',w.bind_indices,plan,formal,bad,gate,roster)
    negative('GATE_ORDER',w.bind_indices,plan,formal,idx,[dict(gate[0],ordinal=1),gate[1]],roster)
    negative('FINAL',w.bind_indices,plan,formal,idx,gate,NS(store=(0,1),ids=roster.ids))
    q=plan.routes[0]
    record,arr=frames[1].positive[q]
    check('retained key count q',62,w.match_record(bound,q,0,record))
    negative('RECORD_FIELDS',w.match_record,bound,q,0,idx[q]['windows'][0])
    negative('GAP',w.match_record,bound,q,1,record)
    for name,value,reason in [('keys',list(range(61,-1,-1)),'META_GRID'),('batches',[[0,61]],'META_GRID'),
                              ('input_sha256',[sig('wrong')]*62,'META_INPUT')]:
        negative(reason,w.match_record,bound,q,0,dict(record,meta=dict(record['meta'],**{name:value})))
    negative('TOP1',b.losses,dict(arr,top1=np.zeros(62,dtype=np.int16)),frames[1].target,62,False)
    negative('NEED_GRID',b.consume,plan,*meta,'BASE',frames)
    negative('FRAME',b.consume,plan,*meta,mode,frames[::-1])
    badrow=frames[0]._replace(original=frames[0].original._replace(shard_sha256=sig('wrong')))
    negative('LEDGER_BINDING',b.consume,plan,*meta,mode,(badrow,frames[1]))
    ah,am,ma,af=cases[0]
    item=list(af[0].original)
    item[3]=[(1,-1,-1,None,None)]
    negative('FIRST_KEYS',b.consume,w.header_only(*ah),*am,ma,(af[0]._replace(original=tuple(item)),af[1]))
    units=[b.consume(w.header_only(*x),*y,z,iter(v)) for x,y,z,v in cases]
    status=tuple(u.source for u in units)
    check('original winner at active frame',[(1,'a'),(1,'b'),(2,'a')],
          [(o.picks[1].physical[1],o.picks[1].physical[4]) for o in status])
    check('empty frame abstains',['S0']*3,[o.picks[0].physical[0] for o in status])
    u=units[1]
    allcols=[[b.incoming(t,i,status) for t in units] for i in range(2)]
    check('two incoming sources per target',[(B,C),(A,C),(A,B)]*2,[x.sources for row in allcols for x in row])
    small=projected(allcols[0][1])
    check('0.01 R, no S',(1.,False),(small.point['R'],'S' in small.point))
    c=allcols[1][1]
    e=projected(c)
    check('B self and foreign payoffs in mm',(-2000.,4000.,2000.,1000.,2000.,5000.),
          tuple(c.values[1][m,s] for m in ('d','dp') for s in (A,B,C)))
    check('B incoming signed',(-.5,.5,.2,1.),tuple(e.point[t,s] for t in ('Q','Qp') for s in (A,C)))
    check('B ordinary hook',{A:-.5,C:.5},b.ordinary_check(c))
    negative('ORIGINAL_Q',b.estimate,c,c.frames,None,None,{})
    check('B N2 points to 12 decimals',(.4,0.,.6,.4,-.5,500.),tuple(round(e.point[t],12)
              for t in ('R','T','Tp','S','Sp','native_abs')))
    check('three individual R averaged',.8,round(b.three_points([projected(z) for z in allcols[1]])['R'],12))
    missing=projected(b.incoming(u,1,(status[0],status[1],b.Missing(C,'symbol-only'))))
    check('one absent source',(-.5,None,None,None,0),(missing.point['Q',A],missing.point['Q',C],
          missing.point['T'],missing.point['Tp'],missing.support['Q',C]))
    negative('MISSING',b.incoming,u,1,(status[0],status[1],b.Missing(C,'')))
    negative('SUPPORT',b.incoming,u,1,(status[0]._replace(cache=sig('other')),status[1],status[2]))
    check('small search P/rho, zero gap included',[(1500.,.75),(1000.,.5)],
          [(x.point['P'],x.point['rho']) for x in map(projected,u.search.values())])
    big=b.consume(curve,*cm,dm,iter(cf))
    check('curve scoping',(0,6,None),(len(big.pairs),len(big.search),big.source))
    negative('N2_ONLY',b.incoming,big,1,status)
    for key,expect in [('N1',(1500.,2000.,2500.,3000.)),('N1b',(1000.,1500.,2000.,2500.))]:
        prior=projected(u.search[key,0,'0.1'])
        large=[projected(v) for r,v in big.search.items() if r[0]==key]
        check('previous point plus curve '+key,expect,tuple(v.point['P'] for v in p.curve_points(prior,large)))
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'checked.txt').open('x',encoding='utf8',newline='\n') as out:
        try:
            j=source('noise28j',T/'cl1328_wf_origin/aux_wf_28j/noise28j.py','65a34c6afe5867dd05ea26c42e683ea6e610956dce14bb09e60b8e1e77e95b12')
            p=source('paired28j',T/'cl1328_wf_origin/aux_wf_28j/paired28j.py','6fcb9ef434617be2d3b9d790d38e50d154f74b5304de98d1bacccb3d04eee612')
            w=source('wire28k',D/'wire28k.py','0d7ff9c135e857f83782efdd6638fc7a01006def578948ca4ed79488dc60936d')
            b=source('bridge28k',D/'bridge28k.py','e45e1291d6c79ac3641afe64ae3f522d40e96410a57b6e7187c511bb8e1ec484')
            exercise()
        except Exception:
            traceback.print_exc(file=out)
            raise
