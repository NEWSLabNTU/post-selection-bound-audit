"""Artificial native CL787 wire and instrumented selection-only handles. No station, data or fit."""
import csv,hashlib,io,json,sys,types
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
R=D/'records'
pins={"origin_ready":"a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c","projection_ready":"fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49","reader_ready":"504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571","launch_ready":"391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e","cg_single":"7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6","native_s0":"a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094","holder_o":"cac6de2e5ac56bf08930ea42da10a857531d33332e2f53b3ced2825de74888b2"}
def h(b):return hashlib.sha256(b).hexdigest()
def fake(i):return h(('INVENTED.'+str(i)).encode())
def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(name)
def code(name):
    place=D.parent.parent/'step_o' if name=='cg_single' else (D if name in ('native_s0','holder_o') else D.parent)
    p=place/(name+'.py')
    data=p.read_bytes()
    eq('pin '+name,h(data),pins[name])
    return p,data
def install(name):
    p,body=code(name)
    m=types.ModuleType(name)
    m.__file__=str(p)
    sys.modules[name]=m
    exec(compile(body,str(p),'exec'),vars(m))
    return m
def byte(x):
    return (json.dumps(x,allow_nan=False,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def nb(a):
    m=io.BytesIO()
    np.save(m,a,allow_pickle=False)
    return m.getvalue()
def cb(rows):
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode()
seed=20261006
carrier=b'Synthetic raw byte counter. No development schema.\n'*9
file=R/'invented.dat'
expected_fields=(('center_gt_trajs',0,30,0,2),('center_gt_trajs_mask',0,30))
class Keeper:
    def __init__(self,fault):
        self.fault=fault
        self.g=fake('generation')
        self.used=[]
        self.attested=None
        self.shards={}
        self.targets={}
        h5=h(carrier)
        day=sorted(['fiction.day.'+str(j) for j in range(5)],
                   key=lambda a:h(('selector-fold-v1|'+a).encode()))
        folds=[dict(vehicle_day=d,rank_in_stratum=i,city_stratum='city',fold=i,
                sha256=h(('selector-fold-v1|'+d).encode())) for i,d in enumerate(day)]
        keys=[dict(recording_id='rec.'+str(i),anchor_us=111*i,center_id='fiction') for i in range(5)]
        by={h(byte(k)[:-1]):k for k in keys}
        self.keys=tuple(sorted(by))
        cached=[]
        indexed=[]
        ev=[]
        wi=[]
        idx=[]
        data=np.zeros((4*31,43),np.float32)
        for j,k in enumerate(self.keys):
            d=day[j]
            occ=1 if j==0 else 31
            slots=['ego']+['o%d'%i for i in range(1,occ+1)]+[None]*(31-occ)
            candidates=[] if j==0 else ['a','c','z','zz']
            actions=[dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)]
            actions.extend(dict(kind='D',slot=i,candidate=-1,object_id=slots[i],candidate_id=None)
                           for i in range(1,occ+1))
            meta=dict(window_id=k,key=by[k],vehicle_day=d,slot_ids=slots,candidate_ids=candidates)
            cached.append(dict(meta,shard_sha256=fake('cache'+k),history_sha256=fake('history'+k),coverage='fiction'))
            ev.append(dict(window_id=k,vehicle_day=d,recording_id=by[k]['recording_id'],city_stratum='city',
                        widx=j-1,N_w=occ+len(candidates),L_w=len(candidates),fold=j,replaceable=int(j>0),
                        ego_speed_t0_mps=j+.25))
            if candidates:
                wi.append(dict(window_id=k,widx=j-1,n_rows=124,row_offset=len(idx),cand_offset=(j-1)*4))
                data[(j-1)*31:j*31,19:37]=np.arange(18)+j
                for o in range(1,32):
                    for i,c in enumerate(candidates):
                        actions.append(dict(kind='R',slot=o,candidate=i,object_id=slots[o],candidate_id=c))
                        idx.append([j-1,o,i])
            count=len(actions)
            order='F' if j%2 else 'C'
            t=np.full((count,6,60,5),np.nan,dtype='<f4',order=order)
            p=np.full((count,6),np.nan,dtype='<f4',order=order)
            tops=np.full(count,19,dtype='<i2')
            t[0,:,:30,:2]=j+np.arange(360,dtype=np.float32).reshape(6,30,2)
            p[0]=[.25,.25,.125,.125,.125,.125]
            tops[0]=0
            self.targets[k]=(t[0,:,:30,:2].copy(),p[0].copy())
            if fault=='tie' and j==0:tops[0]=1
            wire=io.BytesIO()
            np.savez(wire,trajectory=t,probability=p,top1=tops)
            self.shards[k]=wire.getvalue()
            indexed.append(dict(meta,actions=actions,input_sha256=[fake(i) for i in range(count)],
                          batches=[[0,2]] if j==0 else [[0,128],[128,156]],shard_sha256=h(self.shards[k])))
        if fault=='actions':indexed[0]['actions'][0]['slot']=0
        if fault=='batch':indexed[-1]['batches'][1][0]=127
        if fault=='id':cached[0]['key']=keys[int(by[self.keys[1]]['recording_id'].split('.')[1])]
        if fault=='digest':self.shards[self.keys[0]]+=b'!'
        cache=byte(dict(schema='cl787-history-v1',K=31,slots=32,windows=cached,bindings=dict(
              h5_sha256=h5,window_manifest_sha256=fake(21),projection_sha256=fake(22),source_sha256=fake(23))))
        model=dict(model='Wayformer',epoch=150,deterministic=True,precision='float32/highest',checkpoint_sha256=fake(9))
        head=byte(dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,slots=32,K=31,store='full',
                       model=model,code_sha256=fake(112),cache_sha256=h(cache)))
        listing=byte(dict(windows=indexed,header_sha256=h(head)))
        self.docs={'eval_windows.csv':cb(ev),'windows_index.csv':cb(wi),'index_oi.npy':nb(np.array(idx)),
               'x_o.npy':nb(data),'hcv_m_o.npy':nb(np.ones((4,31))),'hcv_m_i.npy':nb(np.zeros(16)),
               'columns_v1_0.csv':b'invented\n','cache_index':cache,'ledger_header':head,
               'ledger_index':listing,'folds':cb(folds)}
        self.group_raw=b'opaque test token; no group schema'
        members={k:h(self.docs[k]) for k in O.FILES}
        self.docs['manifest']=byte({k:dict(sha256=v) for k,v in members.items()})
        self.src=dict(shared=dict(members=members,fold_counts=[[1,1,1,int(j!=0)] for j in range(5)],
             common=dict(features=h(self.docs['manifest']),folds=h(self.docs['folds']),dev_store=h5,
             group_map=h(self.group_raw),eval_list=h(self.docs['eval_windows.csv']),cache_index=h(cache))),
             batch=128,model=model,historical_index=fake(144),system=dict(ledger_header=h(head),
             ledger_index=h(listing),checkpoint=fake(9)))
    def reserve_public_inputs(self,s,b):
        assert not self.used and s==seed and len(b)==64
        return self.g
    def document(self,g,k):
        assert g==self.g and k not in self.used
        self.used.append(k)
        return self.docs[k]
    def shard(self,g,k,seal):
        assert g==self.g and k not in self.used
        self.used.append(k)
        return self.shards[k]
    def verified(self,g,k,seal):return g==self.g and seal==h(self.shards[k]) and self.fault!='shard'
    def attest(self,g,s,origin,pins,ordered):
        self.attested=(g,s,origin,pins,ordered)
        return g==self.g and ordered==h(byte(self.keys)) and self.fault!='attest'
    def projection(self,scope,origin,pins,ordered):
        return (scope['generation'],scope['seed'],origin,pins,ordered)==self.attested and self.fault!='prior'
    def confirm(self,phase,raw,g):
        self.phase=phase
        return g==self.g and json.loads(raw)['profile']=='PC_SYNTHETIC'
    def same_shard(self,g,k,sha):return g==self.g and sha==h(self.shards[k])
    def close_view(self,g,n,full):return g==self.g and full and n==5

class Field:
    is_virtual=False
    external=None
    def __init__(self,source,index):
        self.index=index
        self.source=source
        self.shape=(60,4) if index==0 else (60,)
        self.dtype=np.dtype('float32' if not index else 'bool')
    def __array__(self,*args):raise AssertionError('bulk array')
    def __getitem__(self,*args):raise AssertionError('bulk get')
    def read_direct(self,out,*,source_sel):
        index=self.index
        assert self.source.authority.phase=='FETCH'
        assert source_sel==((slice(0,30),slice(0,2)) if not index else slice(0,30))
        assert out.shape==((30,2) if not index else (30,))
        assert len(self.source.legs)==2*len(self.source.completed)+index
        self.source.legs.append(index)
        out.fill(True if index else 7.)
        if self.source.fault=='second' and index==1:return False

class Lease:
    def __init__(self,source):
        self.source=source
        self.closed=False
        self.fault=source.fault
    def resolve(self,ref,key):
        assert not self.closed and ref is self.source.handles[key]
        a,b=Field(self.source,0),Field(self.source,1)
        if self.fault=='virtual':b.is_virtual=True
        if self.fault=='external':a.external=['foreign']
        return a,b
    def close(self):
        assert not self.closed
        self.closed=True

class Origin:
    def __init__(self,authority):
        self.authority=authority
        self.fault=authority.fault
        self.handles={k:object() for k in authority.keys}
        self.attempts=[]
        self.completed=[]
        self.legs=[]
        self.activations=self.hashes=0
        self.stream=self.lease=None
        self.sealed=False
    def admit(self,scope,plan,fields):
        assert self.authority.phase=='RESERVED_BEFORE_DEV' and fields==expected_fields and plan==O.PLAN
        self.scope=scope
        return dict(split='train' if self.fault=='split' else 'dev',purpose='scoring',unlocked=True,
                    registration_sha256=O.PLAN)
    def admission(self,scope,gate,fields):return self.scope==scope and fields==expected_fields and not self.activations
    def acquire(self):
        assert not self.activations
        self.activations+=1
        self.stream=file.open('rb')
        return self.stream
    def same_store(self,stream,identity):return stream is self.stream and not stream.closed
    def whole_file(self,f,gen,n,sha):
        assert self.hashes==0 and n==len(carrier) and f is self.stream and sha==h(carrier)
        self.hashes+=1
        return self.fault!='whole'
    def groups(self):return self.authority.group_raw
    def resolve_groups(self,raw,keys):
        assert raw==self.authority.group_raw and keys==self.authority.keys
        return tuple((k,self.handles[k]) for k in (keys[::-1] if self.fault=='map' else keys))
    def mapping(self,raw,table,keys):
        return all(self.handles[k] is v for k,v in table) and self.fault!='proof'
    def open_limited(self,f,raw,table,fields):
        assert f is self.stream and f.tell()==0 and fields==expected_fields and not self.lease
        self.lease=Lease(self)
        return self.lease
    def same_reader(self,s,f,gen,fields):return s is self.lease and f is self.stream and fields==expected_fields
    def begin(self,n,k,fields):
        assert self.authority.keys[n-1]==k and fields==expected_fields and not self.sealed
        self.attempts.append(k)
        return self.fault!='begin'
    def same_pair(self,s,ref,key,a,b,fields):
        return s is self.lease and ref is self.handles[key] and fields==expected_fields and self.fault!='pair'
    def complete(self,n,k,fields):
        if self.fault=='finish':return False
        assert self.legs[-2:]==[0,1] and self.attempts[n-1]==k
        self.completed.append(k)
        return True
    def key(self,n,k):return self.completed[n-1]==k
    def closed(self,s,attempts,full):return s.closed and self.fault!='closed'
    def end(self,scope):
        self.sealed=self.stream.closed and self.lease.closed
        return self.sealed and scope==self.scope
    def journal(self,scope):
        assert self.sealed and scope==self.scope
        return dict(scope=self.scope,activations=self.activations,h5_checks=2 if self.fault=='recount' else self.hashes,
                    attempts=self.attempts,completed=self.completed[::-1] if self.fault=='order' else self.completed,
                    closed=self.fault!='open_receipt')

def probe(case):
    provider=Keeper(case)
    d=Origin(provider)
    cur=None
    try:
        snap=N._capture(seed,provider.src,provider)
        for key,(_,t,p,top) in snap.projected.items():
            truth,prob=provider.targets[key]
            assert np.array_equal(truth,t) and np.array_equal(prob,p) and top==0
            assert not t.flags.writeable and not p.flags.writeable and t.nbytes==1440 and p.nbytes==24
        pins=snap.pins
        b=dict(seed=seed,profile='PC_SYNTHETIC',arm=O.ARM,windows=5,days=5,
               common=dict(provider.src['shared']['common'],scope=O.ORDER,registration=O.PLAN,
                           runtime=fake(71),program=O.ENGINE,columns=pins['columns'],roster=pins['roster']),
               system=dict(provider.src['system'],authorization=fake(72),reservation=fake(73),
                           projection=pins['projection'] if case!='commit' else fake(74)))
        raw=byte(b)
        pin=h(raw)
        port=P.Port(snapshot=snap,src=provider.src,expected_sha256=pin,binding_bytes=raw,
                    authority=provider,dev=d,proof=d)
        item=L._prepare(engine=E,seed=seed,expected_sha256=pin,binding_bytes=raw,src=provider.src,
                        port=port,profile='PC_SYNTHETIC')
        cur=item.source
        assert not d.activations and len(item.rows)==5 and len(provider.used)==len(provider.docs)+5
        assert item.rows[0].context==(0.,)*18 and item.rows[2].context==tuple(np.arange(18)+2)
        assert item.rows[1].candidates==tuple(('%012d:"%s"'%(i,x)) for i,x in enumerate(('a','c','z','zz')))
        item.check('START')
        for row in item.rows:
            k,x,m=cur.fetch(row.key)
            assert k==row.key and x.shape==(30,2) and m.shape==(30,) and np.all(x==7) and np.all(m==1)
        cur.finish(len(item.rows))
        r=port.audit_source(seed,pin)
        if case=='replay':port.audit_source(seed,pin)
        assert r==dict(seed=seed,binding_sha256=pin,activations=1,h5_checks=1,fetches=5,unique=5,
                       keys_sha256=h(E.canonical(list(provider.keys))),closed=True)
        assert d.legs==[0,1]*5 and d.attempts==d.completed==list(provider.keys) and cur.hashes==1
        assert not hasattr(d.lease,'get') and d.lease.closed and d.stream.closed
        item.check('BEFORE_PRIVATE_WRITE')
        # Only a boundary-state exercise. Never call fit_one, a real sink or a supervisor.
        item.check('RETURN')
        return ('ok',d.activations,len(d.legs))
    except O.Stop as err:
        if cur is not None:cur.abort()
        return (str(err),d.activations,len(d.legs))
    finally:
        assert d.stream is None or d.stream.closed
        assert d.lease is None or d.lease.closed

def main(own,plan):
    global E,O,N,P,L
    f=Path(__file__)
    path=D/'PLAN_BOUNDARY.tsv'
    eq('self',h(f.read_bytes()),own)
    eq('plan',h(path.read_bytes()),plan)
    O=install('origin_ready')
    install('projection_ready')
    install('reader_ready')
    L=install('launch_ready')
    E=install('cg_single')
    N=install('native_s0')
    P=install('holder_o')
    eq('columns independently rebuilt',N.column_names(),E.COLUMNS)
    eq('storage separation',(P.ADMIN,P.PRIVATE),(P.ROOT+'/admin',P.ROOT+'/private'))
    with file.open('xb') as out:out.write(carrier)
    data=list(csv.DictReader(io.StringIO(path.read_text('utf-8')),delimiter='\t'))
    eq('cases',len(data),24)
    eq('positive 5 different ordered keys with two selections each',probe('ok'),('ok',1,10))
    for case in data:
        eq('case pinned '+case['property'],case['sha256'],own)
        want=(case['refuse'],int(case['activations']),int(case['legs']))
        eq(case['property'],probe(case['property']),want)
    for name in pins:code(name)
    eq('self.after',h(f.read_bytes()),own)
    eq('plan.after',h(path.read_bytes()),plan)
    print('PASS new interfaces. One synthetic admission, one identity pass, five keys, ten restricted selections. 24 rejection cases. No fits, seals, station or actual target access.')
if __name__=='__main__':main(*sys.argv[1:])
