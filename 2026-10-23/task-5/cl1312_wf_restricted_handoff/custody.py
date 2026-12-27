'''Linux only. Import inside the authenticated CPU parent. No CLI or default authority.'''
from pathlib import Path
import hashlib, json, os, pwd, resource, socket, stat, sys, re, struct

RUN='WF-TABLE-CL1308-a01'
SEEDS=(20261006,20261007,20261008)
SRC=Path('/tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_a01')
BASE=Path('/home/thsxw/WF_TRAIN_CL1312_a01')
DST=BASE/'six'
PIN='46d8b53b176955e3bcaca47dcc994454d34125cbee4ca342349dd4b156f60099'
NAMES=tuple(n for s in SEEDS for n in (f'C_TRAIN_{s}.npz',f'TRAIN_12B_{s}.json'))
HOST={'export':'arm-a100','receive':'newslab-server-241','main':'newslab-server-241'}
COMMON={'owner_transfer','review','deployment','isolation','parent','transport'}
MAIN={'owner_use','reader_review','final_freeze','owner_main','walk','evidence','root39',
      'O_readback','positive','census','all_three_prelabel','seed_access','transfer_exit','reader','private_sink'}
def need(x):
    if not x:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def valid(h):return isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h) and len(set(h))>1
def bindings():
    b=Path(__file__).with_name('BINDINGS.json').read_bytes()
    need(sha(b)==PIN)
    z=json.loads(b)
    need(set(z['files'])==set(NAMES) and z['fast']==31736 and z['p3']==[5118,12268,19468])
    return z

def directory(p):
    need(p.resolve(strict=True)==p)
    d=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    st=os.fstat(d)
    need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
    return d

def write_once(p,b):
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    d=directory(p.parent)
    try:os.fsync(d)
    finally:os.close(d)

def read_one(d,n,expected):
    need(n in NAMES)
    st=os.stat(n,dir_fd=d,follow_symlinks=False)
    def sig(s):return (s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns)
    need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_uid==os.geteuid())
    need(st.st_nlink==1 and 0<st.st_size<=16*1024*1024)
    with os.fdopen(os.open(n,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=d),'rb') as f:
        need(sig(os.fstat(f.fileno()))==sig(st))
        b=f.read()
        need(sig(os.fstat(f.fileno()))==sig(st))
    need(len(b)==st.st_size and sha(b)==expected and sig(os.stat(n,dir_fd=d,follow_symlinks=False))==sig(st))
    return b

def begin(parent,role,seed=None):
    # This in-process parent must authenticate originals and bind actual executable bytes.
    # No receipt hash, file, environment variable or caller flag can replace it.
    need(role in HOST and socket.gethostname()==HOST[role])
    need(os.getuid()==os.geteuid()!=0 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need((role=='main' and type(seed) is int and seed in SEEDS) or (role!='main' and seed is None))
    z=bindings()
    unit=role if seed is None else role+'_'+str(seed)
    scope=dict(run=RUN,model='Wayformer',dataset='WOMD',role=role,seed=seed,unit=unit,
               purpose='first_read_W3_12b' if seed else 'custody_only',host=HOST[role],
               src=str(SRC),dst=str(DST),binding=PIN,complete=z['complete'],disposition=z['disposition'],
               module=z['module'],addendum=z['addendum'],pid=os.getpid(),attempt=1)
    # Host parent atomically consumes this exact unit in its persistent registry.
    # For main, this joins the existing seed access transaction, never a second label claim.
    ticket=parent.consume_verified_once(wire(scope))
    need(type(ticket) is dict and set(ticket)=={'scope_sha','evidence','transaction'})
    need(ticket['scope_sha']==sha(wire(scope)) and valid(ticket['transaction']))
    ev=ticket['evidence']
    need(set(ev)==(COMMON|MAIN if seed else COMMON) and all(valid(x) for x in ev.values()))
    decisions={'owner_transfer','owner_use','owner_main'} & set(ev)
    need(all(ev[k] not in (z['disposition'],z['complete']) for k in decisions))
    journal=(SRC.parent/'wft_handoff_cl1312_a01' if role=='export' else BASE)
    if role!='main':
        need(journal.parent.resolve(strict=True)==journal.parent)
        journal.mkdir(mode=0o700)
        pd=os.open(journal.parent,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:os.fsync(pd)
        finally:os.close(pd)
    os.close(directory(journal))
    claim=wire(dict(scope=scope,ticket=ticket))
    write_once(journal/(unit+'.claim'),claim)
    return z,journal,unit,sha(claim)

def finish(parent,ctx,used):
    z,journal,unit,digest=ctx
    # Never reveal the seed gate via the number of consumed members.
    if unit.startswith('main_'):used=()
    result=wire(dict(unit=unit,claim=digest,bindings=PIN,files={n:z['files'][n] for n in used}))
    write_once(journal/(unit+'.done'),result)
    need(parent.restricted_receipt(result) is True)
    # Provisional until the separate external process and transport exits are reconciled.

def send(fd,b):
    v=memoryview(b)
    while v:
        n=os.write(fd,v)
        need(n>0)
        v=v[n:]
def exact(fd,n):
    b=bytearray()
    while len(b)<n:
        part=os.read(fd,n-len(b))
        need(part)
        b.extend(part)
    return bytes(b)

def exchange(parent,role,rx,tx):
    '''Two private unidirectional descriptors. Parent owns channel authentication and timeout.'''
    need(role in ('export','receive') and rx!=tx and min(rx,tx)>2)
    for fd in (rx,tx):
        mode=os.fstat(fd).st_mode
        need(stat.S_ISFIFO(mode) or stat.S_ISSOCK(mode))
    need(parent.authenticated_duplex(role,rx,tx,PIN) is True)
    ctx=begin(parent,role)
    z=ctx[0]
    tag=bytes.fromhex(PIN)
    if role=='receive':
        DST.mkdir(mode=0o700)
        os.close(directory(DST))
        send(tx,b'R'+tag)
        for n in NAMES:
            size=struct.unpack('>Q',exact(rx,8))[0]
            need(0<size<=16*1024*1024)
            data=exact(rx,size)
            need(sha(data)==z['files'][n])
            write_once(DST/n,data)
            del data
        need(exact(rx,33)==b'E'+tag and os.read(rx,1)==b'')
        need(set(os.listdir(DST))==set(NAMES))
        finish(parent,ctx,NAMES)
        send(tx,b'A'+tag)
        os.close(tx)
    else:
        need(exact(rx,33)==b'R'+tag)
        d=directory(SRC)
        try:
            need(set(os.listdir(d))==set(NAMES))
            for n in NAMES:
                b=read_one(d,n,z['files'][n])
                send(tx,struct.pack('>Q',len(b)))
                send(tx,b)
                del b
            need(set(os.listdir(d))==set(NAMES))
        finally:os.close(d)
        send(tx,b'E'+tag)
        os.close(tx)
        need(exact(rx,33)==b'A'+tag and os.read(rx,1)==b'')
        finish(parent,ctx,NAMES)
    os.close(rx)
