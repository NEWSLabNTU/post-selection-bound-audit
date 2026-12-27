"""Materialize administrative commands only. No imports of target modules."""
from pathlib import Path
import hashlib,base64,zlib,json,re,ast,difflib
D=Path(__file__).resolve().parent
S=D.parent
T=S.parents[1]
K=T/'cl1330_keyan10/q6'
H=lambda b:hashlib.sha256(b).hexdigest()
def get(p,h):
    b=p.read_bytes()
    assert H(b)==h
    return b
def save(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,len(b),H(b))
policy=get(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
pats=[ast.literal_eval(n.value.args[0]) for n in ast.parse(policy).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('DENY','RM')]
def check(x):
    assert '\r' not in x and len(pats)==2 and not any(re.search(p,x) for p in pats)
    ast.parse(x.split("<<'PY'\n")[1].split('\nPY\n')[0],feature_version=(3,10))
added={'outer/dispatch_resume30.py':get(D/'dispatch_resume30.py','81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10'),
       'outer/station_resume30.py':get(D/'station_resume30.py','e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc'),
       'OWNER_RESUME_10189.md':get(K/'OWNER_RESUME_10189.md','88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298'),
       'RESUME_10189.md':get(K/'RESUME_10189.md','ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7')}
idx=json.loads(get(S/'delivery1/pins.json','e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'))
pins={n:H(b) for n,b in added.items()}
pins.update({n.replace('reader_env/','reader_resume30/'):v for n,v in idx.items() if n.startswith('reader_env/')})
assert len(pins)==10
save('resume_pins.json',json.dumps(pins,sort_keys=True,separators=(',',':')).encode())
common="""pkg='lib/python3.10/site-packages/custody30/peer.json'
previous={'label_ac.json':'1b81ef948f6bc2c8ed00b3fcbc2010f5eb892a71fc6795f59a694773eaf7f36b',
          'RELEASE':'dcc2bd3aedb27bc064319097a8b984156cb2558f758840a8d4a287bd67a95abc',
          'RELEASE.start_line':'7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5',
          'reader_env/'+pkg:'03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436'}
new="""+repr(pins)+"""
def read_one(n,pin,mode=0o400):
    path=s/n
    need(path.resolve(strict=True)==path,'direct path')
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        z=os.fstat(f.fileno())
        need(stat.S_ISREG(z.st_mode) and z.st_uid==uid and z.st_nlink==1 and stat.S_IMODE(z.st_mode)==mode and 0<z.st_size<=1048576,'file identity')
        raw=f.read(z.st_size+1)
        need(len(raw)==z.st_size and os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns and hashlib.sha256(raw).hexdigest()==pin,'administrative pin')
        return raw
def checked_before():
    for n,h in previous.items():read_one(n,h,0o600)
    need(absent(w/'formal') and absent(w/'formal_launch') and absent(w/'q6_retained_CL1330_a01'),'existing run or leaf')
    need(absent(s/'continuation30.json') and absent(s/'reader_resume30'/pkg),'existing continuation')
def checked_new():
    for n,h in new.items():read_one(n,h)
    link=s/'reader_resume30/bin/python'
    need(link.parent.resolve(strict=True)==link.parent and link.is_symlink() and os.readlink(link)==str(target) and link.samefile(target),'new executable')
    peer=(s/'reader_resume30'/pkg).parent
    for path in (peer,s/'reader_resume30',link.parent):
        st=path.lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid==uid and stat.S_IMODE(st.st_mode)==0o700,'private resume parent')
    need(os.access(peer,os.W_OK|os.X_OK),'new peer parent')
"""
lead="""set -eu
umask 077
export PATH=/usr/bin:/bin LC_ALL=C
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,json,hashlib,base64,zlib,datetime
from pathlib import Path
def need(v,k):
    if not v:raise SystemExit('HOLD '+k)
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
uid=1000090
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid and Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66','identity')
w=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
s=w/'q6_cl1330_a01'
target=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
for d in (w,s,s/'outer'):
    z=d.lstat()
    need(d.resolve(strict=True)==d and stat.S_ISDIR(z.st_mode) and z.st_uid==uid and stat.S_IMODE(z.st_mode)==0o700,'root')
"""
tail="""checked_before()
old=json.loads(read_one('pins.json','e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c'))
need(len(old)==51,'index')
read_one('outer/dispatch_path30.py','174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9')
need(absent(s/'reader_resume30') and all(absent(s/n) for n in new),'occupied')
add={n:bytes.fromhex(v) for n,v in json.loads(zlib.decompress(base64.b64decode('__FOUR__',validate=True))).items()}
for n,h in old.items():
    if n.startswith('reader_env/'):add[n.replace('reader_env/','reader_resume30/',1)]=read_one(n,h)
need({n:hashlib.sha256(b).hexdigest() for n,b in add.items()}==new,'package')
v=s/'reader_resume30'
v.mkdir(mode=0o700)
(v/'bin').mkdir(mode=0o700)
(v/'bin/python').symlink_to(target)
folders={s,s/'outer',v,v/'bin'}
for n,b in add.items():
    p=s/n
    p.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    need(p.parent.resolve(strict=True)==p.parent and s in p.parents,'destination')
    with os.fdopen(os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,0o400),'wb') as f:
        need(f.write(b)==len(b),'write')
        f.flush()
        os.fsync(f.fileno())
    folders.update(k for k in p.parents if s in k.parents)
for p in sorted(folders,key=lambda q:-len(q.parts)):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
checked_new()
checked_before()
print('Q6 resume passive',datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'previous 4/4 new 10/10 link ok, no claim',hashlib.sha256(json.dumps(new,sort_keys=True,separators=(',',':')).encode()).hexdigest())
PY
"""
tpl=lead+common+tail
payload=base64.b64encode(zlib.compress(json.dumps({k:v.hex() for k,v in added.items()},sort_keys=True).encode(),9)).decode()
body=tpl.replace('__FOUR__',payload)
check(body)
save('install_resume.src',tpl.encode())
save('install_resume.sh',body.encode())
hand=get(S/'handoff30.sh','534deeef9f8782b7e0b0f58da2510f74bda0be7663ed4319c3a421c9fe54b6ec').decode()
new=hand[:hand.index('# #10098')]+common+"""checked_before()
checked_new()
"""+hand[hand.index('tmp=w/'):hand.index("out['absent']")]+"""out['absent']=dict(formal=True,root=True,server_log=True,formal_launch=True,retention_name=True,
                   continuation=True,new_peer=True)
out['original_matches']=dict(label_ac=True,release=True,start_line=True,peer=True)
out['resume_pins_sha']=hashlib.sha256(json.dumps(new,sort_keys=True,separators=(',',':')).encode()).hexdigest()
out['origin_unused']='No continuation marker or formal root at observation. Prior ticket preserved. PC counter verified separately.'
"""+hand[hand.index("out['end']"):]
check(new)
save('handoff_resume.sh',new.encode())
save('handoff.diff',''.join(difflib.unified_diff(hand.splitlines(True),new.splitlines(True),'handoff30.sh','handoff_resume.sh')).encode())
