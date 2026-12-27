"""Strict administrative projection. No acquisition, lookup or location inference."""
import hashlib, re, json, os, stat, socket
def demand(v,reason):
    if not v:
        raise ValueError(reason)

def H(b):
    return hashlib.sha256(b).hexdigest()

def digest(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None

def parse(b):
    def unique(p):
        o=dict(p)
        demand(len(o)==len(p),'duplicate')
        return o
    def invalid(c):
        raise ValueError('numeric')
    return json.loads(b.decode('utf8'),object_pairs_hook=unique,parse_constant=invalid)

def zero(z):
    return type(z) is int and z==0

ARMS=('F_statistics','F_acted','F_product')
def project(check,hand,seed,base,n,checkpin):
    demand(digest(checkpin) and H(check)==checkpin,'check-pin')
    c,x=parse(check),parse(hand)
    demand(zero(c['rc']) and c['err']=='' and c['out'].endswith('\n'),'verdict')
    lines=c['out'].splitlines()
    demand(lines[0]==f'seed {seed}, {n} windows, gate passed' and
           lines[-1]=='F ACCEPTED, C accepted' and all(l.startswith('HELD ') for l in lines[1:-1]),'scope')
    d=x['handed']
    demand(type(x['seed']) is type(d['seed']) is int and x['seed']==d['seed']==seed and
           digest(x['release']) and digest(d['index']) and x['open']==[] and x['differs']==[] and
           x['closed']=='by the process of the read' and zero(x['acceptance']) and x['judged']=='none','handoff')
    fs=x['folders']
    demand(type(fs) is list and fs and len(set(fs))==len(fs) and fs==c['folders'],'folders')
    bucket=base+'/records_%d/'%seed
    num=r'(0[1-9]|[1-9][0-9]+)'
    stage=re.fullmatch(re.escape(bucket)+'stage_'+num,fs[0])
    demand(stage,'stage')
    suffix='' if stage[1]=='01' else '_of_'+stage[1]
    demand(all(re.fullmatch(re.escape(bucket)+'finish_'+num+suffix,p) for p in fs[1:]),'finish')
    r=d['receipts']
    demand(digest(r['F']),'source')
    items={}
    for arm in ARMS:
        names=[k for k in r if k==arm or k.startswith(arm+'_')]
        demand(names and all(re.fullmatch(arm+r'(?:_(?:[2-9]|[1-9][0-9]+))?',k)
                             and digest(r[k]) for k in names),'version')
        k=max(names,key=lambda v:(len(v),v))
        items[arm]={'name':k,'sha256':r[k]}
    return dict(seed=seed,release=x['release'],index=d['index'],check=checkpin,handed=H(hand),
                folders=fs,latest=items,source=r['F'],accepted=True,
                location='single-scope' if len(fs)==1 else 'need-member-proof')

def admin_bytes(path,uid):
    # Parent walk, no directory listing. Strictly bounded, single read.
    flags=os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW
    fd=os.open('/',flags|os.O_DIRECTORY)
    try:
        for part in path.split('/')[1:-1]:
            child=os.open(part,flags|os.O_DIRECTORY,dir_fd=fd)
            os.close(fd)
            fd=child
        name=path.split('/')[-1]
        def identity(st):
            demand(stat.S_ISREG(st.st_mode) and st.st_uid==uid and st.st_nlink==1
                   and 0<st.st_size<=2097152,'identity')
            return st.st_dev,st.st_ino,st.st_size,st.st_ctime_ns,st.st_mtime_ns
        before=identity(os.stat(name,dir_fd=fd,follow_symlinks=False))
        with os.fdopen(os.open(name,flags|os.O_NONBLOCK,dir_fd=fd),'rb',buffering=0) as f:
            demand(identity(os.fstat(f.fileno()))==before,'before')
            raw=f.read(before[2])
            demand(len(raw)==before[2] and identity(os.fstat(f.fileno()))==before,'after')
        demand(identity(os.stat(name,dir_fd=fd,follow_symlinks=False))==before,'path')
        return raw
    finally:
        os.close(fd)
