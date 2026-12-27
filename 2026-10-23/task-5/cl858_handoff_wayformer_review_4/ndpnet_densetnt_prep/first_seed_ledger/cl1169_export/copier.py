from pathlib import Path
import sys,os,json,time,hashlib,shutil,datetime
LIMIT=460000000000
PC_LIMIT=60000000000
def check(flag,why):
    if not flag: raise ValueError(why)
def clock():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def H(data):return hashlib.sha256(data).hexdigest()
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(8388608),b''):h.update(b)
    return h.hexdigest()
def gate(free,limit=LIMIT):
    check(free>=limit,('DISK_STOP',free,limit))
def budget(root,limit=LIMIT):
    available=shutil.disk_usage(root).free
    gate(available,limit)
    return available
def regular(p):
    check(not p.is_symlink() and p.is_file(),('NOT_REGULAR',str(p)))
def existing(p,size,expected):
    if not os.path.lexists(p):return False
    regular(p)
    check(p.stat().st_size==size and sha(p)==expected,('CONFLICT',str(p)))
    return True
def exclusive(path,raw,limit=LIMIT):
    if existing(path,len(raw),H(raw)):return
    budget(path.parent,limit)
    with path.open('xb') as f:
        f.write(raw);f.flush();os.fsync(f.fileno())
def files(spec):
    for it in spec:
        yield it['manifest'],it['manifest_bytes'],it['manifest_sha256']
        yield it['file'],it['bytes'],it['sha256']
def same_prefix(part,source,limit):
    if not os.path.lexists(part):return 0
    regular(part)
    extent=part.stat().st_size
    check(extent<=limit,'partial length')
    with part.open('rb') as src:
        for b in iter(lambda:src.read(8388608),b''):
            check(b==source.read(len(b)),('CONFLICT_PART',str(part)))
    return extent
def receipt(root,path,size,digest,before,n,start,tag):
    regular(path)
    got=sha(path)
    check(path.stat().st_size==size and got==digest,('DEST_SHA_STOP',str(path),got,digest))
    proof=dict(file=path.name,bytes=size,observed=got,expected=digest,transferred=n,elapsed_s=time.monotonic()-start,
               stamp=clock(),free_before=before,free_after=budget(root),source=tag)
    out=root/'.cl1169'/(path.name+'.ok.json')
    if out.exists():
        regular(out)
        old=json.loads(out.read_bytes())
        check(old['observed']==digest and old['file']==path.name and old['bytes']==size,'conflict receipt')
    else:exclusive(out,(json.dumps(proof)+'\n').encode())
    print('FILE_OK',json.dumps(proof),flush=True)
def copy_one(src,root,name,size,digest,stop_after=None):
    target=root/name
    start=time.monotonic()
    avail=budget(root)
    n=0
    if not existing(target,size,digest):
        regular(src)
        check(src.stat().st_size==size,'relay length')
        part=root/'.cl1169'/(name+'.partial')
        with src.open('rb') as source:
            offset=same_prefix(part,source,size)
            print('RESUME',name,offset,flush=True)
            budget(root)
            with part.open('ab' if offset or part.exists() else 'xb',buffering=0) as f:
                while True:
                    block=source.read(8388608)
                    if not block:break
                    budget(root)
                    check(f.write(block)==len(block),'short write')
                    n+=len(block)
                    if stop_after and n>=stop_after:
                        os.fsync(f.fileno())
                        print('FIXTURE_INTERRUPTION',n,flush=True)
                        raise SystemExit(17)
                os.fsync(f.fileno())
        check(part.stat().st_size==size and sha(part)==digest,('DEST_SHA_STOP',name))
        budget(root)
        os.link(part,target)
    receipt(root,target,size,digest,avail,n,start,str(src))
def land(root,spec):
    check([x['seed'] for x in spec]==[20261006,20261007,20261008],'NEED_THREE')
    for name,size,digest in files(spec):
        check(existing(root/name,size,digest),('UNVERIFIED',name))
        proof=root/'.cl1169'/(name+'.ok.json')
        check(proof.is_file() and json.loads(proof.read_bytes())['observed']==digest,('UNVERIFIED',name))
    raw=(json.dumps({'model':'ndpnet','files':spec,'verified':True},indent=2)+'\n').encode()
    final=root/'LANDED_CL1169.json'
    exclusive(final,raw)
    check(final.read_bytes()==raw,'landed readback')
    return H(raw)
