"""One arm of the approved order pair, then an independent readback process."""
# Same stdlib and NumPy load order as the CL1311 producer, before order imports.
import os,sys,importlib
from pathlib import Path
if __name__=='__main__' and sys.argv[3:4]==['produce']:
    import ctypes,errno,os,subprocess,shutil,csv,io,sys
    import csv,hashlib,io,json,os,sys
    import numpy as np
import highest_order as h
from highest_order import (Path,NS,sys,os,blob,sha,json,need,enc,put,np,io,sys,time,importlib,
    o,V,Q,DATA,SEL,MAIN,W,HERE,HOME,R06,R07,R08,NAMES,RUN08,ORIGIN)
import supervisor as S
need(Path(S.__file__).resolve()==HERE/'supervisor.py')

def links(s,role,grant):
    root=MAIN[s][role=='certificate']
    if s in ORIGIN:
        prev,name,auth=S.PREV[s]
        receipt=ORIGIN[s]
        z=json.loads(blob(HOME/prev/name,receipt))
        need(z['authority']==auth and z['release'] is False)
        fp=json.loads(blob(HOME/prev/'fingerprints',z['fingerprints']))
        names=NAMES[:3] if (s,role)==('07','certificate') else NAMES
        pins={n:fp[str(root/n)] for n in names}
    else:
        a,receipt=S.main08(role,grant)
        pins=a['pins']
    return NS(root=root,receipt=receipt,pins=pins,exception='07B' if s=='07' else '08B',
              C_exit=1 if s=='07' else 0,C_end='UNKNOWN' if s=='07' else 'verified')

def tail(stats,record,out,side):
    digest,batch,f=record
    need(side['n_actions']>0 and side['tensor_sha256'][-1]==digest)
    g={k:out[k][-1] for k in f}
    i,j=int(f['top1']),int(g['top1'])
    a,b=f['kept_ids'],g['kept_ids']
    need(i==int(f['probs'].argmax()) and j==int(g['probs'].argmax()))
    def diff(x,y):
        v=float(np.abs(x.astype(np.float64)-y.astype(np.float64)).max())
        need(np.isfinite(v));return v
    x,y=f['traj'],g['traj']
    for label in ('all',str(batch)+'_vs_'+str(side['batches'][-1])):
        r=stats.setdefault(label,dict(n=0,top1_flips=0,six_order_flips=0,six_set_flips=0))
        r['n']+=1;r['top1_flips']+=int(i!=j)
        r['six_order_flips']+=int(not np.array_equal(a,b))
        r['six_set_flips']+=int(set(a.tolist())!=set(b.tolist()))
        r['prob_max_abs']=max(r.get('prob_max_abs',0.),diff(f['probs'],g['probs']))
        for key,val in [('winner',diff(x[i],y[j])),('ordered',diff(x[a],y[b])),('all64',diff(x,y))]:
            r[key+'_max_abs_m']=max(r.get(key+'_max_abs_m',0.),val)
            r[key+'_gt1mm']=r.get(key+'_gt1mm',0)+int(val>0.001)

def produce(s,role,stage,inputs,check,grant):
    check()
    size=128 if role=='formal' else 1
    ticket=links(s,role,grant)
    root,run,head,rows=h.source(s,role,ticket)
    import nss07
    need(s=='07' and 'USER' not in os.environ and 'LOGNAME' not in os.environ)
    need(rows[0]['n_actions']==931 and run['s4b']['rows']==128)
    identity='b7ff3ed8c5df54e0e9172196a8f8ebcd4b86e2b50f34211b7c4e0b6ae0d0857a'
    if role=='formal':
        need(ticket.pins['RUN_IDENTITY.json']==identity and run['bound_formal_pins'] is None)
    else:
        need(role=='certificate' and run['bound_formal_pins']['RUN_IDENTITY.json']==identity)
        need(set(run['bound_formal_pins'])==set(NAMES))
    binding=nss07.bind(role,run,stage)
    manifest=json.loads(blob(inputs/'INPUT.json',DATA))
    items=manifest['windows']
    chosen=json.loads(blob(inputs/'SELECTION.json',SEL))['windows']
    ids=[i['meta']['window_id'] for i in items]
    need(W==len(ids)==len(set(ids)) and ids==head['window_order']==[r['window_id'] for r in rows])
    need([(w['window_id'],w['npz_sha256'],w['n_actions']) for w in chosen]==
         [(wid,i['sha256'],r['n_actions']) for wid,i,r in zip(ids,items,rows)])
    need(manifest['producer']==head['input_producer'])
    b,adapter,code,gpu=h.construct(s,run,head)
    code.update({p.name:sha(p.read_bytes()) for p in HERE.glob('*.py')})
    header=dict(version='mtr-query-ledger-1',ledger='order comparison',packing=role,batch_size=size,
        cache_header_sha256=DATA,model=head['model'],frame=b.entry.FRAME,window_order=ids,code=code,
        input_producer=manifest['producer'],scientific_ledger=False,action_types={'3':'occupied context object moved to last occupied slot'})
    V.same_setup(header,head)
    twin=None if size==128 else o.formal_order(S.FORMAL/'ledger',b.SEED)
    check()
    first=b.load_window(inputs,items[0])
    s4b=b.s4b_check(adapter,first[0],first[1])
    need(s4b['verdict']=='pass' and s4b['rows']==128)
    import concurrent139
    runtime_sha=concurrent139.runtime(s,run,b.torch,stage,binding)
    ctx=NS(stage=stage,b=b,adapter=adapter,role=role,check=check,rows=rows,items=items,chosen=chosen,
           root=root,inputs=inputs,head=head,first=first,native={})
    result=h.verify_h(ctx)
    hp=put(stage/'HOST_CHECK.json',enc(result))
    host=dict(seed=b.SEED,packing=role,gpu=gpu,pid=os.getpid(),reference=ticket.receipt,pins=ticket.pins,
              runtime=runtime_sha,nss=sha(S.read(stage/'NSS')),code=code,host=h.socket.gethostname(),check=hp,s4b=s4b['verdict'],windows=len(ctx.native),
              actions=result['actions'],verdict='pass',time_ns=time.time_ns())
    need(host['windows']==32)
    rh=put(stage/'HOST_CHECK_RECEIPT.json',enc(host))
    check();h.high(b.torch)
    folder=stage/'ledger';folder.mkdir();(folder/'w').mkdir()
    put(folder/'RUN_IDENTITY.json',enc(dict(model=head['model'],launch_code=code,input_sha256=DATA,
        selection_sha256=SEL,training_entry=run['training_entry'],training_record=run['training_record'],
        s4b=s4b,certificate_of=twin,host=host['host'],host_check=rh,resumed_with_windows=0,started_utc=b.utc())))
    put(folder/'HEADER.json',enc(header))
    count=0;stats={};journal=[]
    for k,item in enumerate(items):
        check()
        meta,arrays,digest,_=first if k==0 else b.load_window(inputs,item)
        need(meta['window_id']==ids[k] and digest==item['sha256'])
        out,side=o.order_window(adapter,meta,arrays,size)
        side.update(input_sha256=digest,seed=b.SEED,packing=role,checkpoint_sha256=head['model']['checkpoint_sha256'])
        if k in ctx.native:tail(stats,ctx.native.pop(k),out,side)
        buf=io.BytesIO()
        np.savez(buf,side_json=np.frombuffer(b.canonical_json(side).encode(),dtype=np.uint8),**out)
        rel='w/'+b.shard_key(ids[k])+'.npz'
        need(rel=='w/'+sha(ids[k].encode())[:24]+'.npz')
        pin=put(folder/rel,buf.getvalue())
        journal.append(enc(dict(window_id=ids[k],file=rel,sha256=pin,n_actions=side['n_actions'])))
        count+=side['n_actions']
        if k==0 or (k+1)%500==0:print('COMMITTED',k+1,count,time.time_ns(),flush=True)
    h.high(b.torch);check()
    need(count==148468 and not ctx.native and stats['all']['n']==32)
    put(folder/'LEDGER.jsonl',b''.join(journal))
    put(stage/'TAIL.json',enc(stats))
    put(stage/'PRODUCED',enc(dict(windows=W,actions=count,host=rh)))

def verify(s,role,stage,inputs,check,grant):
    check()
    need(os.environ['CUDA_VISIBLE_DEVICES']=='')
    if s=='06':import construct06 as prod
    else:
        sys.path.insert(1,str(R07 if s=='07' else R08))
        prod=importlib.import_module('production_s'+s)
    d=stage/'ledger'
    result=prod.b.entry.readback(d)
    need(result['labels_read'] is False and len(result['windows'])==W and sum(x['actions'] for x in result['windows'])==148468)
    put(d/'READBACK.json',enc(result))
    cert=role=='certificate'
    ref=MAIN[s][cert]/'HEADER.json'
    need(V.sha_file(ref)==json.loads((stage/'HOST_CHECK_RECEIPT.json').read_bytes())['pins']['HEADER.json'])
    fields=HERE/'FORMAL_SHARD_FIELDS.json'
    if cert:z=Q.verify_twin(V,inputs,d,S.FORMAL/'ledger',s,ref,fields)
    else:z=V.verify(inputs,d,s,ref,fields)
    need(z['totals']==dict(windows=W,windows_without_context_object=0,actions=148468,actions_equal_to_the_native_input=W))
    check()

if __name__=='__main__':
    s,role,phase,pin=sys.argv[1:]
    need(role=='certificate')
    ticket=S.authenticate(s,pin)
    stage=S.dest(s)/role
    def check():S.guard(s,ticket)
    start=json.loads((stage/'START').read_bytes())
    need(start['parent']==os.getppid() and start['grant']==pin and start['role']==role and start['seed']==s)
    need(not (stage/'CLOSED').exists() and not (stage/(phase+'.exit')).exists())
    need((stage/'produce.exit').exists()==(phase=='verify'))
    inputs=R06/'inputs_full_s06_20261209' if s=='06' else R07/'full_inputs'
    {'produce':produce,'verify':verify}[phase](s,role,stage,inputs,check,ticket)
