set -euo pipefail
umask 077
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -u - <<'ADMIN_ONLY'
"""Offline preparation library. Never signs, dispatches, starts, or edits a reader."""
import hashlib,json,os,re,stat,sys,time
from pathlib import Path
ORIGINAL='de46e9324348f7bb39a4c863dec31dc817d433e9e753a749228be8aaa6af1b22'
CHANGED=("bridge.py","lane.py","parent.py","site_resources.py")
LEGACY='/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01'
OLDROOT=LEGACY+'-r2'
READER='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
def need(x):
    if not x:raise ValueError('S5 handover mismatch')
def token(s):
    need(type(s) is str and re.fullmatch('[a-f0-9]{64}',s))
    return s
def sha(b):return hashlib.sha256(b).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def checked(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    raw=p.read_bytes()
    need(sha(raw)==token(h))
    return raw

def delta(before,after):
    need(set(before)==set(after) and len(after)==98 and after['code.json']==READER)
    need({k for k in before if before[k]!=after[k]}==set(CHANGED))
    for k,h in after.items():
        q=Path(k)
        need(not q.is_absolute() and '..' not in q.parts and q.as_posix()==k and '\\' not in k)
        token(h)

def inventory(code,digest):
    m=parse(checked(code/'FILES.json',digest))
    files=set()
    for p in code.rglob('*'):
        need(not p.is_symlink())
        if p.is_dir():continue
        need(p.is_file())
        files.add(p.relative_to(code).as_posix())
    need(set(m)|{'FILES.json'}==files and len(files)==99)
    for k,h in m.items():checked(code/k,h)
    return m

def empty(root):
    need(root.resolve(strict=True)==root)
    need({p.name for p in root.iterdir()}=={'code','admin','restricted'})
    for k in ('admin','restricted'):
        p=root/k
        need(p.resolve(strict=True)==p and not any(p.iterdir()))

def write_once(p,b):
    need(p.parent.resolve(strict=True)==p.parent)
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_BINARY',0),0o400)
    with os.fdopen(fd,'wb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(checked(p,sha(b))==b and p.stat().st_nlink==1)

def publish(admin,name,raw,pin,before_commit):
    """Stage an exact externally hashed blob. No in-place write or replacement fallback."""
    import ctypes
    need(sys.platform=='linux' and admin.resolve(strict=True)==admin)
    need(sha(raw)==token(pin) and re.fullmatch('[a-zA-Z0-9_.-]+',name) and not name.startswith('.'))
    dst=admin/name
    tmp=admin/('.incoming-'+name)
    need(not os.path.lexists(dst) and not os.path.lexists(tmp))
    libc=ctypes.CDLL(None,use_errno=True)
    transfer=libc.renameat2
    transfer.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint)
    transfer.restype=ctypes.c_int
    d=os.open(admin,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        write_once(tmp,raw)
        os.fsync(d)
        before_commit()
        # RENAME_NOREPLACE, within one directory. Failure keeps the candidate for review.
        if transfer(d,os.fsencode(tmp.name),d,os.fsencode(name),1):
            err=ctypes.get_errno()
            raise OSError(err,os.strerror(err))
        os.fsync(d)
        need(checked(dst,pin)==raw and dst.stat().st_nlink==1 and stat.S_IMODE(dst.stat().st_mode)==0o400)
    finally:os.close(d)
    return dst

def deploy(newroot,manifest,manifest_pin,modules):
    """A separate fresh root. Copy verified bytes, never links or old attempt state."""
    import fcntl
    old=Path(OLDROOT)
    need(newroot==Path(LEGACY+'-r3') and not os.path.lexists(newroot))
    empty(Path(LEGACY))
    need(newroot.name.startswith('cl1330_ndp_s5_E9-') and sha(manifest)==token(manifest_pin))
    lock=os.open(old,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        empty(old)
        prev=inventory(old/'code',ORIGINAL)
        new=parse(manifest)
        delta(prev,new)
        need(set(modules)==set(CHANGED) and all(sha(modules[k])==new[k] for k in CHANGED))
        fs=os.statvfs(old.parent)
        need(fs.f_bavail*fs.f_frsize>=2*2**30 and fs.f_favail>=100000)
        newroot.mkdir(mode=0o700)
        for k in ('code','admin','restricted'):(newroot/k).mkdir(mode=0o700)
        for k,h in new.items():
            file=newroot/'code'/k
            file.parent.mkdir(parents=True,mode=0o700,exist_ok=True)
            write_once(file,modules[k] if k in CHANGED else checked(old/'code'/k,h))
        write_once(newroot/'code/FILES.json',manifest)
        need(inventory(newroot/'code',manifest_pin)==new)
        empty(newroot)
        empty(old)
        empty(Path(LEGACY))
    finally:os.close(lock)

import base64,socket
need(os.getuid()==1000090 and socket.gethostname()=='newslab-server-241')
need(sys.executable=='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' and sha(Path(sys.executable).read_bytes())=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
root=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3')
package='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
"""Single-role verification and atomic delivery. Never opens scientific inputs or transfer peers."""
import os,sys,time,json,hashlib
from pathlib import Path
if __name__!='__main__':
    import stat
    from custody import token,parse,pack,need,sha,checked,publish

FIELDS=set('attempt context boot grant_sha role source_attempt source_pin pid tick exit_sha handoff_sha rc issued_ns secret'.split())
ROLES={'K6','T1','a02'}
def role_file(role,is_live=False):
    need(role in ROLES)
    if is_live:
        need(role=='T1')
        return 'live_T1.json'
    return 'release_'+role+'.json'

def verify_one(raw,pin,role,r,grant_sha,now_ns,is_live=False):
    import parent,site_resources
    need(role in ROLES and 0<len(raw)<=4096 and sha(raw)==token(pin))
    doc=parse(raw)
    fields=(FIELDS-{'exit_sha','rc'})|{'detach_sha'} if is_live else FIELDS
    need(set(doc)==fields and raw==(json.dumps(doc,sort_keys=True,ensure_ascii=True,separators=(',',':'),
                                               allow_nan=False)+'\n').encode('ascii'))
    a=r['scope']
    t=parent.Ticket(**dict(r['ticket'],cpu_set=tuple(r['ticket']['cpu_set'])))
    need(t.context==sha(pack(a)) and t.attempt=='E9-S5-125705-a01-r3')
    res=a['resources']
    row,=[x for x in res['reservations'] if x['role']==role]
    need(row['status'] in ('running','outstanding'))
    need((doc['role'],doc['attempt'],doc['context'],doc['boot'],doc['grant_sha'])==
         (role,t.attempt,t.context,res['boot'],token(grant_sha)))
    need(type(doc['pid']) is int and doc['pid']>1)
    if is_live:need(role=='T1' and row['status']=='outstanding' and doc['tick'] is not None)
    else:need(type(doc['rc']) is int and doc['rc']==0)
    need((type(doc['tick']) is int and doc['tick']>0) or
         (role=='T1' and doc['tick'] is None and row['status']=='outstanding'))
    if row['status']=='running':need((doc['pid'],doc['tick'])==(row['pid'],row['tick']))
    need(type(doc['issued_ns']) is int and a['issued_ns']<=doc['issued_ns']<=now_ns<t.end_ns)
    need(sha(bytes.fromhex(token(doc['secret'])))==token(row['live_pin' if is_live else 'release_pin']))
    validate=site_resources.validate_live if is_live else site_resources.validate_release
    need(validate(raw,t,row,res['boot'],grant_sha,now_ns)==doc)
    return doc

def place(root,role,raw,pin,grant_sha,package,is_live):
    import fcntl,site_resources
    admin=root/'admin'
    name=role_file(role,is_live)
    need(root.resolve(strict=True)==root and admin.resolve(strict=True)==admin)
    need(admin.stat().st_uid==os.getuid() and stat.S_IMODE(admin.stat().st_mode)==0o700)
    r=parse(checked(root/'grant.json',grant_sha))
    need(r['scope']['package_sha256']==package and r['root']==str(admin))
    need(site_resources.boot()==r['scope']['resources']['boot'])
    def live():
        need(not any(os.path.lexists(admin/x) for x in ('closed.json','stopped.json','outer.exit.json')))
        path=admin/'capacity_000001.json'
        need(path.resolve(strict=True)==path and path.is_file() and path.stat().st_nlink==1)
        first=parse(path.read_bytes())
        need(first['context']==r['ticket']['context'] and first['at_ns']>=r['scope']['issued_ns'])
        # The single existing parent holds this directory lock throughout schedule().
        fd=os.open(root,os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:pass
            else:raise ValueError('no active parent')
        finally:os.close(fd)
        now=time.time_ns()
        doc=verify_one(raw,pin,role,r,grant_sha,now,is_live)
        if is_live:
            need(not os.path.lexists(admin/'release_T1.json'))
        elif role=='T1' and os.path.lexists(admin/'live_T1.json'):
            p=admin/'live_T1.json'
            need(p.resolve(strict=True)==p and p.stat().st_nlink==1 and stat.S_IMODE(p.stat().st_mode)==0o400)
            prior=site_resources.read_notice(admin,'live_T1.json')
            record=verify_one(prior,sha(prior),role,r,grant_sha,now,True)
            need(all(doc[k]==record[k] for k in ('source_attempt','source_pin','pid','tick')))
            need(record['issued_ns']<=doc['issued_ns'])
    lock=os.open(admin,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        live()
        dst=publish(admin,name,raw,pin,live)
        need(site_resources.read_notice(admin,name)==raw)
    finally:os.close(lock)
    print(json.dumps(dict(role=role,file=dst.name,sha256=pin,bytes=len(raw),grant=grant_sha,
                          context=r['ticket']['context'],placed_ns=time.time_ns()),sort_keys=True))

need(root.resolve(strict=True)==root)
inventory(root/'code',package)
sys.path.insert(0,str(root/'code'))
try:
    place(root,'T1',base64.b64decode('eyJhdHRlbXB0IjoiRTktUzUtMTI1NzA1LWEwMS1yMyIsImJvb3QiOiJhMTFhY2Q4Ny1kM2VjLTQzMTQtYjgxOC0zZDUzNzc1OTJiNjYiLCJjb250ZXh0IjoiMDkwZTU2NjcwZDQ4NmE3YmY4ZDk4MDM4YjhkZDFkN2VkYWUyZDEwMDZjM2JiNjIzYzViNTVkZDExM2QxODZhMCIsImV4aXRfc2hhIjoiMzkyMmFjOTkxYjMxYjE0MzBhMGFiNmU0YTY4ZmZiNzE3ZjNiYWFlN2EyMWIyODc0MDY3YTdhNWY5YmQxYTMxYiIsImdyYW50X3NoYSI6ImMzMTQwODRlNzhjMDY3ODcxYTc1ODFjM2I3MTI3MDU5MWY0OGFkMWJiZmM3NGZmNmY5ODI4NzQ3OGRlMmU4MTkiLCJoYW5kb2ZmX3NoYSI6IjljNDU3OTBjNDY4ZWFhOTQ0MTNhNWNmMmE5YTE4NmI1NmZiNmMwYjI1NjNiOTAxYTc4MDZjNzQ2NjIxOWNhMGQiLCJpc3N1ZWRfbnMiOjE3OTc5MTk2MjA0NDA1ODg0MDAsInBpZCI6MjcwNDUxNCwicmMiOjAsInJvbGUiOiJUMSIsInNlY3JldCI6ImI3MmFiODU0NDY1MDc5MzFhYjhjMDZlOWQxOWU2YmVkMmVhOWJlMDkwMjllZDY1MGRkM2Y1MTdmOWQxOGU2NWQiLCJzb3VyY2VfYXR0ZW1wdCI6IkRlbnNlVE5ULUNMMTMzMC1UMS1hMDEiLCJzb3VyY2VfcGluIjoiMGY0NGQwNjRjMDI3NmIwNDFmYzFhNTQ0ZjQzOGU3ZjczNGZhYjY3OTA0NTMyYzZhYzgxNzliMmYxZGM4OGMzYiIsInRpY2siOjQ0OTg4NDY1fQo='),'18c262c3ec43f5e5b1dff3910ebd9ef8fc36619ae49bf322a92b108f506d27ed','c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819',package,False)
except BaseException:
    raise SystemExit('handover not confirmed') from None
ADMIN_ONLY
