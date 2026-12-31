"""W06 verified reader. No first-read model, old mixed archive or second-batch reader."""
from access_h import *
import io, pickle
import numpy as np
import wire28k as w
import bridge28k as b
import noise28j as j
from origins_i import ROUTE as R
from frozen import p5_cpu as native
from contract_h import validate, SEALS
from source_h import locate,RELEASE

LABELS=tuple('%s_a%d'%r[:2] for r in w.FIRST)
N=5858

def root(seed):
    need(type(seed) is int and seed in w.SEEDS)
    return (Path('/home/thsxw') if seed==20261008 else Path('/mnt/evo/thsxw/womd_eval'))/'wf_p7_cl1020'

def mode(a):
    q=a['mode']
    need(q in ('FIRST','LEDGER') and ((q=='LEDGER' and a['first'] is None)
        or (q=='FIRST' and pin(a['first']))),'mutually-exclusive')
    return q

class Pack:
    """Check the sealed list itself and each consumed original member on the same bytes."""
    def __init__(self,p,seal):
        self.p=clean(p)
        h=parse(read(p/'SEAL.json',seal))
        need(h['status']=='sealed' and type(h['listed_files']) is int)
        self.meta=h['files']
        k=self.meta['FILES.sha256']
        self.list={}
        for line in read(p/'FILES.sha256',k['sha256'],k['bytes']).decode().splitlines():
            digest,name=line.split('  ',1)
            need(pin(digest) and name not in self.list and '..' not in Path(name).parts
                 and not name.startswith('/'))
            self.list[name]=digest
        need(len(self.list)==h['listed_files'])
        self.used=set()
    def take(self,name,expected=None):
        need(name not in self.used)
        self.used.add(name)
        h=self.list[name]
        need(expected is None or h==expected)
        if name in self.meta:
            need(self.meta[name]['sha256']==h)
            return read(self.p/name,h,self.meta[name]['bytes'])
        return read(self.p/name,h)
    def doc(self,name):return parse(self.take(name))

def cohort():
    fixed,pins=R['fixed'],R['pins']
    def rows(k):return [parse(v) for v in read(Path(fixed[k]),pins[k]).splitlines()]
    stage,excluded=rows('stage'),rows('excluded')
    gone={r['superset_index']:r['scenario_id'] for r in excluded}
    need(len(stage)==5867 and len(gone)==len(excluded)==9)
    live=[];seen=set();all_rows=[]
    for i,v in enumerate(stage):
        s,e=v['scenario_id'],str(v['sdc_id'])
        need(type(s) is str and s and s not in seen and type(v['superset_index']) is int and i==v['superset_index'])
        seen.add(s)
        all_rows.append((i,s,e,i in gone))
        if i in gone:need(gone[i]==s)
        else:live.append((i,s,e))
    need(len(live)==N)
    ix={s:i for i,s in enumerate(sorted((x[1] for x in live),key=str.encode))}
    return NS(all_rows=tuple(all_rows),universe=frozenset(seen),ids=tuple(x[1] for x in live),store=tuple(ix[x[1]] for x in live),live=live)

def admission(a,seed):
    need(type(seed) is int and seed in w.SEEDS and LABELS==SEALS)
    need(validate(a,str(seed)[-2:],OWNER,native.BUILD)==RELEASE)
    need(mode(a)=='LEDGER','pseudo-needs-original')

def admit(seed,a):
    admission(a,seed)
    s=str(seed)
    # Fixed original F and cache only. Neither is a mixed score archive.
    def fixed(k,h):return parse(read(Path(R['fixed'][k]),h))
    f=fixed('F',R['pins']['F'])[s]
    led=Path(R['roots'][s])
    need(f['seed']==seed and f['batch']==128 and f['cache']==R['pins']['cache']
         and f['path']+'/ledger'==str(led))
    def ledger(k):
        leaf='ledger/'+k+'.json'
        loc=s[-2:]+'_'+k
        need(Path(R['fixed'][loc])==led/(k+'.json'))
        return fixed(loc,f['header'][leaf])
    lh=ledger('HEADER')
    need(w.wire(lh['model'])==w.wire(f['model']))
    formal=ledger('INDEX')
    roster=cohort()
    cache=fixed('cache',R['pins']['cache'])['windows']
    need(len(cache)==len(formal['windows'])==N)
    for c,x in zip(cache,formal['windows']):
        need(c['coverage']=='original' and all(c[k]==x[k] for k in
            ('window_id','key','slot_ids','candidate_ids','vehicle_day')))
    folder=root(seed)
    # Recover the actual gate locations and pins from the four independently sealed positive sets.
    def where(name):return folder/'sets'/('s'+a['role']+'_'+name)
    packs={};starts={};chain=None
    for route,k in zip(w.FIRST,LABELS):
        sh=Pack(where(k),a['seals'][k])
        start=sh.doc('START.json')
        p=start['params']
        need(p['segment']=='positive' and p['output']==str(sh.p) and
             (p['method'],p['amplitude_index'])==route[:2] and p['seed']==seed and p['windows']==N)
        need(p['ledger']==str(led.parent) and p['action_cache_index_sha256']==f['cache'] and
             p['checkpoint_sha256']==f['model']['checkpoint_sha256'] and
             p['config_sha256']==f['model']['config_sha256'] and p['zero_gates']==str(where('zero_gates')))
        refs=tuple(p[k] for k in ('input_gates','input_gates_seal_sha256','zero_gates_seal_sha256','ledger_seal_sha256'))
        need(all(pin(h) for h in refs[1:]) and (chain is None or refs==chain))
        chain=refs
        packs[k]=sh
        starts[k]=start['params_sha256']
    ip=Path(chain[0])
    need(str(ip)==chain[0] and '..' not in ip.parts and any(ip.is_relative_to(root(n)) for n in w.SEEDS))
    read(led.parent/'SEAL.json',chain[3])
    gate=Pack(ip,chain[1])
    ig=gate.doc('HEADER.json')
    gr=[parse(line) for line in gate.take('WINDOWS.jsonl').splitlines()]
    zero=Pack(where('zero_gates'),chain[2])
    zg=zero.doc('HEADER.json')
    zh=zero.take('WINDOWS.jsonl')
    lines=zh.splitlines()
    need(len(lines)==N and zg['R']['top1_changes']==0 and
         0<=zg['R']['max_abs_xy_m']<=.001,'zero-R')
    for i,line in enumerate(lines):
        z=parse(line)
        fx=formal['windows'][i]
        need(type(z['ordinal']) is int and z['ordinal']==i and z['window_id']==fx['window_id']
             and z['V_rows']==len(fx['actions']) and ('R' in z)==bool(fx['candidate_ids']),'zero-V')
    del zh,lines
    params={'input_gates':ig['params_sha256'],'zero_gates':zg['params_sha256']}
    shares={};headers=[];indices={};idx={}
    for r,k in zip(w.FIRST,LABELS):
        sh=packs[k]
        run,identity=sh.doc('HEADER.json'),sh.doc('share/HEADER.json')
        need((run['set']['method'],run['set']['amplitude_index'])==r[:2])
        need(run['params_sha256']==starts[k])
        params[r]=run['params_sha256']
        headers.append((run,identity))
        indices[r]=sh.doc('share/INDEX.json')
        idx[r]=sh.list['share/INDEX.json']
        shares[r]=sh
    m=f['model']
    pins=w.Pins(seed,m['checkpoint_sha256'],m['config_sha256'],m['source_sha256'],f['code'],
           f['cache'],f['header']['ledger/INDEX.json'],ig['code_sha256'],
           ig['windows_sha256'],N,params,idx)
    plan=w.Plan('W06',pins,w.Headers(lh,ig,zg,tuple(headers)),w.FIRST)
    bound=w.bind_indices(plan,formal,indices,gr,roster)
    cells=bound.layout.cache
    need(sum(c.k for c in cells)==148468 and sum(len(c.outs) for c in cells)==96660)
    # P7 input_gates witnesses cover 4 N1, 4 N1b and 2 N2 amplitudes.
    # Check the sealed coverage, not a new draw or a new U attestation.
    total=0
    for c,g in zip(cells,gr):
        k,L=c.k,len(c.outs)
        expected=4*k*L+4*k*k*L+2*(k+L)
        w.exact(g['counts'],dict(U_vectors=expected),'U-window')
        total+=expected
    w.exact(ig['counts'],dict(U_vectors=total),'U-total')
    paths,axis=locate(a['sources'],roster,bound)
    return NS(seed=seed,a=dict(a,axis=axis),bound=bound,shares=shares,paths=paths,ledger=led)

def _top1(p):
    return p.argmax(1)

def _xy30(t,p,m):
    need((p>=0).all() and np.allclose(p.astype(float).sum(1),1.,rtol=0.,atol=1.e-6)
         and np.array_equal(m,_top1(p)),'top1')
    return np.array(t[np.arange(len(m)),m,:30,:2],dtype=np.float32,order='C',copy=True)

def _J(a,y):
    return 1000.*np.linalg.norm(a.astype(np.float64)-y,axis=-1).mean(axis=-1)

def _scorable(mask):
    return mask.shape==(30,) and (mask==1).all()

def _score(keys,xy,y,mask):
    if not _scorable(mask):return None
    values=_J(xy,y)
    return values,j.score(keys,values)

def _construction(c):
    # CL807 constructed_score: native, first deletion, first two slot-1 swaps.
    menu=j.menu(c)
    keys=menu[:2]+menu[1+c.k:3+c.k]
    t=np.zeros((4,6,60,5),np.float32)
    t[:,:,:,0]=np.array([4,4,1,5],np.float32)[:,None,None]
    p=np.zeros((4,6),np.float32)
    p[:,0]=1.
    m=np.zeros(4,np.int16)
    y=np.zeros((30,2),np.float64)
    mask=np.ones(30,dtype=bool)
    values,s=_score(keys,_xy30(t,p,m),y,mask)
    need(s.native==4000. and s.gains==(0.,0.,3000.,-1000.),'constructed-gains')
    r=b.search_row(s,'N1',2,values[2:])
    need((r['P'],r['signed'],r['worst'])==(3000.,1000.,1000.),'constructed-search')
    t[:,:,30:,:]=321.
    xy=_xy30(t,p,m)
    need(_score(keys,xy,y,mask)[1]==s,'constructed-tail')
    mask[-1]=False
    need(_score(keys,xy,y,mask) is None,'constructed-mask')
    need(_top1(np.array([[0.,1.,1.,0.,0.,0.]],np.float32)).tolist()==[1],'constructed-tie')

def _pseudo(c,f,t,p,m,xy):
    keys=tuple(tuple(row[k] for k in w.Action) for row in f['actions'])
    menu=j.menu(c)
    need(j.same_keys(keys,menu) and sum(k[0]=='S0' for k in keys)==1,'pseudo-keys')
    y=t[0,m[0],:30,:2].astype(np.float64)
    mask=np.ones(30,dtype=bool)
    values,s=_score(menu,xy,y,mask)
    ref=b.losses(dict(zip(b.Fields,(t,p,m))),y,len(keys),True)
    need(np.array_equal(values,ref) and s.gains==tuple(ref[0]-ref),'pseudo-grid')
    need(s.native==0. and all(g<=0. for g in s.gains),'pseudo-sign')

def top(raw,n,full,identity=None,meta=None,*,original=None):
    fields=set(b.Fields)
    if identity is not None:fields.add('side_json')
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        need(len(z.files)==len(fields) and set(z.files)==fields)
        if identity is not None:
            side=z['side_json']
            need(side.dtype==np.uint8 and side.ndim==1 and
                 side.tobytes()==w.wire(dict(identity=identity,window=meta)))
        t,p,m=(z[k] for k in b.Fields)
        for v,dtype,shape in ((t,np.float32,(n,6,60,5) if full else (n,6,30,2)),
                              (p,np.float32,(n,6)),(m,np.int16,(n,))):
            need(v.dtype==dtype and v.shape==shape and np.isfinite(v).all(),'shape')
        xy=_xy30(t,p,m)
        if original is not None:_pseudo(*original,t,p,m,xy)
        return xy

def prepare(d):
    """Verify the original grid and the four positive routes before the first target."""
    B=d.bound
    need(mode(d.a)=='LEDGER' and len(B.layout.selected)==N,'pseudo-source')
    _construction(next(c for c in B.layout.cache if len(c.outs)>=2))
    out=[]
    for i in B.layout.selected:
        c=B.layout.cache[i]
        f=B.formal['windows'][i]
        wid=c.frame.window_id
        raw=read(d.ledger/(wid+'.npz'),f['shard_sha256'])
        base=top(raw,len(f['actions']),True,original=(c,f))
        del raw
        choices=[]
        for r in w.FIRST:
            sh=d.shares[r]
            if r[0]!='N2' and not c.outs:
                need(w.match_record(B,r,i,None)==0)
                choices.append(None)
                continue
            row=sh.doc('share/'+wid+'.json')
            n=w.match_record(B,r,i,row)
            raw=sh.take('share/'+wid+'.npz',row['sha256'])
            need(len(raw)==row['bytes'] and n>0)
            choices.append(top(raw,n,r[0]=='N2',B.shares[r]['identity'],row['meta']))
            del raw
        out.append((base,*choices))
    return out

def targets(d):
    # Exact original P5B transform. No training, annotations or first-read job.
    writer,ds=native.dataset()
    need(ds.starting_frame==0)
    def next_target():
        for i,(path,h,tag) in zip(d.bound.layout.selected,d.paths):
            record=d.bound.formal['windows'][i]
            key=record['key']
            sid,ego=key['recording_id'],key['center_id']
            need(stamp(path.lstat())==tag)
            scene=pickle.loads(read(path,h))
            need(scene['id']==sid and str(scene['metadata']['sdc_id'])==ego and
                 int(round(float(scene['metadata']['ts'][20])*1e6))==key['anchor_us'])
            bits=np.asarray(scene['tracks'][ego]['state']['valid'])[21:51]
            need(bits.shape in ((30,),(30,1)) and _scorable(bits.reshape(30)))
            writer.CURRENT['key']=sid
            sample,=ds.process(ds.preprocess(scene))
            need(str(sample['scenario_id'])==sid and str(sample['center_objects_id'])==ego)
            mask=np.asarray(sample['center_gt_trajs_mask'])
            need(mask.ndim==1 and np.array_equal(mask[:30],bits.reshape(30)))
            y=np.array(sample['center_gt_trajs'][:30,:2],dtype=np.float64,copy=True)
            need(y.shape==(30,2) and np.isfinite(y).all())
            del scene,sample,bits,mask
            yield i,y
            del y
    return next_target()

def one(c,mode_,parts,y):
    need(len(parts)==5 and y.shape==(30,2) and y.dtype==np.float64 and np.isfinite(y).all())
    need(mode_ in ('LEDGER','FIRST'))
    native_j=parts[0] if mode_=='FIRST' else _J(parts[0],y)
    values=[native_j]+[_J(x,y) if x is not None else np.empty(0) for x in parts[1:]]
    menu=j.menu(c)
    sizes=(len(menu),31*len(c.outs),31*len(c.outs),len(menu),len(menu))
    for a,n in zip(values,sizes):
        need(a.shape==(n,) and np.isfinite(a).all() and (a>=0).all())
    # The same physical keys apply to both N2 amplitudes. N1/N1b keys are q in 0..31L-1.
    return [c.frame.recording_id,c.frame.window_id,menu,*[v.tolist() for v in values]]

def score_once(d,prepared,stream,job):
    need(len(prepared)==len(d.bound.layout.selected)==N)
    digest=hashlib.sha256()
    f=job/'J.jsonl'
    with f.open('xb') as sink:
        for pos,i in enumerate(d.bound.layout.selected):
            k,y=next(stream)
            need(k==i)
            row=one(d.bound.layout.cache[i],d.a['mode'],prepared[pos],y)
            del y
            prepared[pos]=None
            key=d.bound.formal['windows'][i]['key']
            need(row[0]==key['recording_id'] and row[1]==sha(wire(key)))
            # Only original scene/action keys and ADEs, no independent roster or trajectory.
            line=wire([key,*row[2:]])+b'\n'
            digest.update(line)
            need(sink.write(line)==len(line))
        need(next(stream,None) is None)
        sink.flush()
        os.fsync(sink.fileno())
    sync(job)
    h=digest.hexdigest()
    read(f,h,private=True)
    return dict(grid=h,axis=d.a['axis'],gates=d.a['gates'],routes=w.FIRST,
                cache=R['pins']['cache'],windows=d.bound.plan.pins.windows,rows=N)
