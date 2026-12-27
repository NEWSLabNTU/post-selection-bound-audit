"""Original PC dispatch boundary for the authenticated 241 process. No grant generator.
Load this file by its externally verified digest before the package. No CLI.
The PC original operator must supply the independently authenticated envelope digest.
"""
import csv,io,json,os,sys,time,stat,hashlib,importlib,re
from pathlib import Path
from types import SimpleNamespace as NS
HOME=Path('/home/thsxw')
RUN='WF-MAIN-CL1313-a01'
OWNER='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
P7='43e386983d1903321143ff33bb1ec913ab37adec7745a00c7fde7a5f3584409c'
AUTH=HOME/(RUN+'.grant.json')
AUTHORITY=None
def need(x):
    if not x:raise ValueError('original release hold')
def wire(v):return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def sha(v):return hashlib.sha256(v).hexdigest()
def exact(p,h):
    need(p.resolve(strict=True)==p and re.fullmatch('[0-9a-f]{64}',h) and len(set(h))>1)
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o600)
    raw=p.read_bytes()
    need(sha(raw)==h)
    return raw

def validate(envelope,now):
    grant=json.loads(exact(AUTH,envelope))
    need(grant['operator']==OWNER and grant['run']==RUN and grant['attempt']==1)
    need(grant['status']=='ACTIVE_ONCE' and grant['role']=='first_read_W3_12b')
    need(grant['host']=='newslab-server-241' and grant['uid']==os.getuid()==os.geteuid()==1000090)
    need(grant['valid_from_ns']<=now<grant['expires_ns'])
    need(grant['units']==['WF-MAIN-CL1313-%02d-a01'%i for i in (6,7,8)])
    need(grant['additional_purposes']==[] and grant['downstream_release'] is False)
    plan=grant['plan']
    base=Path(plan['code_root'])
    need(base.parent==HOME and base.resolve(strict=True)==base==Path.cwd())
    need(stat.S_IMODE(base.stat().st_mode)==0o700 and base.stat().st_uid==os.getuid())
    need(grant['plan_sha']==sha(wire(plan)))
    need(grant['package'].isidentifier())
    # Exact private deployment only. No shadow modules or stale bytecode.
    allowed=set(plan['code'])
    dirs={str(d) for k in allowed for d in Path(k).parents if str(d)!='.'}
    need(all(not Path(k).is_absolute() and '..' not in Path(k).parts for k in allowed))
    for d in dirs:
        p=base/d
        need(p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and stat.S_IMODE(p.stat().st_mode)==0o700)
    need({p.relative_to(base).as_posix() for p in base.rglob('*')}==allowed|dirs)
    for k,h in plan['code'].items():exact(base/k,h)
    need(len(allowed)>0 and plan['code'][grant['package']+'/original_release.py']==sha(Path(__file__).read_bytes()))
    v=plan['evidence']
    need(v['root39']==P7)
    rows=list(csv.DictReader(io.StringIO(exact(base/'admin/ADMIN39.tsv',P7).decode('utf-8-sig')),delimiter='\t'))
    need(len(rows)==len({(r['seed'],r['segment'],r['original_console']) for r in rows})==39)
    need(all(r['rc']=='0' and r['sealed']=='True' for r in rows))
    need(plan['p7']==[r['seal_printed_sha256'] for r in rows])
    need(all(sum(int(r['seed'])==s for r in rows)==13 for s in (6,7,8)))
    for s in (6,7,8):
        row,=[r for r in rows if int(r['seed'])==s and r['segment']=='actions']
        need(row['seal_printed_sha256']==grant['full_actions'][str(20261000+s)])
    # These are adjudicated records of the authentic original PC issuer, never a
    # decision inferred from the scientific packages or from a locally chosen file.
    need(grant['A']==dict(decision='APPROVED',scope='freeze_three',record=v['final_freeze'],reads=plan['reads']))
    need(grant['B']==dict(decision='APPROVED',scope='first_read_W3_12b',record=v['owner_main'],
          table_use=v['owner_use'],seeds=[20261006,20261007,20261008],attempt=1))
    need(grant['verified']==dict(evidence=v,priority=plan['o_priority'],p7=plan['p7'],
        wait=plan['o_wait'],o_pins=plan['o_pins'],code=sha(wire(plan['code']))))
    need(grant['checks']=={k:True for k in ('owner_text','freeze_effective','positive','originals',
        'eligibility_scope','independent','resources','isolation','sole_unused','private_custody','timing')})
    return grant

def install(envelope,dispatch_pid,dispatch_parent):
    global AUTHORITY
    need(AUTHORITY is None)
    g=validate(envelope,time.time_ns())
    need(dispatch_pid>1 and dispatch_parent>1)
    need((os.getpid(),os.getppid())==(dispatch_pid,dispatch_parent) or os.getppid()==dispatch_pid)
    AUTHORITY=NS(pin=envelope,dispatch=dispatch_pid,outer=dispatch_parent,grant=g,used=False)
    return g

def verify_original(plan,pin,pid,ppid,now):
    z=AUTHORITY
    need(z is not None and not z.used and pid==os.getpid() and ppid==os.getppid())
    z.used=True
    need((pid==z.dispatch and ppid==z.outer) or (pid!=z.dispatch and ppid==z.dispatch))
    need(z.grant==validate(z.pin,now) and z.grant['plan_sha']==pin==sha(wire(plan)))
    need(plan==z.grant['plan'] and __name__==z.grant['package']+'.original_release')
    return True

def dispatch(envelope):
    # Executed only by the original authenticated wrapper, in the reviewed
    # interpreter via an exact file loader, before importing the package.
    g=install(envelope,os.getpid(),os.getppid())
    package=g['package']
    need(package not in sys.modules and __name__==package+'.original_release')
    need(sys.modules[__name__].__dict__ is globals())
    sys.path.insert(0,str(Path.cwd()))
    return importlib.import_module(package+'.launch').main(g['plan'])
