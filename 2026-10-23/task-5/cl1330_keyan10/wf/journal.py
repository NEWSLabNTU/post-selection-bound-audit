"""Local-only CL1303 successor. Never export a shared-log byte, ordinal or hash."""
import ctypes,datetime,hashlib,json,os,re,subprocess,sys,time
from pathlib import Path as P
from contextlib import contextmanager
from decimal import Decimal
D=P(__file__).resolve().parent
T=D.parents[1]
C=T/'cl1303_custody_local_only'
ROOT=C/'WF241_CL1330'
LOG=T/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
PC='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
EXEC='01a26fb5-7104-7da0-8102-6bb476b7b4fa'
ORDER='a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22'
def need(ok):
    if not ok: raise ValueError('HOLD')
def H(b):return hashlib.sha256(b).hexdigest()
def enc(v):return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def now():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(p.read_bytes()==b)
    return H(b)
def read(p):return json.loads(p.read_bytes())
def signal():
    chk=C/'successor_check.py'
    need(H(chk.read_bytes())=='176d2df3ec1ecb41269b37b6c60f376497bba089051fe8b1e701035f0c7134b4')
    got=subprocess.check_output([sys.executable,'-IB',str(chk)],stderr=subprocess.PIPE,timeout=10)
    need(got.decode().strip()==H((C/'OLD_CL1303_RELEASE_r2.json').read_bytes()))
def incumbent():
    x=read(C/'CONFIRMED_CL1303_CUSTODY.json')
    need(x['incumbent']==PC and x['localOnly'] is True and len(x['checks'])==10 and all(v is True for v in x['checks'].values()))
    need(len(x['proofs'])==3)
    for item in x['proofs']:need(H(P(item['path']).read_bytes())==item['sha256'].lower())
    acl=r"$me=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value;foreach($ace in (Get-Acl -LiteralPath '.').Access){if($ace.AccessControlType -eq 'Allow' -and $ace.IdentityReference.Translate([Security.Principal.SecurityIdentifier]).Value -notin @($me,'S-1-5-18')){exit 1}}"
    subprocess.run(['pwsh.exe','-NoProfile','-NonInteractive','-Command',"$ErrorActionPreference='Stop';"+acl],cwd=C,capture_output=True,check=True,timeout=12)
    return read(C/'NEW_CL1303_RECONCILIATION.json')
@contextmanager
def exclusive(path,write):
    import msvcrt
    from ctypes import wintypes as w
    fn=ctypes.WinDLL('kernel32',use_last_error=True).CreateFileW
    fn.argtypes=[w.LPCWSTR,w.DWORD,w.DWORD,w.LPVOID,w.DWORD,w.DWORD,w.HANDLE]
    fn.restype=w.HANDLE
    handle=fn(str(path),0xc0000000 if write else 0x80000000,0,None,3,0x80,None)
    need(handle!=ctypes.c_void_p(-1).value)
    fd=msvcrt.open_osfhandle(handle,os.O_BINARY|(os.O_RDWR if write else os.O_RDONLY))
    with os.fdopen(fd,'r+b' if write else 'rb',buffering=0) as f:yield f
def maximum(b):
    hits=re.findall(r'(?m)^##[ \t]+(?:第[ \t]*|#)?(\d+(?:\.\d+)?)(?:[ \t]*(?:-|~|–|—|至|到|～)[ \t]*(\d+(?:\.\d+)?))?',b.decode('utf-8-sig'))
    return max(Decimal(u) for pair in hits for u in pair if u)
def check(b,proof):
    n=proof['afterLen']
    need(len(b)==n and H(b)==proof['afterSha256'].lower() and maximum(b)==Decimal(str(proof['afterLast'])))
def prior(seed,what):
    last=incumbent()
    for i in range(20261006,seed+1):
        for event in ('pre','outcome'):
            if (i,event)==(seed,what):return last
            path=ROOT/('wf%d_a01'%i)/(event+'.verified')
            z=read(path)
            need(z['before']==last['afterSha256'].lower() and z['event']==event and z['seed']==i)
            last=z
    raise ValueError('sequence')
def inspect_only(seed,what):
    last=prior(seed,what)
    signal()
    with exclusive(LOG,False) as f:check(f.read(),last)
def text(seed,event,n,pre,h5,outcome):
    attempt='wf%d_a01'%seed
    scope=(f'Wayformer nuPlan CL1330 · {attempt} · seed {seed} · dev / scoring · 241 GPU0 · P_diff CUDA\n'
           f'陆一铭批准 2026-12-20T19:53:49.264+08:00，cl1330_keyan10/wf/OWNER_WF241.md SHA256 {ORDER}，申请第1–4项。\n'
           f'科研（10）保管 {PC}，执行 {EXEC}，关联预记 {pre}，开发 H5 {h5}。\n'
           '遵守盲拟合，不查看标签、窗口、预测或封存策略，仅核准行政证与公开回执。禁止重试。\n')
    if event=='pre':
        title='预约'
        detail='仅预约首次尝试，计划一个读取器生命周期，2915 独立开发窗各取一次，进程内复用。尚不计启动或访问。'
    else:
        title='关联结账'
        detail=outcome
    return (f'\n\n## 第 {n} 号 · {title} · {now()}\n'+scope+detail+'\n').encode()
def append(seed,event,pre,h5,outcome=None):
    last=prior(seed,event)
    folder=ROOT/('wf%d_a01'%seed)
    t0=time.monotonic()
    signal()
    with exclusive(LOG,True) as f:
        b=f.read()
        check(b,last)
        n=int(maximum(b))+1
        delta=text(seed,event,n,pre,h5,outcome)
        need(pre.encode() not in b if event=='pre' else b.count(pre.encode())==1)
        after=b+delta
        need(maximum(after)==n)
        info=dict(before=H(b),afterLen=len(after),afterSha256=H(after),afterLast=n,event=event,seed=seed,
                  at=now(),delta=H(delta),pre=pre)
        put(folder/(event+'.intent'),enc(info))
        need(f.tell()==os.fstat(f.fileno()).st_size==len(b) and time.monotonic()-t0<15)
        need(f.write(delta)==len(delta))
        f.flush()
        os.fsync(f.fileno())
    need(time.monotonic()-t0<60)
    t0=time.monotonic()
    signal()
    with exclusive(LOG,False) as f:
        body=f.read()
        need(body==after)
        check(body,info)
    need(time.monotonic()-t0<60)
    put(folder/(event+'.verified'),enc(info))
if __name__=='__main__':
    try:
        inspect_only(20261006,'pre')
        print('Custody, exclusive read, preservation and succession verified. No mutation.')
    except Exception as exc:
        import traceback
        print('HOLD',type(exc).__name__,[v.lineno for v in traceback.extract_tb(exc.__traceback__)])
        sys.exit(1)
