"""Wayformer nuPlan, PC relay. No key derivation, cleartext offer, launch or storage.
Both binary SSH handles and their exact argv hashes come from the custodians.
The same external one-use lock and signed public pair must precede either handle.
"""
import hashlib
import json
import re
import struct
import threading
import time
from pathlib import Path

DOMAIN = 'Wayformer-nuPlan-CL1330-memory-v2'
STAGES = ('project','s20261006','s20261007','s20261008')
HOSTS = (241,142)
BLOCK = 4 << 20
OFFER_MAX = 32 << 20
HEADER = struct.Struct('>IBQ')
READY, OFFER, LAST, DATA, GOT, END, ACK, SEAL, FINAL = range(1,10)
PRIOR, PRIOR_ACK = 10, 11
FIXED = {PRIOR_ACK:64, READY:64, GOT:32, END:64, ACK:64, SEAL:64, FINAL:64}
SSH = Path(r'C:\Windows\System32\OpenSSH\ssh.exe')
SSH_HASH = '66d3f42e4e82343157effb8c5116c1591f6fb3fa73aa3b2aa1090703fbb9e7b5'


def need(ok):
    if not ok:
        raise ValueError('WF transport HOLD')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return json.dumps(x, sort_keys=True, separators=(',',':'), allow_nan=False).encode()


def token(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}', x) and int(x,16))
    return x


def spec(stage, *, pair, item13_sha256, inventory_sha256, link, limit_bytes, files, expires_ns):
    need(stage in STAGES)
    for h in (pair,item13_sha256,inventory_sha256,link):
        token(h)
    need(len(set((pair,item13_sha256,inventory_sha256,link)))==4)
    need(type(files) is int and 1 < files <= 1000000)
    need(type(limit_bytes) is int and files <= limit_bytes <= 1 << 40)
    need(type(expires_ns) is int and time.time_ns() < expires_ns)
    a,b = HOSTS if stage=='project' else HOSTS[::-1]
    return dict(domain=DOMAIN, attempt=1, stage=stage, pair=pair, item13_sha256=item13_sha256,
                inventory_sha256=inventory_sha256, link=link, limit_bytes=limit_bytes,
                files=files, expires_ns=expires_ns, sender=a, receiver=b)


def validate(s):
    v = spec(**{k:s[k] for k in ('stage','pair','item13_sha256','inventory_sha256',
                                 'link','limit_bytes','files','expires_ns')})
    need(wire(v)==wire(s))
    return v


def pair_sha(s, public241, public142):
    h = sha(wire(validate(s)))
    keys = []
    for host, pub in zip(HOSTS,(public241,public142)):
        need(set(pub)=={'spec_sha256','host','keys'} and pub['host']==host and pub['spec_sha256']==h)
        k = pub['keys']
        need(type(k) is str and len(k)==128)
        keys.extend((token(k[:64]),token(k[64:])))
    need(len(set(keys))==4)
    return sha(wire([DOMAIN,public241,public142]))


def bound(s):
    """Max wire bytes of one stage, both directions. Each nonempty data record is confirmed."""
    stream = s['limit_bytes'] + 8*s['files']
    blocks = (stream+BLOCK-1)//BLOCK + (OFFER_MAX+BLOCK-1)//BLOCK
    # Two 29-byte wrappers per block, 32-byte GOT, five signed fixed records.
    pre = 0 if s['stage']=='project' else BLOCK+29+64+29
    return pre + stream + OFFER_MAX + 90*blocks + 5*(64+29)


class Pipe:
    def __init__(self, rx, tx, expires_ns):
        self.rx,self.tx,self.until = rx,tx,expires_ns
        self.end = time.monotonic_ns()+expires_ns-time.time_ns()

    def left(self):
        remaining = min(self.end-time.monotonic_ns(),self.until-time.time_ns())
        need(remaining>0)
        return remaining/1e9

    def get(self, size):
        need(0<size<=BLOCK+16)
        data=bytearray()
        while len(data)<size:
            self.left()
            b=self.rx.read(size-len(data))
            need(b and len(b)<=size-len(data))
            data.extend(b)
        self.left()
        return bytes(data)

    def put(self, b):
        need(0<len(b)<=BLOCK+29)
        v=memoryview(b)
        while v:
            self.left()
            n=self.tx.write(v)
            need(n and 0<n<=len(v))
            v=v[n:]
        self.tx.flush()
        self.left()


def forward(s, pipes):
    """Only clear counters and lengths. Neither private offers nor file headers are visible."""
    s=validate(s)
    pair=[pipes[h] for h in (s['sender'],s['receiver'])]
    ids=[0,0]
    sums=[hashlib.sha256(),hashlib.sha256()]
    totals=[0,0]
    def move(d, kinds, cap=BLOCK):
        src,dst=pair[d],pair[1-d]
        head=src.get(HEADER.size)
        n,k,i=HEADER.unpack(head)
        need(i==ids[d] and k in kinds and 0<n<=BLOCK)
        need(n==FIXED[k] if k in FIXED else n<=cap)
        if k==OFFER:
            need(n==BLOCK)
        packet=head+src.get(n+16)
        ids[d]+=1
        totals[d]+=len(packet)
        need(sum(totals)<=bound(s))
        sums[d].update(packet)
        dst.put(packet)
        return n,k
    if s['stage']!='project':
        move(0,(PRIOR,))
        move(1,(PRIOR_ACK,))
    move(1,(READY,))
    left=OFFER_MAX
    while True:
        n,k=move(0,(OFFER,LAST),min(BLOCK,left))
        left-=n
        move(1,(GOT,))
        if k==LAST:
            break
    left=s['limit_bytes']+8*s['files']
    short=False
    while True:
        n,k=move(0,(END,) if short else (DATA,END),min(BLOCK,left))
        if k==END:
            break
        need(n<=left)
        left-=n
        short=n<BLOCK
        move(1,(GOT,))
    move(1,(ACK,))
    move(0,(SEAL,))
    move(1,(FINAL,))
    return dict(wire_bytes=totals,wire_sha256=[h.hexdigest() for h in sums],frames=ids)


def once(spec,public241,public142,pair_sha256,jobs,argv_sha):
    """Only original binary handles, ordered 241,142. Caller records HOLD on all errors.
    Run in dedicated foreground PC process with unbuffered binary pipes. No restart.
    """
    s=validate(spec)
    need(pair_sha(s,public241,public142)==token(pair_sha256))
    need(sha(SSH.read_bytes())==SSH_HASH and len(jobs)==len(argv_sha)==2 and jobs[0] is not jobs[1])
    pipes={}
    for h,p,pin,ip in zip(HOSTS,jobs,argv_sha,('10.4.42.241','10.2.15.142')):
        a=p.args
        need(type(a) in (list,tuple) and Path(a[0])==SSH and a[-2]=='thsxw@'+ip)
        need(sha(wire(a))==token(pin) and p.poll() is None)
        need(all(t in a for t in ('-T','BatchMode=yes','StrictHostKeyChecking=yes',
                                  'ForwardAgent=no','ClearAllForwardings=yes')))
        if h==142:
            known=Path(__file__).resolve().parents[3]/'cl471_wayformer_training/remote/known_hosts_142'
            need('PasswordAuthentication=no' in a and 'UserKnownHostsFile='+str(known) in a)
        need(not p.text_mode and all(f is not None and not f.closed for f in (p.stdin,p.stdout,p.stderr)))
        pipes[h]=Pipe(p.stdout,p.stdin,s['expires_ns'])
    return _pump(s,pair_sha256,jobs,pipes)


def _pump(s,pair_sha256,jobs,pipes):
    result=[]
    def run():
        try:
            r=forward(s,pipes)
            for p in jobs:
                p.stdin.close()
            for p in jobs:
                need(p.wait(timeout=pipes[241].left())==0)
                need(p.stdout.read(1)==p.stderr.read(1)==b'')
            result.append(dict(r,session=pair_sha256,exit_codes=[0,0],eof=True))
        except BaseException:
            return
    t=threading.Thread(target=run,daemon=True)
    t.start()
    t.join(pipes[241].left())
    need(not t.is_alive() and len(result)==1)
    pipes[241].left()
    return result[0]


def reconcile(spec,public241,public142,pair_sha256,pc,src,dst):
    """Custodian compares original authenticated receipts, not just local ack files."""
    need(pair_sha(spec,public241,public142)==pc['session']==src['session']==pair_sha256)
    need(pc['eof'] is True and pc['exit_codes']==[0,0] and wire(src)==wire(dst))
    need(src['stage']==spec['stage'] and src['link']==spec['link'])
    need(src['files']==spec['files'] and 0<src['bytes']<=spec['limit_bytes'])
    for k in ('wire_bytes','wire_sha256','frames'):
        need(pc[k]==src[k])
    token(src['ack_sha256'])
    return True
