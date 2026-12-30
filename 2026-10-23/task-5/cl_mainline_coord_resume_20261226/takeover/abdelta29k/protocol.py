"""Pure-software amendment to the AutoBot rehearsal root. Never runs the payload."""
import hashlib
import json
import os
import re
import stat
import sys
import time
import zlib

PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PARENT = '/home/thsxw/cl436_womd_reader'
NEW = 'p12_29j'
UID,DEV,INO=1000090,2065,36447371

class Hold(Exception):
    pass

def need(ok,code):
    if not ok:
        raise Hold(code)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def clean(name):
    need(isinstance(name,str) and name.endswith(('.py','.json','.sh','.tsv')), 'extension')
    for part in name.split('/'):
        need(re.fullmatch('[A-Za-z0-9_-][A-Za-z0-9._-]{0,254}', part) and not part.endswith('.'), 'component')
        word=part.lower()
        need(word.split('.')[0]!='attempts' and not word.startswith('admin_'), 'forbidden')
    return name

def dirs_of(names):
    ds=set()
    for name in names:
        while '/' in name:
            name=name.rsplit('/',1)[0]
            ds.add(name)
    return sorted(ds,key=lambda s:(s.count('/'),s))

def validate(pairs):
    files={}
    for name,data in pairs:
        need(clean(name) not in files and type(data) is bytes,'duplicate')
        files[name]=data
    need(bool(files) and not set(dirs_of(files)).intersection(files),'collision')
    table=''.join(k+'\t'+sha(v)+'\n' for k,v in sorted(files.items())).encode('ascii')
    return files,table

def env():
    import pwd
    need(os.getuid()==os.geteuid()==UID and pwd.getpwuid(UID).pw_name=='thsxw','uid')
    need(os.uname().nodename.split('.')[0]=='newslab-server-241','host')
    need(sys.implementation.name=='cpython' and sys.version_info[:3]==(3,10,22)
         and sys.executable==PY and sys.flags.isolated and sys.flags.no_site
         and sys.flags.dont_write_bytecode and os.environ['CUDA_VISIBLE_DEVICES']=='','python')

def space(fd):
    v=os.fstatvfs(fd)
    return v.f_bavail*v.f_frsize,v.f_favail

def matches(fd,kind):
    st=os.fstat(fd)
    need(st.st_uid==UID, 'owner')
    q=stat.S_IMODE(st.st_mode)
    if kind=='file':
        need(stat.S_ISREG(st.st_mode) and q==0o600 and st.st_nlink==1,'private-file')
    else:
        need(stat.S_ISDIR(st.st_mode) and (not q & 0o002 if kind=='ancestor' else q==0o700),'private-dir')
    if kind!='ancestor':
        need(st.st_dev==DEV,'volume')
    return st.st_dev,st.st_ino

def deploy(files):
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
    os.umask(0o077)
    def anchor():
        home=os.open('/home',flags)
        account=os.open('thsxw',flags,dir_fd=home)
        parent=os.open('cl436_womd_reader',flags,dir_fd=account)
        root=os.open(NEW,flags,dir_fd=parent)
        a=matches(account,'ancestor')
        p=matches(parent,'ancestor')
        need(matches(root,'root')==(DEV,INO),'identity')
        for f in (home,account,parent):
            os.close(f)
        return root,(a,p)
    root,ancestors=anchor()
    before=space(root)
    dirs={'':root}
    keys={'':(DEV,INO)}
    pending=[]
    order=dirs_of(files)
    for d in order:
        prefix,_,leaf=d.rpartition('/')
        if prefix in dirs:
            try:
                fn=os.open(leaf,flags,dir_fd=dirs[prefix])
            except FileNotFoundError:
                pass
            else:
                keys[d]=matches(fn,'dir')
                dirs[d]=fn
                continue
        pending.append(d)
    for path in files:
        d,_,leaf=path.rpartition('/')
        if d in dirs:
            try:
                os.stat(leaf,dir_fd=dirs[d],follow_symlinks=False)
            except FileNotFoundError:
                continue
            raise Hold('exists')
    block=max(4096,os.fstatvfs(root).f_frsize)
    required=sum(((len(raw)+block-1)//block)*block for raw in files.values())+len(pending)*2*block
    need(before[0]>=required and before[1]>=len(pending)+len(files),'capacity')
    for d in pending:
        prefix,_,leaf=d.rpartition('/')
        os.mkdir(leaf,0o700,dir_fd=dirs[prefix])
        fn=os.open(leaf,flags,dir_fd=dirs[prefix])
        keys[d]=matches(fn,'dir')
        dirs[d]=fn
    ids={}
    for path,raw in files.items():
        d,_,leaf=path.rpartition('/')
        fd=os.open(leaf,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=dirs[d])
        with os.fdopen(fd,'wb') as stream:
            ids[path]=matches(fd,'file')
            need(stream.write(raw)==len(raw),'write')
            stream.flush()
            os.fsync(fd)
    for name in reversed(['']+order):
        os.fsync(dirs[name])
    for path,raw in files.items():
        d,_,leaf=path.rpartition('/')
        fd=os.open(leaf,os.O_RDONLY|os.O_NOFOLLOW,dir_fd=dirs[d])
        with os.fdopen(fd,'rb') as stream:
            need(matches(fd,'file')==ids[path] and stream.read(len(raw)+1)==raw, 'readback')
    for d in order:
        prefix,_,leaf=d.rpartition('/')
        st=os.stat(leaf,dir_fd=dirs[prefix],follow_symlinks=False)
        need((st.st_dev,st.st_ino)==keys[d] and matches(dirs[d],'dir')==keys[d], 'moved')
    rebound,again=anchor()
    need(ancestors==again,'anchor')
    after=space(rebound)
    for fd in [rebound,*reversed(list(dirs.values()))]:
        os.close(fd)
    return dict(state='DELTA_READ_BACK',files=len(files),dirs_added=len(pending),
                bytes=sum(map(len,files.values())),bundle_sha256=BUNDLE,uid=UID,
                root_dev_ino=[DEV,INO],free_B_inodes_before=before,free_B_inodes_after=after)

def main():
    start=time.time_ns()
    try:
        env()
        pairs=[(k,zlib.decompress(bytes.fromhex(v))) for k,v in ITEMS]
        files,table=validate(pairs)
        need(sha(table)==BUNDLE,'bundle')
        out=deploy(files)
        code=0
    except BaseException as exc:
        out=dict(state='HOLD',reason=str(exc) if type(exc)==Hold else type(exc).__name__)
        code=1
    out.update(start_ns=start,end_ns=time.time_ns())
    print(json.dumps(out,sort_keys=True,separators=(',',':')),flush=True)
    return code
