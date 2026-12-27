set -eu
ulimit -c 0
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'WF_K2'
import hashlib,os,stat,math,socket,re,json,sys
from pathlib import Path
H=Path('/home/thsxw')
D=H/'WF_CPU_CALLBACK28'
S=H/'WF_CPU_CL1328/state'
R=H/'WF-MAIN-CL1313-a01'
A=H/(R.name+'.server23')
SEEDS=(20261006,20261007,20261008)
FIELDS=tuple('alignment_'+mode+'_'+item for mode in ('raw','abstain')
             for item in ('D','U1','U32','Uall','U1_minus_D','U32_minus_U1','Uall_minus_U32'))
CLOSED='2ad99ea36df77f4d823d0faaea48f5b9a98ec30ef558a555a94eb2dbbbfd6d13'
REC='cdd0a20959f65dfdac442fd759d681a1da78f11c15f197e99f40ca0bff4aedd2'
ENV='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8'
USE='22b3edc704ac618c0c4629387306eacab03aaa9e5b67863245806a4069e35540'
def need(v):
    if not v:raise ValueError()
def num(v):return type(v) in (int,float) and math.isfinite(v)
def zero(v):return type(v) is int and v==0
def pairs(rows):
    need(type(rows)==list and all(type(p)==list and len(p)==2 for p in rows))
    d=dict(rows)
    need(len(d)==len(rows))
    return d
def metric(d):
    if d is None:return dict(n=None,mean=None,ci95=None,state='absent')
    row=pairs(d)
    n=row['n']
    need(type(n) is int and 0<=n<=5858)
    m=row.get('mean')
    ci=row.get('ci95')
    need(m is None or num(m))
    if ci is not None:need(type(ci)==list and len(ci)==2 and all(map(num,ci)) and ci[0]<=ci[1])
    if n==0:need(m is ci is None)
    if n<=4:need(ci is None)
    state=('no_support' if not n else 'missing_mean' if m is None else 'ci_suppressed' if n<=4
           else 'missing_ci' if ci is None else 'present')
    return dict(n=n,mean=m,ci95=ci,state=state)
def project(core):
    need(type(core)==list and len(core)==3)
    gates,frozen=pairs(core[1]),pairs(core[2])
    need(set(gates)==set(SEEDS) and all(type(k) is int for k in gates))
    out={}
    for s in SEEDS:
        g=pairs(gates[s])
        need(set(g)=={'n','point','low','high','pass'} and type(g['n']) is int)
        need(all(g[k] is None or num(g[k]) for k in ('point','low','high')))
        need(g['pass'] is (num(g['high']) and g['high']<0))
        out[s]={'pass':g['pass']}
    ok={s for s in SEEDS if out[s]['pass']}
    need(set(frozen)==ok and all(type(k) is int for k in frozen))
    for s in ok:
        rows=pairs(frozen[s])
        out[s]['metrics']={k:metric(rows.get(k)) for k in FIELDS}
    return out
def private(p):
    t=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o700)
def read(p,pin=None):
    private(p.parent)
    t=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o600)
    if p==D/'outer.rc':
        need(t.st_nlink==2 and os.path.samestat(t,(D/'outer.wait').lstat()))
    else:need(t.st_nlink==1)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        def sig(a):return a.st_dev,a.st_ino,a.st_size,a.st_ctime_ns
        need(sig(t)==sig(os.fstat(f.fileno())))
        raw=f.read()
        need(len(raw)==t.st_size and sig(t)==sig(os.fstat(f.fileno()))==sig(p.lstat()))
    need(pin is None or hashlib.sha256(raw).hexdigest()==pin)
    if p==S/'CPU.recipient27':
        # Only authenticate the administrative link. Never decode the old summary.
        head,sep,_=raw.partition(b',"summary":')
        need(sep and raw.endswith(b',"use":"'+USE.encode()+b'"}\n'))
        raw=head+b'}'
    return json.loads(raw)
def collect():
    need(Path.cwd()==H and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    private(H)
    need(not any(os.path.lexists(p) for p in [A/'HOLD.json',R/'HOLD.json',S/'CPU.HOLD']))
    need(zero(read(D/'outer.rc')))
    start=read(D/'start')
    bound=read(D/'bound','ab9ddb6b073bf10dc5d588f1f179a0b57fe96070c3ca7e4d9beb9a2ee783530f')
    close=read(D/'closed',CLOSED)
    accept=read(S/'CPU.accept27','cf1b464af399dc1b52f19021b7a92fe84605609df3f5ac2a38a3d3e7c5356c72')
    end=read(S/'CPU.exit27')
    need(start['pid']==1688755 and start['envelope']==bound['commit']==close['envelope']==ENV)
    need(close['use']==accept['use']==bound['approved']['aggregate']==USE and close['recipient']==REC)
    need(zero(end['rc']) and start['at']<=accept['at']<=end['at']<=close['at'])
    v=read(S/'CPU.recipient27',REC)
    need(v['decision']==accept['decision'] and v['downstream_release'] is False)
    w=read(A/'internal_wait.json',v['internal_wait'])
    need(w['downstream_release'] is False and all(zero(w['waits'][k]) for k in ('outer_rc','shell_rc')))
    y=read(R/'internal.json',w['internal'])
    need(y['downstream_release'] is False and len(set(y['exits']))==len(y['exits'])==5)
    plan=prior=y['plan']
    pids=set()
    for i,s in enumerate((None,*SEEDS,None)):
        role='seed' if s else ('pool' if i else 'prelabel')
        root=R/('WF-MAIN-CL1313-%02d-a01'%(s%100) if s else role)
        x=read(root/'exit.json',y['exits'][i])
        wait=read(root/'wait.json',x['wait'])
        c=read(root/'commit.json',x['commit'])
        a=read(root/'start.json',c['start'])
        need(a['index']==i and a['previous']==c['previous']==prior and a['plan']==c['plan']==plan)
        need(zero(x['rc']) and zero(wait['rc']) and wait['start']==c['start'] and x['pid']==wait['pid']==c['pid'])
        need(c['pid'] not in pids and a['parent']==wait['parent']==c['parent'] and a['at']<=c['at']<=wait['at'])
        need(c['role']==role and c['seed']==s)
        pids.add(c['pid'])
        prior=y['exits'][i]
    pin=c['files']['CORE_PRIVATE.json']
    data=project(read(root/'private/CORE_PRIVATE.json',pin))
    need(all(data[s]['pass'] for s in SEEDS))
    return dict(run=R.name,unit='mm',slots=31,min_L=32,downstream_release=False,seeds=data,
                proof=dict(closed=CLOSED,recipient=REC,internal_wait=v['internal_wait'],internal=w['internal'],
                           exits=y['exits'],pool_commit=x['commit'],core=pin))
if __name__=='__main__':
    try:
        answer=json.dumps(collect(),sort_keys=True,allow_nan=False,separators=(',',':'))
    except BaseException:
        print('WF_K2_HOLD')
        sys.exit(41)
    print('WF_K2_INTERNAL',answer)
WF_K2
