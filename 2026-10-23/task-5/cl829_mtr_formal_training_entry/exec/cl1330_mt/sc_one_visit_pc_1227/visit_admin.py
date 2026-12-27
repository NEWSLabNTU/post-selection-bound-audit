"""In foreground only, authenticated original run. Accepted admin namespace is A."""
import os,sys,re,stat,math,hashlib,json,base64,time
from pathlib import Path
from types import SimpleNamespace
H=hashlib.sha256
def require(x,reason):
    if not x:raise ValueError(reason)
def digest(b):return H(b).hexdigest()
def wire(x):return json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':')).encode('ascii')
def packed(b):return dict(bytes=base64.b64encode(b).decode(),pin=digest(b))
def dedup(pairs):
    d=dict(pairs)
    require(len(d)==len(pairs),'duplicate')
    return d
def js(data):return json.loads(data,object_pairs_hook=dedup)
PIN_MAIN='c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b'
PIN_HELD='3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb'
PIN_RECEIVED='001b047a98bd2e2261c0dacbf1cb73839f5243454d69375a535590f4dd14dc68'
REF='8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7'
SPARE='/mnt/evo/thsxw/mtr_womd_first_read_run1_spare/mtr_womd_first_read_run1'
KINDS=('F_statistics','F_acted','F_product')
STATS=A.FOLDER+'/MTR_F_STATISTICS_PRIVATE.json'
STEPS=(('2026-12-26T21:29:46+0800',3558.7,5347),
       ('2026-12-26T23:16:45+0800',3888.9,5490),
       ('2026-12-27T00:19:14+0800',3748.8,5389))
def official():
    return dict(n=5858,main=PIN_MAIN,listing=PIN_HELD,received=PIN_RECEIVED,ref=REF,tol=1e-7)

def dirs(seed,locations):
    require(type(locations) is list and 1<=len(locations)==len(set(locations)),'folders')
    stage=None
    for i,name in enumerate(locations):
        par,leaf=name.rsplit('/',1)
        require(par in [f'{p}/records_{seed}' for p in (A.ROOT,SPARE)],'record-root')
        if i==0:
            require(par==f'{A.ROOT}/records_{seed}' and re.fullmatch('stage_[0-9]{2,}',leaf),'stage')
            stage=int(leaf[6:])
            require(stage>0 and leaf=='stage_%02d'%stage,'stage-number')
        else:
            m=re.fullmatch(r'finish_([0-9]{2,})(?:_of_([0-9]{2,}))?',leaf)
            require(m and int(m[1])>0 and leaf=='finish_%02d'%int(m[1])+('' if stage==1 else '_of_%02d'%stage),'finish')
    return locations

def front(store,policy):
    # Check all administrative evidence before resolving any vector file.
    ordered=[]
    idx=None
    for s,step in zip(A.SEEDS,STEPS):
        def admin(name):
            return A.parse(store.read(A.ROOT+'/admin/'+name+'.json'))
        pre=admin('PRELABEL_%d'%s)
        require(pre['release']==A.RELEASE and pre['seed']==s and pre['windows']==policy['n']
                and A.digest(pre['index']),'prelabel')
        if idx is None:idx=pre['index']
        require(idx==pre['index'],'cross-index')
        e=admin('EXIT_%d_01'%s)
        require(type(e['rc']) is int and e['rc']==0 and (e['at'],e['seconds'],e['peak_mb'])==step
                and A.digest(e['out']) and e['out']!=digest(b'') and e['err']==digest(b''),'seed-exit')
        c=admin('CHECK_%d_01'%s)
        z=admin('HANDED_%d'%s)
        lines=c['out'].splitlines()
        require(type(c['rc']) is int and c['rc']==0 and not c['err'] and len(lines)>=2
                and lines[0]=='seed %d, %d windows, gate passed'%(s,policy['n'])
                and lines[-1]=='F ACCEPTED, C accepted'
                and all(x.startswith('HELD ') for x in lines[1:-1]),'seed-check')
        require(z['seed']==s and z['release']==A.RELEASE and z['folders']==c['folders']
                and z['closed']=='by the process of the read' and z['judged']=='none'
                and type(z['acceptance']) is int and z['acceptance']==0
                and z['open']==[] and not z['differs'],'handover')
        h=z['handed']
        require(h['seed']==s and h['index']==idx and A.digest(h['receipts']['F']),'handed-index')
        names={}
        for key in KINDS:
            candidates=[v for v in h['receipts'] if v==key or v.startswith(key+'_')]
            # The prior administrative record names exactly these unsuffixed versions.
            require(candidates==[key] and A.digest(h['receipts'][key])
                    and not any(v==key or v.startswith(key+'_') for v in h['unrecorded']),'last-version')
            names[key]=h['receipts'][key]
        held=[line for line in lines[1:-1] if line.startswith(('HELD F_acted:','HELD F_statistics:','HELD F_product:'))]
        require(not any(line.startswith('HELD F_acted: replaceable') for line in held),'held-support')
        held_h=any(line=='HELD F_statistics: H' or line.startswith('HELD F_statistics: H ') for line in held)
        # Only propagate an administrative count restriction, never a reason text.
        restricted=[k for k in ('S|F0','N6|F0','CG|F0') if any(
                    line.startswith('HELD F_acted: '+k+' ') for line in held)]
        ordered.append(dict(seed=s,index=idx,formal=h['receipts']['F'],pins=names,
                            folders=dirs(s,z['folders']),restricted=restricted,held_h=held_h))
    memo={}
    def get(path):
        require(path==A.ORDER[len(memo)],'order')
        if path==A.MAIN:
            step=memo[A.STEP]
            held=A.listing(step['out'])
            t=('field\tcategory\n'+''.join(a+'\t'+b+'\n' for a,b in held)).encode('ascii')
            require(digest(t)==policy['listing'] and step['pins']['primary']==policy['main'],'prior-identity')
            for rec in ordered:
                for key in KINDS:
                    rec[key]=dict(name=key,path=store.locate(rec['folders'],key))
        raw=store.read(path)
        memo[path]=A.parse(raw) if path!=A.MAIN else raw
        return raw
    previous=A.packet(get)
    require(digest(previous)==policy['received'],'prior-output')
    store.same()
    return ordered,idx,packed(memo[A.MAIN]),memo[A.STEP]['pins']['statistics']

def collect(store,policy):
    ordered,idx,main,stats=front(store,policy)
    order=None
    for r in ordered:
        for k in KINDS:
            raw=store.read(r[k]['path'])
            require(digest(raw)==r['pins'][k],'receipt-digest')
            h=js(raw[:raw.index(b'\n')])
            require(h['seed']==r['seed'] and h['version']==1 and h['arm']==k and h['source']==r['formal']
                    and h['index']==idx and h['gate']['pass'] is True,'vector-header')
            if k=='F_acted':
                if order is None:order=h['order_sha256']
                require(A.digest(order) and order==h['order_sha256'],'cross-order')
            r[k].update(packed(raw))
    store.same()
    return dict(n=policy['n'],tol=policy['tol'],main=main,order=order,index=idx,items=ordered),stats

class Disk:
    """No directory listing, no retry. Resolve only named members of accepted folders."""
    def __init__(self):
        self.reads={}
        self.files={}
        self.positions={}
    def stamp(self,name,optional=False):
        p=Path(name)
        base=next((b for b in (A.ROOT,SPARE) if name.startswith(b+'/')),None)
        require(base and str(p)==name and '..' not in p.parts,'scope')
        for d in p.parents:
            t=d.lstat()
            require(stat.S_ISDIR(t.st_mode),'component')
            if str(d)==base or str(d).startswith(base+'/'):
                require(t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o700,'directory')
        try:t=p.lstat()
        except FileNotFoundError:
            if optional:return None
            raise
        require(stat.S_ISREG(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o600 and
                t.st_nlink==1 and 0<t.st_size<=64*1024*1024 and p.resolve(strict=True)==p,'private-file')
        if name in A.ORDER or name==STATS:
            require(A.LOW<=t.st_mtime_ns<A.HIGH and A.LOW<=t.st_ctime_ns<A.HIGH,'joint-time')
        return self.identity(t)
    def identity(self,t):
        return t.st_dev,t.st_ino,t.st_uid,t.st_mode,t.st_nlink,t.st_size,t.st_mtime_ns,t.st_ctime_ns
    def locate(self,folders,k):
        require(k in KINDS,'arm')
        hits=[]
        for d in folders:
            name=d+'/'+k
            current=self.stamp(name,True)
            self.positions[name]=current
            if current is not None:hits.append(name)
        require(len(hits)==1,'position')
        return hits[0]
    def read(self,name):
        require(name not in self.reads,'repeat')
        before=self.stamp(name)
        require(self.positions.get(name,before)==before,'route-drift')
        with os.fdopen(os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC),'rb') as f:
            require(self.identity(os.fstat(f.fileno()))==before,'descriptor')
            raw=f.read(before[5]+1)
            require(len(raw)==before[5] and self.identity(os.fstat(f.fileno()))==before,'changed')
        self.files[name]=before
        self.reads[name]=digest(raw)
        return raw
    def same(self):
        for name,old in self.positions.items():require(self.stamp(name,True)==old,'position-drift')
        for name,old in self.files.items():require(self.stamp(name)==old,'member-drift')
