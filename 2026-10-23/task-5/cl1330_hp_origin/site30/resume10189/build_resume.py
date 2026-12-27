"""Offline generation. Do not import the production entry, read a real order or provision a live key."""
from pathlib import Path
import hashlib,ast,json,difflib
D=Path(__file__).resolve().parent
P=D.parent
Q=P.parent
K=Q.parent/'cl1330_keyan10/q6'
H=lambda b:hashlib.sha256(b).hexdigest()
def read(p,h):
    b=p.read_bytes()
    assert H(b)==h,p.name
    return b.decode()
def save(n,s):
    if n.endswith('.py'):ast.parse(s,feature_version=(3,10))
    with (D/n).open('xb') as f:f.write(s.encode())
    print(n,len(s.encode()),H(s.encode()))
a=read(P/'path_delta30_r2/dispatch_path30.py','174e69a3495724af7508a39a3e6001eb3d745f112ea921d85416ff93301550e9')
b=read(Q/'pc30_r2/station30.py','9fc84802da179feeed534a6a9c62404743d913e88b12a5684bb834848b3166ac')
auth='88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298'
request='ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7'
assert request in read(K/'OWNER_RESUME_10189.md',auth)
read(K/'RESUME_10189.md',request)
s=a.replace('dispatch_path30.py','dispatch_resume30.py').replace('station30 as','station_resume30 as')
def once(x,y):
    global s
    assert s.count(x)==1,x
    s=s.replace(x,y)
once("PKG=SITE/'reader_env/lib/python3.10/site-packages/custody30'", """PKG=SITE/'reader_resume30/lib/python3.10/site-packages/custody30'
OLD_PEER=SITE/'reader_env/lib/python3.10/site-packages/custody30/peer.json'
MAP=SITE/'continuation30.json'
APPROVAL='88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298'
AMENDMENT='ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7'
ORDER_SHA='b4f01640b1f0df690fb9bc8aff05b981208b48b7d67bade0a51c845556679c11'
PEER_SHA='03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436'
START_SHA='7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5'
EV=str(W/'formal_launch/20261220T144254')""")
once("    return d\ndef roots(cfg):", """    for name,pin in d.items():
        if name.startswith('reader_env/'):
            p=SITE/name.replace('reader_env/','reader_resume30/',1)
            need(p.resolve(strict=True)==p and H(p.read_bytes())==pin)
    original(SITE/'OWNER_RESUME_10189.md',APPROVAL,0o400)
    original(SITE/'RESUME_10189.md',AMENDMENT,0o400)
    return d

def original(path,pin,mode=0o600):
    need(path.resolve(strict=True)==path)
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        z=os.fstat(f.fileno())
        need(stat.S_ISREG(z.st_mode) and z.st_nlink==1 and z.st_uid==1000090
             and stat.S_IMODE(z.st_mode)==mode and 0<z.st_size<=1048576)
        raw=f.read(z.st_size+1)
        need(len(raw)==z.st_size and os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns and H(raw)==pin)
    return raw

def previous(offer):
    need(offer['branch']=='A')
    original(SITE/'label_ac.json',offer['config_sha'])
    original(SITE/'RELEASE',offer['release_sha'])
    original(SITE/'RELEASE.start_line',START_SHA)
    raw=original(OLD_PEER,PEER_SHA)
    peer=json.loads(raw)
    need(C(peer)==raw and peer['uid']==1000090 and peer['bundle']==A.BUNDLE)
    return peer

def unclaimed():
    for path in (Path(A.FORMAL),Path(A.FORMAL+'_launch'),Path(A.LEAF),PKG/'peer.json',MAP):
        try:path.lstat()
        except FileNotFoundError:continue
        raise RuntimeError('existing claim')

def roots(cfg):""")
once("need(set(d)==set('order before start signatures accepted admission'.split()))",
"""need(set(d)==set('order before start signatures accepted admission continuation'.split()))
    peer=previous(offer)
    need(ev==EV and H(C(d['order']))==ORDER_SHA and H(d['start'].encode())==START_SHA)
    need(schedule['role_key']==peer['owner'] and schedule['counter_key']!=peer['counter'])
    need(C(d['continuation'])==C(dict(approval_sha=APPROVAL,order_sha=ORDER_SHA,old_peer_sha=PEER_SHA,
         old_counter_key=peer['counter'],counter_key=schedule['counter_key'],schedule_sha=H(C(schedule)))))""")
once("role_key=schedule['role_key'],counter_key=schedule['counter_key']", "role_key=schedule['role_key'],counter_key=peer['counter']")
start=s.index('    for k in (A.ROOT,')
end=s.index("    reply=pipe.ask('ready'",start)
s=s[:start]+"""    previous(offer)
    unclaimed()
    ev=EV
"""+s[end:]
start=s.index('    for name,data in (')
end=s.index('    for path in readonly(cfg):freeze(path)',start)
s=s[:start]+"""    unclaimed()
    # Exclusive durable link to the existing ticket. No mutation of any predecessor.
    put(MAP,C(reply['continuation']))
    put(PKG/'peer.json',station.anchor(*keys))
    for folder in (SITE,PKG):
        dfd=os.open(folder,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(dfd)
        finally:os.close(dfd)
"""+s[end:]
once("    fd=os.memfd_create", """    need(fcntl.F_GET_SEALS==1034)
    fd=os.memfd_create""")
once("    need(fcntl.fcntl(fd,fcntl.F_GET_SEALS)==15)", """    # Same Linux host and sealed descriptor across exec. #10190 verified both interpreters.
    cmd=getattr(fcntl,'F_GET_SEALS',1034)
    need(cmd==1034 and fcntl.fcntl(fd,cmd)==15)""")
once("    class ReaderPathProof(Proof):","""    need(original(MAP,H(C(state['reply']['continuation'])))==C(state['reply']['continuation']))
    class ReaderPathProof(Proof):""")
once("str(SITE/'reader_env/bin')","str(SITE/'reader_resume30/bin')")
once("    elif sys.argv[1]=='private':enter(sys.argv[2:])", """    elif sys.argv[1]=='private':enter(sys.argv[2:])""")
assert b.count("VENV=SITE/'reader_env'")==1
t=b.replace("VENV=SITE/'reader_env'","VENV=SITE/'reader_resume30'")
save('dispatch_resume30.py',s)
save('station_resume30.py',t)
def diff(a,b,x,y):return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),x,y))
save('resume.diff',diff(a,s,'outer/dispatch_path30.py','outer/dispatch_resume30.py')+diff(b,t,'outer/station30.py','outer/station_resume30.py'))
