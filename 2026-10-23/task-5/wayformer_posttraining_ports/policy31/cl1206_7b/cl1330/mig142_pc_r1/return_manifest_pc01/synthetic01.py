"""Only PC surrogate buffers and pinned source. No GPU, runtime or offer."""
import ast, copy, hashlib, json, sys, traceback, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = '/tmp3/thsxw_wf/wf1206/'
Q = Path('wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split')
H = lambda b: hashlib.sha256(b).hexdigest()
checks = []

def compare(label,observed,expected):
    print(label,'observed',observed,'expected',expected,flush=True)
    if observed != expected:
        raise AssertionError(label)
    checks.append(label)

def pinned(p,sha):
    buf=p.read_bytes()
    compare('pinned source',H(buf),sha)
    return buf

def module(name,p,sha):
    mod = types.ModuleType(name)
    sys.modules[name] = mod
    exec(compile(pinned(p,sha),str(p),'exec'),mod.__dict__)
    return mod

def reject(label,fn):
    try: fn()
    except ValueError: compare(label,'reject','reject')
    else: compare(label,'accept','reject')

class Memory:
    def __init__(self,store,key=''):
        self.store,self.key=store,key
    def __truediv__(self,part):
        return Memory(self.store,(self.key+'/' if self.key else '')+part)
    def read_bytes(self):
        return self.store[self.key]
    def __str__(self):
        return ROOT+self.key

def run():
    s=module('split',Q/'split.py','7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3')
    rx=module('receive',Q/'pc22/receive.py','e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54')
    st=module('storage',Path('cl471_wayformer_training/cl787_stage_a/wfledger/storage.py'),
              '3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65')
    # Parse constants from the pinned original without importing forward142.
    f=pinned(HERE.parent/'joint_lf/forward142.py','e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88')
    nodes={x.targets[0].id:x.value for x in ast.parse(f).body if isinstance(x,ast.Assign)}
    locks=ast.literal_eval(nodes['LOCKS'])
    mig=next(ast.literal_eval(kw.value) for kw in nodes['PIN142'].keywords if kw.arg=='mig_uuid')
    m=module('manifest142',HERE/'manifest142.py','6ab8935090c813e8ffc2ae479abadfc51a5aff371a24b0a8d6296fb1ff4db92c')
    raw=lambda doc:st.canonical(doc)+b'\n'
    token=lambda label:H(label.encode())
    ref=lambda name,b:dict(path=ROOT+name,sha256=H(b))
    windows=[]
    for i in range(2):
        key=['虚构',i]
        windows.append(dict(key=key,window_id=H(st.canonical(key)),slot_ids=['ego']+[None]*31,
                            candidate_ids=[],vehicle_day=['例',i],shard_sha256=token('history'+str(i))))
    common=ref('common_windows.json',rx.encode([w['key'] for w in windows]))
    cache=dict(schema='cl787-history-v1',K=31,slots=32,windows=windows,
               bindings=dict(window_manifest_sha256=common['sha256'],projection_sha256=token('projection')))
    project=dict(cache_sha256=H(raw(cache)),windows=2,actions=2,common=common,
                 preflight=ref('inputs.json',b'pre'),comparison=dict(sha256=token('comparison')))
    pin=s.project_pin(project,cache)
    item,inv=token('item'),token('inventory')
    done={stage:token('synthetic:'+stage) for stage in s.PHASES[:6]}
    accepted={'project':s.handoff_link(item,inv,'project',done['project'],pin,
                                        s.cache_members(cache,project['cache_sha256']),[])}
    previous=None
    for seed in s.SEEDS:
        stage='s'+str(seed)
        base=stage+'/'
        payload={}
        model=dict(checkpoint_sha256=locks[seed][1],config_sha256=locks[seed][2],
                   source_sha256=ast.literal_eval(nodes['SOURCE']),epoch=150,model='Wayformer',
                   torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
        control=raw(dict(synthetic=seed))
        payload[stage+'.controls.json']=control
        header=dict(schema='cl787-ledger-v1',K=31,slots=32,store='full',packing='formal',batch_size=128,
                    control_protocol='04r5-r1',controls_sha256=H(control),control_record_utf8=control.decode(),
                    cache_sha256=project['cache_sha256'],model=model)
        payload[base+'HEADER.json']=raw(header)
        rows=[]
        for w in windows:
            key=base+w['window_id']
            data=('inert:'+key).encode()
            row=dict(w,actions=[dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)],
                     input_sha256=[H(data)],batches=[[0,1]],shard_sha256=H(data))
            payload[key+'.npz']=data
            payload[key+'.json']=raw(row)
            rows.append(row)
        ix=dict(header_sha256=H(raw(header)),windows=rows)
        complete=dict(ledger_sha256=H(raw(ix)),windows=2,actions=2)
        payload[base+'INDEX.json']=raw(ix)
        payload[base+'COMPLETE.json']=raw(complete)
        ram=Memory(payload)
        refs=rx.seed_refs(ram,seed)
        result=dict(seed=seed,gpu=mig,model=model,cache_sha256=project['cache_sha256'],
                    common=common,windows=2,actions=2,**refs)
        result['controls']['input_preflight']=project['preflight']
        args=dict(stage=stage,cache=cache,project=project,index=ix,header=header,complete=complete,
                  result=result,expected_model=model,mig_uuid=mig,project_pin=pin)
        before=raw(args)
        claim=m.manifest_sha256(**args)
        compare(stage+' unchanged',raw(args)==before and len(result)==11,True)
        _,members=rx.seed_evidence(ram,seed,cache,project['cache_sha256'])
        compare(stage+' exact members',members=={k:H(v) for k,v in payload.items()},True)
        compare(stage+' count',len(members),4+2*len(windows))
        compare(stage+' digest',claim,s.canonical_hash(members))
        earlier=s.PHASES[2:s.PHASES.index(stage)]
        full_prior=[accepted[k] for k in earlier]
        reference=s.handoff_link(item,inv,stage,done[stage],pin,members,full_prior)
        # Independently derived from administrative fields only. Ordered links are
        # authenticated by stage; a set of hashes or a valid prefix length is insufficient.
        def linked(digest,trail):
            if trail!=[(k,accepted[k]) for k in earlier]:
                raise ValueError('prior')
            v=s.canonical_hash(dict(item13=item,inventory=inv,stage=stage,origin=142,target=241,
                                    done=done[stage],project=pin,members=digest,prior=[h for _,h in trail]))
            if v!=reference: raise ValueError('link')
            return v
        trail=list(zip(earlier,full_prior))
        compare(stage+' full link',linked(claim,trail),reference)
        reject(stage+' index substituted',lambda:linked(complete['ledger_sha256'],trail))
        partial=dict(members)
        partial.pop(next(iter(partial)))
        reject(stage+' member removed',lambda:linked(s.canonical_hash(partial),trail))
        reject(stage+' switched seed',lambda:m.manifest_sha256(**dict(args,stage='s'+str(s.SEEDS[(s.SEEDS.index(seed)+1)%3]))))
        reject(stage+' missing predecessor',lambda:linked(claim,trail[:-1]))
        reject(stage+' shifted hash',lambda:linked(claim,[(earlier[0],reference)]+trail[1:]))
        for field in ('index','header','completion','controls'):
            wrong=copy.deepcopy(result)
            wrong[field]['path']=ROOT+'s00000000'
            reject(stage+' wrong '+field,lambda:m.manifest_sha256(**dict(args,result=wrong)))
        other=copy.deepcopy(ix)
        other['windows'].reverse()
        delta=dict(complete,ledger_sha256=H(raw(other)))
        altered=copy.deepcopy(result)
        altered['index']['sha256']=H(raw(other))
        altered['completion']['sha256']=H(raw(delta))
        reject(stage+' changed support order',lambda:m.manifest_sha256(**dict(args,index=other,complete=delta,result=altered)))
        if previous:
            reject(stage+' other seed claim',lambda:linked(previous,trail))
            reject(stage+' wrong order',lambda:linked(claim,trail[::-1]))
        previous=claim
        accepted[stage]=reference
    print('PC_MEMORY_ONLY',len(checks),'comparisons. No station, real object, message or offer.')

if __name__=='__main__':
    with (HERE/'records'/'synthetic01.txt').open('x',encoding='utf-8') as log:
        sys.stdout=log
        try: run()
        except BaseException:
            traceback.print_exc(file=log)
            raise
        finally: sys.stdout=sys.__stdout__
