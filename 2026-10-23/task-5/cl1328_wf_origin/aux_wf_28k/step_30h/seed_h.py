"""W06 verified reader. No first-read model, old mixed archive or second-batch reader."""
from access_h import *
import io, pickle
import numpy as np
import wire28k as w
import bridge28k as b
import noise28j as j
from origins_i import ROUTE as R
from frozen import p5_cpu as native
from frozen.cursor import ROOT as CONVERTED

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
    live=[];seen=set()
    for i,v in enumerate(stage):
        s,e=v['scenario_id'],str(v['sdc_id'])
        need(type(s) is str and s and s not in seen and type(v['superset_index']) is int and i==v['superset_index'])
        seen.add(s)
        if i in gone:need(gone[i]==s)
        else:live.append((i,s,e))
    need(len(live)==N)
    ix={s:i for i,s in enumerate(sorted((x[1] for x in live),key=str.encode))}
    return NS(ids=tuple(x[1] for x in live),store=tuple(ix[x[1]] for x in live),live=live)

def admission(a,seed):
    keys(a,'owner role checks gates mode first locators axis inputs seals build')
    need(a['role']==str(seed)[-2:] and a['owner']==OWNER and a['build']==native.BUILD)
    keys(a['gates'],'06 07 08')
    for v in a['gates'].values():
        keys(v,'pass receipt')
        need(type(v['pass']) is bool and pin(v['receipt']))
    need(a['gates'][a['role']]['pass'] is True,'gate')
    keys(a['checks'],'ordered eligibility construction independent freeze custody resources')
    need(all(pin(h) for h in a['checks'].values()) and pin(a['axis']) and pin(a['locators']))
    keys(a['seals'],'input_gates zero_gates '+' '.join(LABELS))
    need(all(pin(h) for h in a['seals'].values()))
    mode(a)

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
    ip=Path(a['inputs'])
    need(any(ip.is_relative_to(root(n)) for n in w.SEEDS))
    gate=Pack(ip,a['seals']['input_gates'])
    ig=gate.doc('HEADER.json')
    gr=[parse(line) for line in gate.take('WINDOWS.jsonl').splitlines()]
    def pack(name):
        return Pack(folder/'sets'/('s'+a['role']+'_'+name),a['seals'][name])
    zero=pack('zero_gates')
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
        sh=pack(k)
        run,identity=sh.doc('HEADER.json'),sh.doc('share/HEADER.json')
        need((run['set']['method'],run['set']['amplitude_index'])==r[:2])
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
    # Only an already authorized separate, metadata-only projection from the original keeper.
    # No lookup in RELEASE. Never derive the target map from actions or rescan the nine exclusions.
    data=read(HOME/'keeper'/'target-map.jsonl',a['locators'],private=True)
    paths=[];objects=set()
    axis=[]
    for i,line in enumerate(data.splitlines()):
        pos,sid,ego=roster.live[i]
        c=cells[roster.store[i]]
        ref=parse(line)
        keys(ref,'superset_index scenario_id sdc_id path sha256')
        need((ref['superset_index'],ref['scenario_id'],ref['sdc_id'])==(pos,sid,ego)
             and type(ref['superset_index']) is int and c.slots[0]==ego and pin(ref['sha256']))
        p=Path(ref['path'])
        need(str(p)==ref['path'] and p.parent.parent==CONVERTED and p.suffix=='.pkl')
        st=clean(p).lstat()
        need(stat.S_ISREG(st.st_mode) and st.st_size>0 and (st.st_dev,st.st_ino) not in objects)
        objects.add((st.st_dev,st.st_ino))
        paths.append((p,ref['sha256'],stamp(st)))
        axis.append([pos,sid,ego,c.frame.ordinal,c.frame.window_id])
    need(len(paths)==N and sha(wire(axis))==a['axis'],'axis')
    return NS(seed=seed,a=a,bound=bound,shares=shares,paths=paths,ledger=led)

def top(raw,n,full,identity=None,meta=None):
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
        need((p>=0).all() and np.allclose(p.astype(float).sum(1),1.,rtol=0.,atol=1.e-6)
             and np.array_equal(m,p.argmax(1)),'top1')
        # Own just XY30. A view would retain the full six-mode allocation.
        return np.array(t[np.arange(n),m,:30,:2],dtype=np.float32,order='C',copy=True)

def prepare(d):
    """Before first target: every selected prediction read once, authenticated and reduced to transient Top-1."""
    B=d.bound
    first=None
    if mode(d.a)=='FIRST':
        first=read(HOME/'keeper'/(d.a['role']+'.first.jsonl'),d.a['first'],private=True).splitlines()
        need(len(first)==N)
    out=[]
    for t,i in enumerate(B.layout.selected):
        c=B.layout.cache[i]
        f=B.formal['windows'][i]
        wid=c.frame.window_id
        if first is None:
            raw=read(d.ledger/(wid+'.npz'),f['shard_sha256'])
            base=top(raw,len(f['actions']),True)
            del raw
        else:
            sid,slots,outs,menu,vals=parse(first[t])
            b.clean('FIRST',(sid,slots,outs,tuple(map(tuple,menu)),vals),c,f,None,'W06')
            base=np.asarray(vals,dtype=np.float64)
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
            need(bits.shape in ((30,),(30,1)) and (bits==1).all())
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
    def J(a):
        return 1000.*np.linalg.norm(a.astype(np.float64)-y,axis=-1).mean(axis=-1)
    native_j=parts[0] if mode_=='FIRST' else J(parts[0])
    values=[native_j]+[J(x) if x is not None else np.empty(0) for x in parts[1:]]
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
