"""Only new wiring, using an invented flat store. No production decoder or administrative capability."""
import ast, csv, hashlib, io, json, sys, types
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
R=D/'records'
pins={"origin_ready.py":"a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c","projection_ready.py":"fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49","reader_ready.py":"504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571","launch_ready.py":"391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e","cg_single.py":"7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6","inspect_241.sh":"8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b"}
def enc(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
def h(b):return hashlib.sha256(b).hexdigest()
def fake(s):return h(('FICTION/'+str(s)).encode())
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
def code(n):
    f=(D.parent/'step_o' if n=='cg_single.py' else D)/n
    data=f.read_bytes()
    eq('source '+n,h(data),pins[n])
    return data
def mod(name):
    module=types.ModuleType(name)
    sys.modules[name]=module
    module.__file__=str(D/(name+'.py'))
    exec(compile(code(name+'.py'),name+'.py','exec'),vars(module))
    return module
def csvb(records):
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=list(records[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    return buf.getvalue().encode()
def npb(arr):
    buf=io.BytesIO()
    np.save(buf,arr,allow_pickle=False)
    return buf.getvalue()

keyframes=list(range(1,11))
store_bytes=b'imaginary bytes only. No actual format or source.'*13
disk=R/'imaginary.bin'
def fixture(seed,fault):
    ev=[]
    wi=[]
    idx=[]
    ledger=[]
    cache=[]
    fold=[]
    ordered=[]
    native={}
    sY=hashlib.sha256()
    ds=['day%02d'%i for i in keyframes]
    rank={v:j for j,(_,v) in enumerate(sorted((h(('selector-fold-v1|'+v).encode()),v) for v in ds))}
    context_array=np.zeros((9*31,43),dtype=np.float64)
    for k,d in enumerate(ds):
        nm='window%02d'%k
        rec='r%02d'%k
        f=rank[d]%5
        count=22 if not k else 33
        L=max(count-31,0)
        fold.append(dict(vehicle_day=d,city_stratum='A',rank_in_stratum=rank[d],fold=f,
                         sha256=h(('selector-fold-v1|'+d).encode())))
        ev.append(dict(window_id=nm,vehicle_day=d,recording_id=rec,city_stratum='A',fold=f,N_w=count,
                       L_w=L,replaceable=int(L>0),widx=k-1,ego_speed_t0_mps=2.))
        ids=['z','a'] if L else []
        slots=['ego']+['s%d'%j if j<=count else None for j in range(1,32)]
        meta=dict(window_id=nm,vehicle_day=d,slot_ids=slots,candidate_ids=ids,
                  key=dict(recording_id=rec,anchor=k))
        cache.append(meta)
        act=[dict(kind='S0',slot=0,candidate=-1)]+[dict(kind='D',slot=j,candidate=-1) for j in range(1,min(count,31)+1)]
        ctx=np.zeros(18)
        if L:
            ctx[0]=k
            ctx[-1]=k+2
            context_array[(k-1)*31,19:37]=ctx
            wi.append(dict(window_id=nm,widx=k-1,row_offset=len(idx),n_rows=31*L,cand_offset=(k-1)*L))
            for slot in range(1,32):
                for j in range(L):
                    idx.append([k-1,slot,j])
                    act.append(dict(kind='R',slot=slot,candidate=j))
        ledger.append(dict(meta,actions=act))
        ords=[] if not L else ['000000000000:"z"','000000000001:"a"']
        ordered.append([nm,d,'A',rec,f,2.,count,ords])
        probs=np.array([.25,.25,.2,.15,.1,.05])
        modes=np.full((6,30,2),float(k+seed%4))
        native[nm]=(modes,probs,0)
        sY.update(enc([nm,0]))
        for z in (ctx,modes,probs):
            sY.update(z.astype('<f8').tobytes())
    docs={'eval_windows.csv':csvb(ev),'windows_index.csv':csvb(wi),'index_oi.npy':npb(np.array(idx)),
          'hcv_m_o.npy':npb(np.zeros((9,31))),'hcv_m_i.npy':npb(np.zeros(18)),
          'x_o.npy':npb(context_array),'columns_v1_0.csv':b'mock\n',
          'folds':csvb(fold),'groups':enc([r['window_id'] for r in ev]),
          'cache_index':enc(dict(bindings={'h5_sha256':h(store_bytes)},windows=cache))}
    mem={name:h(docs[name]) for name in O.FILES}
    docs['manifest']=enc({k:dict(sha256=v) for k,v in mem.items()})
    model=dict(checkpoint_sha256=fake(seed),epoch=150,model='Wayformer',precision='float32/highest',deterministic=True)
    docs['ledger_header']=enc(dict(packing='formal',batch_size=16,cache_sha256=h(docs['cache_index']),model=model))
    docs['ledger_index']=enc(dict(seed=seed,windows=ledger))
    common=dict(features=h(docs['manifest']),folds=h(docs['folds']),eval_list=h(docs['eval_windows.csv']),
                cache_index=h(docs['cache_index']),dev_store=h(store_bytes),group_map=h(docs['groups']))
    sysperm=dict(ledger_header=h(docs['ledger_header']),ledger_index=h(docs['ledger_index']),checkpoint=fake(seed))
    counts=[]
    for j in range(5):
        counts.append([2,2,2,sum(int(x['replaceable']) for x in ev if x['fold']==j)])
    src=dict(shared=dict(common=common,members=mem,fold_counts=counts),system=sysperm,model=model,
             historical_index=fake('history'+str(seed)),batch=16)
    b=dict(arm=O.ARM,seed=seed,windows=10,days=10,profile='PC_SYNTHETIC',
           common=dict(common,scope=O.ORDER,registration=O.PLAN,program=O.ENGINE,columns=h(enc(E.COLUMNS)),
                       roster=h(enc(ordered)),runtime=fake('runtime')),
           system=dict(sysperm,projection=sY.hexdigest(),authorization=fake('a'+str(seed)),reservation=fake('r'+str(seed))))
    if fault=='ticket': b['system']['reservation']=src['historical_index']
    if fault=='feature': docs['hcv_m_i.npy']+=b'x'
    if fault=='separate': b['system']['ledger_index']=fake('wrong')
    if fault=='projection': b['system']['projection']=fake('other')
    if fault=='rank': ledger[1]['candidate_ids']=['a','z']
    if fault=='slots': ledger[1]['slot_ids'][1]='other'
    if fault=='pair': ledger[1]['actions'][-1]['candidate']=0
    if fault=='foldcount': counts[0][2]+=1
    qb=enc(b)
    return src,qb,Port(seed,fault,docs,ledger,native)

class Port:
    def __init__(self,s,f,docs,windows,native):
        self.seed=s
        self.fault=f
        self.docs=docs
        self.windows=windows
        self.native=native
        self.events=[]
        self.s0n=self.store_n=self.gets=self.closes=self.writes=0
        self.observed=None
        self.fd=None
        self.opened_docs=[]
        self.views_closed=0
    def confirm(self,phase,message):
        env=json.loads(message)
        self.events.append(phase)
        return (env['seed']==self.seed and env['profile']=='PC_SYNTHETIC'
                and env['prior']==[x for x in O.SEEDS if x<self.seed] and not
                (self.fault=='withdrawn' and phase=='RESERVED_BEFORE_DEV'))
    def document(self,name):
        if name in self.opened_docs:raise AssertionError('repeat document')
        self.opened_docs.append(name)
        return self.docs[name]
    def cache(self,raw):return json.loads(raw)
    def open_s0(self,header,index):
        if json.loads(index)['seed']!=self.seed:raise AssertionError('index')
        return self
    def read_s0(self,row):
        self.s0n+=1
        w=row['window_id']
        t,p,k=self.native[w]
        if self.fault=='full':t=np.stack([t,t])
        return w,fake(w),t,p,k
    def verified(self,row,seal):return seal==fake(row['window_id']) and self.fault!='shard'
    def finish(self,keys):return self.s0n==len(keys)==10 and self.fault!='s0end'
    def close(self):
        if self.fd is None:
            self.views_closed+=1
            return True
        self.closes+=1
        return False if self.fault=='close' else None
    def acquire_dev(self):
        self.store_n+=1
        self.fd=(R/'altered.bin' if self.fault=='store' else disk).open('rb')
        return self.fd
    def same_store(self,file,generation):
        return self.fd is file and not(self.fault=='switch' and self.gets==10)
    def confirm_group_keys(self,groups,keys):
        return tuple(json.loads(groups))==keys and self.fault!='mapping'
    def open_reader(self,f,groups,keys):
        if f.tell()!=0: raise AssertionError('rewind')
        self.keys=keys
        return self
    def same_reader(self,owner,f,generation):
        return owner is self and f is self.fd and self.fault!='source'
    def get(self,key):
        if key!=self.keys[self.gets]:raise AssertionError('order')
        self.gets+=1
        y=np.full((60,4),np.nan)
        y[:30,:2]=self.gets
        m=np.zeros(60)
        m[:30]=1
        return y,m
    def confirm_key(self,owner,key,n):
        return owner is self and key==self.keys[n-1] and self.fault!='ack'
    def confirm_closed(self,owner,keys,n,full):
        return owner is self and n==self.gets and self.closes==1 and (not full or self.fault!='closeproof')
    def close_receipt(self,seed,binding_sha256,opens,hashes,attempts,lookups):
        self.observed=(seed,opens,hashes,attempts,lookups)
        return self.fault!='receipt' and self.fd.closed and self.closes==1
    def write(self,b):
        self.writes+=1
        if self.observed!=(self.seed,1,1,10,10) or not self.fd.closed: raise AssertionError('early commit')
        return b

def exercise(seed,fault,cohort):
    origin,b,p=fixture(seed,fault)
    state='OK'
    prepared=None
    try:
        prepared=L._prepare(engine=E,seed=seed,expected_sha256=h(b),binding_bytes=b,src=origin,port=p,profile='PC_SYNTHETIC')
        if fault is None:
            eq('rank preserved',prepared.rows[1].candidates,('000000000000:"z"','000000000001:"a"'))
            eq('no R',(len(prepared.rows[0].replacements),prepared.rows[0].context),(0,(0.,)*18))
            eq('first and last context',prepared.rows[1].context[::17],(1.,3.))
        result=L.run_one(cohort=cohort,prepared=prepared,put_and_readback=p.write)
        eq('return to same supervisor',(result['seed'],result['binding_sha256'],result['windows']),(seed,h(b),10))
    except O.Stop as exc:
        state=str(exc)
    except E.Invalid as exc:
        state='engine '+str(exc)
    if p.fd is not None:
        eq('closed '+str(fault),p.fd.closed,True)
    return state,p

def main():
    global O,E,L
    me,plan=sys.argv[1:]
    eq('script before',h(Path(__file__).read_bytes()),me)
    eq('plan before',h((D/'PLAN_JOIN.tsv').read_bytes()),plan)
    O=mod('origin_ready')
    E=mod('cg_single')
    mod('projection_ready')
    mod('reader_ready')
    L=mod('launch_ready')
    # Dry request metadata from two ordinary code/administrative files. No path in either file is followed.
    raw=(D.parents[8]/'wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py').read_bytes()
    rev=(D.parents[8]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv').read_bytes()
    for seed in O.SEEDS:
        inert=L.candidate(seed,original_code=raw,review_bytes=rev)
        eq('request only '+str(seed),(inert['purpose'],inert['seed'],inert['windows'],inert['whole_store_passes'],
             inert['prerequisites']),('REQUEST_ONLY',seed,2915,1,[x for x in O.SEEDS if x<seed]))
        eq('no authority',all(inert[k] is None for k in ('issue','authorization','reservation','binding_sha256','site_release')),True)
    for kw,code_ in ((dict(original_code=raw+b'x',review_bytes=rev),'source identity'),
                     (dict(original_code=raw,review_bytes=rev+b'x'),'index identity')):
        reason='not rejected'
        try:L.candidate(O.SEEDS[0],**kw)
        except O.Stop as exc:reason=str(exc)
        eq('one byte mismatch',reason,code_)
    command=code('inspect_241.sh')
    eq('LF and query',(b'\r' not in command,command.splitlines()[2].startswith(b'nvidia-smi --query-gpu=')),(True,True))
    shell=command.splitlines()
    eq('observation only',shell[-1],b'PY')
    ast.parse(b'\n'.join(shell[4:-1]))
    print('Observed syntax of Python body only. No shell, real ticket or station executed.')
    for f,buf in ((disk,store_bytes),(R/'altered.bin',store_bytes+b'!')):
        with f.open('xb') as stream:stream.write(buf)
    def batch():return E.Cohort(profile='PC_SYNTHETIC',program=O.ENGINE,runtime=fake('runtime'))
    h1=batch()
    for s in O.SEEDS:
        outcome,p=exercise(s,None,h1)
        eq('joined '+str(s),outcome,'OK')
        eq('views and fit '+str(s),(p.s0n,p.views_closed,p.store_n,p.gets,p.closes,p.writes),(10,1,1,10,1,1))
        eq('per seed pass and calls',p.observed,(s,1,1,10,10))
        eq('phase sequence',p.events,['RESERVED_BEFORE_INPUTS','PROJECTION_VERIFIED','START','RESERVED_BEFORE_DEV','OPEN_ONCE']+
              ['FETCH']*10+['CLOSED','BEFORE_PRIVATE_WRITE','RETURN'])
    eq('join census',h1.census(),dict(attempted_reads={s:10 for s in O.SEEDS},total=30,unique=10,
        completed=list(O.SEEDS),blocked=False))
    cases=[
        ('ticket','old issue',0,0),('feature','digest hcv_m_i.npy',0,0),('separate','origin pins',0,0),
        ('projection','engine projection',0,0),('rank','cache link',0,0),('slots','cache link',0,0),
        ('pair','menu order',0,0),('foldcount','registered counts',0,0),('full','s0 shape or mode',0,0),
        ('shard','s0 proof',0,0),('s0end','s0 coverage',0,0),('withdrawn','administrative RESERVED_BEFORE_DEV',0,0),
        ('store','store identity',1,0),('mapping','group order',1,0),('source','reader generation',1,0),
        ('ack','read acknowledgement',1,1),('close','reader close',1,10),('closeproof','close proof',1,10),
        ('switch','generation changed',1,10),('receipt','coverage receipt',1,10)]
    for flag,msg,n,a in cases:
        result,p=exercise(O.SEEDS[0],flag,batch())
        eq(flag,(result,p.store_n,p.gets,p.writes),(msg,n,a,0))
    eq('script after',h(Path(__file__).read_bytes()),me)
    eq('plan after',h((D/'PLAN_JOIN.tsv').read_bytes()),plan)
    for name in pins:code(name)
    print('PASS NEW JOINS ONLY, 3 invented systems, 20 single-fault joins plus 2 ordinary identity refusals.')
if __name__=='__main__':
    main()
