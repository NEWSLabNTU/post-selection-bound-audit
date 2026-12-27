"""241 B4 input binding. No provider, reserve, scoring or source activation here."""
from pathlib import Path
import json,io,stat,os,hashlib,math,struct
from contextlib import contextmanager
from .transfer import private_root,source_identity,SEEDS,WEIGHTS,ACT,INDEX,SIZE,N,B1,B2,need,names,sha,pinned,roster
R9='f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1'
PRIMITIVES='dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb'
READER='520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e'
H=Path('/mnt/evo/thsxw/cl1137_reader_real_inputs')
NATIVE=H/'inputs/windows.jsonl'
CACHE=H/'inputs/indexes/cache/WINDOWS.jsonl'
FEATURES=H/'k31_a.jsonl'
CACHE_SHA='cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
FEATURES_SHA='74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'

def ident(x):
    return sha(json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode())
def existing(p):
    need(p.resolve(strict=True)==p)
    a=p.stat()
    need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and stat.S_IMODE(a.st_mode)==0o600 and a.st_uid==os.getuid())
    return (a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns)
def read(p,h):
    pinned(h);a=existing(p);b=p.read_bytes()
    need(sha(b)==h and a==existing(p));return b

class ScanView:
    """B4-only file interface. Supply the very same S0 bytes to an independent F0 calculation."""
    def __init__(self,path,menu):
        self.path=path;self.entries=iter(menu.items());self.offset=0;self.reference=hashlib.sha256()
    def stat(self):return self.path.stat()
    @contextmanager
    def open(self,mode):
        need(mode=='rb' and self.offset==0)
        with self.path.open(mode) as f:
            self.src=f
            yield self
            need(self.offset==N and next(self.entries,None) is None and f.read(1)==b'')
    def read(self,n):
        import numpy as np
        w,m=next(self.entries);need(n==m['actions']*2933 and n>0)
        b=self.src.read(n);need(len(b)==n)
        pos,top=struct.unpack_from('<IB',b)
        q=struct.unpack_from('<6d',b,2885)
        need(pos==self.offset and top==q.index(max(q)) and all(map(math.isfinite,q)))
        xy=np.array(struct.unpack_from('<360d',b,5)).reshape(6,30,2)
        c=math.cos(m['heading']);s=math.sin(m['heading'])
        local=(xy-np.asarray(m['origin']))@np.array(((c,-s),(s,c)))
        need(np.isfinite(local).all())
        self.reference.update(w.encode()+local.tobytes())
        if m['outside']:
            size=len(m['outside'])
            base=np.asarray([*m['context'],(len(m['slots'])-1+size)/100,size/100,m['speed']])
            tip=local[:,-1,:]
            geom=np.concatenate((local[top,9],local[top,19],local[top,29],np.std(tip,axis=0)))
            weight=np.exp(np.asarray(q)-max(q));weight/=weight.sum()
            gap=weight[top]-sorted(weight)[-2]
            small=np.concatenate((base,geom));large=np.concatenate((base,weight,[gap],geom))
            need(small.shape==(29,) and large.shape==(36,) and np.isfinite(large).all())
            self.reference.update(small.tobytes());self.reference.update(large.tobytes())
        self.offset+=m['actions']
        return b

class LockedStream:
    def __init__(self,stream,identity,grant):
        self.stream=stream;self.identity=identity;self.grant=grant;self.scanned=False
        self.name=stream.name;self.seed=stream.seed;self.path=stream.path;self.checkpoint=stream.checkpoint
    def scan(self,menu,full,expected):
        need(not self.scanned and full is True and expected==self.grant['payload'])
        self.scanned=True
        need(existing(self.path)==self.identity)
        rows,count,h=self.stream.scan(menu,True,expected)
        need(existing(self.path)==self.identity and (rows,count)==(N,3247))
        if 'S0_F0_sha' in self.grant:need(h==self.grant['S0_F0_sha'])
        self.summary=(rows,count,h)
        return self.summary
    def window(self,m):
        need(self.scanned and hasattr(self,'summary') and existing(self.path)==self.identity)
        a=self.stream.window(m)
        need(len(a)==m['actions'] and existing(self.path)==self.identity)
        return a

class DenseBinding:
    def __init__(self,authority,adapter):
        need(sha(Path(adapter.__file__).read_bytes())==R9 and sha(Path(adapter.r.__file__).read_bytes())==PRIMITIVES)
        self.cap=authority;self.r9=adapter;self.used=set();self.tables=set()
    def verified_stream(self,s,g,rows):
        need(s in SEEDS and s not in self.used and g['seed']==s)
        self.used.add(s)
        p=private_root(g['root']);f,ix,m=names(s)
        need(g['file']==str(p/f) and g['manifest']==m and g['checkpoint']==WEIGHTS[s])
        need(self.cap.confirm_accepted_intake(s,g) is True)
        meta=json.loads(read(p/m,g['manifest_sha']))
        need((meta['model'],meta['seed'],meta['file'])==('densetnt',s,f))
        need(meta['index_sha256']==g['index_sha'] and meta['stream_sha256']==g['payload'])
        need(meta['footer_sha256']==g['footer_sha'] and meta['source']==g['source_anchor'])
        from .anchors22 import validate_family, verify_anchor
        pin=self.cap.p['B1_closes']
        validate_family(meta['source']['lineage'],pin)
        verify_anchor(meta['source'],s,pin)
        need((meta['bytes'],meta['rows'],meta['windows'],meta['row_bytes'])==(SIZE,N,5858,2933))
        a=existing(p/f);need(a[2]==SIZE and list(a)==g['stat'])
        wins=[];pos=0
        index=read(p/ix,g['index_sha']).splitlines()
        for row,b,part in zip(rows,index,g['parts'],strict=True):
            z=json.loads(b);w=row['window_id'];n=row['actions']
            need((z['window_id'],z['start'],z['rows'])==(w,pos,n))
            need(part==[pos,n,z['physical_sha256'],z['bytes_sha256'],z['full_sha256']])
            menu=dict(id=w,slots=row['roster'],outside=row['outside'])
            need(self.r9.key_hash(menu,s,'DenseTNT',WEIGHTS[s],pos)==z['key_sha256'])
            wins.append((w,pos,n,z['key_sha256'],z['bytes_sha256']));pos+=n
        need(len(wins)==5858 and pos==N)
        return LockedStream(self.r9.Stream('DenseTNT',s,p/f,WEIGHTS[s],wins),a,g)
    def preflight(self,cfg):
        need(cfg['model']=='DenseTNT' and cfg['roster']==INDEX)
        need((cfg['cache_sha'],cfg['features_sha'])==(CACHE_SHA,FEATURES_SHA))
        for k,p in zip(('native','cache','features'),(NATIVE,CACHE,FEATURES),strict=True):
            need(cfg[k]==str(p) and p.resolve(strict=True)==p)
        return True
    def inputs(self,cfg):
        self.preflight(cfg)
        need(self.r9.r.digest(CACHE)==cfg['cache_sha'] and self.r9.r.digest(FEATURES)==cfg['features_sha'])
        rows=roster(NATIVE.read_bytes())
        return rows
    def admit_reader(self,cfg,adapter):
        need(self.r9 is adapter and cfg['scope'] in ('E9','T1') and not cfg.get('review_only',False))
        need(self.cap.verify_consumer_before_inputs(ident(cfg),cfg['scope'],INDEX,SEEDS) is True)
        return self.preflight(cfg)
    def prepare_b4(self,basis):
        """Future one-use B4 scan only. Never read old S0 identities as new results."""
        grants=self.cap.claim_unlabelled_b4_once(basis)
        rows=self.inputs(basis)
        menu,ordered=self.r9.roster(NATIVE,CACHE,FEATURES,real=True)
        need(list(menu)==[r['window_id'] for r in rows])
        order=ident([[m['id'],m['index_number'],m['lexical']] for m in ordered])
        folds=ident([[m['id'],m['fold']] for m in ordered])
        need(order==basis['order_sha'] and folds==basis['folds'])
        ledgers={}
        for s in SEEDS:
            g=grants[str(s)];db=self.verified_stream(s,g,rows)
            view=ScanView(db.path,menu)
            db.stream.path=view
            _,_,h=db.scan(menu,True,g['payload'])
            need(h==view.reference.hexdigest())
            need(self.cap.independent_unlabelled_match(s,g,h,order,folds) is True)
            rb=self.cap.accept_b4_once(s,g,h,order,folds)
            pinned(rb)
            entry={k:g[k] for k in ('payload','file','manifest','manifest_sha','checkpoint','index_sha','footer_sha')}
            entry.update(readback_sha=rb,S0_F0_sha=h,accepted=ident(['DenseTNT',s,g['payload'],WEIGHTS[s],rb]))
            ledgers[str(s)]=entry
        return ledgers
    def real_stream(self,cfg,s):
        """Only a separately authorized later binding may supply this to the reader."""
        need(cfg['scope'] in ('E9','T1') and cfg['model']=='DenseTNT' and not cfg.get('review_only',False))
        g=self.cap.verified_consumer_grant(ident(cfg),s,cfg['scope'])
        need(g['bound_entry']==cfg['ledgers'][str(s)] and g['S0_F0_sha']==g['bound_entry']['S0_F0_sha'])
        for k in ('payload','file','manifest','manifest_sha','checkpoint','index_sha','footer_sha'):
            need(g[k]==g['bound_entry'][k])
        return self.verified_stream(s,g,self.inputs(cfg)),g['payload']
    def bound_table(self,reader,refs,model,s,ck):
        """Restricted capability implementation. Never serialize the result to cfg or admin logs."""
        import numpy as np
        need(model=='DenseTNT' and s in SEEDS and s not in self.tables and ck==WEIGHTS[s])
        self.tables.add(s)
        need(sha(Path(reader.__file__).read_bytes())==READER)
        g,raw=self.cap.receive_restricted_once(refs,s,B2)
        need(g['refs']==refs and g['model']==model and g['manifest']==B2 and g['seed']==s and g['checkpoint']==ck)
        need(g['independent'] is True and sha(raw)==g['table'] and g['build']==g['main_build'])
        need(self.cap.crosscheck_b2_close_and_runtime(s,g) is True)
        with np.load(io.BytesIO(raw),allow_pickle=False) as z:
            need(sorted(z.files)==['cuts','support','values'])
            table=dict(model=model,checkpoint=ck,seed=s,cuts=z['cuts'],values=z['values'],support=z['support'])
        need(table['support'].dtype.str=='<i8' and table['cuts'].dtype.str==table['values'].dtype.str=='<f8')
        need(reader.training(table,model,s,ck) is not None)
        return table

def b5_preconditions(controller,proposal):
    """Require evidence, never choose or activate a source."""
    need(proposal['model']=='DenseTNT' and proposal['seeds']==list(SEEDS))
    need(proposal['B1']==B1 and proposal['B2']==B2 and proposal['actions']==ACT and proposal['index']==INDEX)
    for k in ('original_retention','CL1205_preserved','three_B1_closes','three_B2_private_closes',
              'three_B3_intakes','three_B4_rebinds','reader_code','same_environment','same_support_exclusions',
              'independent_review','positive_control_disposition','no_outcome_based_selection','owner_source_ruling'):
        pinned(proposal[k])
        need(controller.verify_bound_evidence(k,proposal[k],proposal) is True)
    return controller.record_preconditions_only(ident(proposal))
