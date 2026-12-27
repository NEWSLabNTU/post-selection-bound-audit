"""Fixed original desktop operator, WSL -IB. No retries or signing before admission.
The order is provided by Research10 as a separately witnessed local file plus SHA.
Traffic is restricted to exchange30 administrative frames. No data packet sender.
"""
from pathlib import Path
from types import SimpleNamespace as NS
import sys,os,stat,time,re,json,hashlib,subprocess,sqlite3,fcntl,importlib.util,shlex
from datetime import datetime,timedelta
D=Path(__file__).resolve().parent
T=D.parents[1]
S=D/'station'
Q=T/'cl1330_hp_origin'
U=Q/'pc30_r2'
LEG=T/'cl131_post_seed2_tools/phase_b'
SSH=Path('/mnt/c/Windows/System32/OpenSSH/ssh.exe')
OUTER='/home/thsxw/cl131/cl1005_multiobj/heldout/q6_cl1330_a01/outer'
def fixed_command():
    body=checked(D/'verify_cold30_r2.py','61492c48a56a09c74ae1d89733ac63bd52f107d37759ae8336d0dab6bf59974a').decode()
    return 'cd '+OUTER+' && /usr/bin/python3 -IBS -c '+shlex.quote(body)+' && exec /usr/bin/python3 -IBS '+OUTER+'/dispatch_path30.py'
HOST='10.4.42.241'
ROOTS='1fc8ae6d9e8e72c9c9da73e078623ccf2b6137e658ffebd7c171ce9b733a334e'
ZERO='67d10deac2f4d5fb1f468329769f46828928b03f44153f17a88c9e64bebcae14'
CONFIG='8ccf946fa1bfe09f50b5947ec5a04f28c1bc03545939a1bc57d240d42e8d752f'
def need(ok):
    if not ok:raise RuntimeError('desktop admission withheld')
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    need(re.fullmatch('[0-9a-f]{64}',h) and p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def exact(p,raw):
    with p.open('xb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
def now():return datetime.now().astimezone().isoformat(timespec='seconds')
def safe(rel):
    p=T/rel
    need(not Path(rel).is_absolute() and '..' not in Path(rel).parts)
    return p
def load_checked(p,h):
    raw=checked(p,h)
    x=json.loads(raw)
    need(json.dumps(x,ensure_ascii=False,allow_nan=False,separators=(',',':'),sort_keys=True).encode()==raw)
    return x
def provenance():
    roots=json.loads(checked(S/'roots.json',ROOTS))
    for rel,h in roots.items():checked(safe(rel),h)
    for line in (Q/'ac2.tsv').read_text().splitlines():
        h,n=line.split('\t')
        checked(Q/'ac2'/n,h)
    checked(SSH,'66d3f42e4e82343157effb8c5116c1591f6fb3fa73aa3b2aa1090703fbb9e7b5')
    checked(LEG/'ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    rows=checked(LEG/'ssh_log/10119_10.4.42.241/stdout.txt',CONFIG).decode().splitlines()
    return roots,{v[1]:v[2:] for v in map(str.split,rows) if v and v[0]=='branch/config/release'}
class Ops:
    def __init__(self,pin,roots,receipt):
        self.pin,self.roots,self.f=pin,roots,receipt
    def tool_ok(self):
        for p in (self.t.tool,self.t.reader):
            checked(p,self.roots[p.relative_to(T).as_posix()] if p==self.t.tool else self.reader_pin)
    def authorized(self):
        checked(S/'admission.json',self.pin)
        need(not self.f.closed and os.path.samestat(os.fstat(self.f.fileno()),self.t.log.stat()))
        return True
def choose(g,records):
    need(g['scope']=='AutoBot-nuPlan-heldout-multi-entry-2' and g['operator']=='Research10')
    need(all(type(g[k]) is str and re.fullmatch('[0-9a-f]{64}',g[k]) for k in ('identity','run','release_sha','config_sha')))
    need(g['identity']!=g['run'] and re.fullmatch('[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}',g['boot_id']))
    need(g['boot_id']=='a11acd87-d3ec-4314-b818-3d5377592b66')
    need(type(g['clock_tolerance_s']) is int and g['clock_tolerance_s']>=0)
    p=g['schedule']
    need(set(p)==set('branch mount_sha review_sha valid_until ram_bytes gpu_mib evo_bytes home_bytes cpu_min effective_home effective_evo'.split()))
    need(p['branch'] in ('A','C') and [g['config_sha'],g['release_sha']]==records[p['branch']])
    need(all(type(p[k]) is int and p[k]>0 for k in ('ram_bytes','gpu_mib','evo_bytes','home_bytes','cpu_min','effective_home','effective_evo')))
    need(p['ram_bytes']>=24*2**30 and p['evo_bytes']>=70000000000 and p['gpu_mib']>=8192)
    need(p['effective_home']>=p['home_bytes'] and p['effective_evo']>=p['evo_bytes'])
    need(datetime.fromisoformat(p['valid_until'])>datetime.now().astimezone())
    need(set(g['evidence'])==set('operator origin review mounts site slot'.split()))
    for key,(rel,h) in g['evidence'].items():
        need(checked(safe(rel),h))
        if key in ('review','mounts'):need(h==p['review_sha' if key=='review' else 'mount_sha'])
    need(g['sole'] is True and g['unspent'] is True and g['pending']==[] and g['slot']=='Q6')
    closure=g['desktop']
    for path in [D/'supervisor30.py',Path(__file__).resolve(),D/'verify_cold30_r2.py',Q/'site30/path_delta30_r2/dispatch_path30.py',U/'exchange30.py',U/'relay30.py',*(U/'site/custody30').glob('*.py')]:
        need(path.relative_to(T).as_posix() in closure)
    for rel,h in closure.items():checked(safe(rel),h)
class Capture:
    def __init__(self,stream,f):self.stream,self.f=stream,f
    def read(self,n):
        b=self.stream.read(n)
        need(self.f.write(b)==len(b))
        return b
def drive(ops,g,db,mod):
    # Same host, policy, client and numbered log as ssh_log, binary duplex instead of subprocess.run(input=...).
    spec=importlib.util.spec_from_file_location('ssh_log',LEG/'ssh_log.py')
    policy=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(policy)
    COMMAND=fixed_command()
    need(HOST in policy.HOSTS and not policy.DENY.search(COMMAND) and not policy.RM.search(COMMAND))
    n=sum(x.is_dir() for x in policy.LOG.iterdir())+1
    folder=policy.LOG/(f'{n:04d}_'+HOST)
    folder.mkdir()
    exact(folder/'request.txt',COMMAND.encode())
    meta=dict(n=n,host=HOST,start=now(),request_sha256=sha(COMMAND.encode()))
    command=[str(SSH),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
             '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@'+HOST,COMMAND]
    target,err=folder/'stdout.txt',folder/'stderr.txt'
    proc=None
    try:
        with target.open('xb') as out, err.open('xb') as se:
            proc=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=se)
            try:
                station=mod.Station(ops.t,db,g,proc,ops)
                rx=Capture(proc.stdout,out)
                result=station.serve(rx,proc.stdin)
                proc.stdin.close()
                need(rx.read(1)==b'')
                need(proc.wait()==0)
            finally:
                if not proc.stdin.closed:proc.stdin.close()
                proc.stdout.close()
                proc.wait()
    finally:
        meta.update(end=now(),rc=proc.returncode if proc else 'no client',stdout_sha256=sha(target.read_bytes()),stderr_sha256=sha(err.read_bytes()))
        exact(folder/'meta.json',json.dumps(meta,indent=1).encode())
        with (policy.LOG/'index.jsonl').open('a',encoding='utf8') as f:
            f.write(json.dumps(meta)+'\n');f.flush();os.fsync(f.fileno())
        print('SSH journal',n,meta['rc'])
    need(err.stat().st_size==0)
    station.finish(result)
    print('original administrative closure',result[0])
def main(pin):
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and os.name=='posix')
    os.umask(0o077)
    os.environ['TZ']='Asia/Taipei'
    time.tzset()
    roots,records=provenance()
    g=load_checked(S/'admission.json',pin)
    choose(g,records)
    sys.path[:0]=list(map(str,(U,U/'site',Q/'ac2',D)))
    import supervisor30 as mod
    from authority30 import approval
    log=T/'cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md'
    path=S/'external.sqlite'
    with log.open('rb') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        before=f.read()
        ops=Ops(pin,roots,f)
        ctx=ops.t=NS(log=log,before=before,owner=(D/'OWNER.txt').read_bytes(),request=(D/'REQUEST.txt').read_bytes(),
            manifest=(Q/'ac2.tsv').read_bytes(),reader=Q/'ac2/ho_reader.py',tool=T/'cl1005_multi_object_autobot_dev/heldout_port/code/launch/ho_access_log.py',work=S/'Q6-CL1330-a01')
        ops.reader_pin=approval(ctx.owner,ctx.request,before,ctx.manifest)['ho_reader.py']
        ops.tool_ok()
        checked(path,ZERO)
        db=sqlite3.connect(path.as_uri()+'?mode=rw',uri=True,isolation_level='IMMEDIATE')
        try:
            db.executescript('PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;')
            need(ops.authorized())
            ctx.work.mkdir(mode=0o700)
            exact(ctx.work/'approval.sha256',pin.encode())
            drive(ops,g,db,mod)
        finally:db.close()
if __name__=='__main__':
    _,pin=sys.argv
    main(pin)
