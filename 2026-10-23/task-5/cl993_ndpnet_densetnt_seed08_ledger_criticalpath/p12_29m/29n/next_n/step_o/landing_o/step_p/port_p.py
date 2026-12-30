"""Original owner / 29P. No CLI or credential source. The sole real path is on_shift.
Caller authenticates the current dispatch and the independent protected attachment,
current rights, no withdrawal, slot, locks, approved code and allocator projection.
All inputs, exceptions and raw streams stay in custody. No public tracebacks.
"""
import contextlib, datetime, hashlib, io, json, re, subprocess, sys, time
from pathlib import Path
D=Path(__file__).resolve().parent
O=D.parents[1]
T=D.parents[6]
FILES='60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c'
ATTEMPT='P12_DT_29P01'
DOMAIN='P12_DT_29O_AUDIT01'
PURPOSE='control-supervise'
EXPECTED=('DenseTNT',PURPOSE,ATTEMPT,DOMAIN,2)
TIMEOUT=172800
WALL=86400
MAX_BYTES=64<<20
MAX_INODES=64
PAGE='DT_CONTROL_ACCESS_P.md'
ACK='CLAIMS_DT_CONTROL_ACCESS_P.txt'
def need(test,k):
    if not test:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def file(p,h):
    need(p.resolve()==p and p.is_file(),'location')
    b=p.read_bytes()
    need(sha(b)==h,'software')
    return b
def code():
    manifest=json.loads(file(D/'software_p.json',FILES))
    need(len(manifest)==25 and len(set(v for v,h in manifest))==25,'manifest')
    for v,h in manifest:file(T/v,h)
    return {Path(v).name:h for v,h in manifest}
pins=code()
sys.path[:0]=[str(O/'install_ready'),str(O/'junction_o')]
import contact_o as z, fit_junction as k
need(Path(z.__file__)==O/'install_ready'/'contact_o.py' and
     Path(k.__file__)==O/'junction_o'/'fit_junction.py','modules')
x,p,j=z.x,z.p,z.j
dt=k.dt
need(dt.j is j and j.DOMAIN==DOMAIN and j.BASE==pins['ssh_log.py'],'journal')
def index():
    key=j.key(2,ATTEMPT,PURPOSE)
    need(dt.outgoing(key)==EXPECTED,'index')
    return key

# The trusted holder supplies the public order and pins separately, directly
# from the current assignment. It supplies the private pins out of band.
def page(doc,proof,pin,rc):
    need(type(doc) is type(proof) is bytes and sha(doc)==pin and sha(proof)==rc,'papers')
    lines=proof.decode('utf-8-sig').splitlines()
    need(len(lines)>=3 and lines[-1]=='RESULT: PASS' and
         lines[1]=='draft sha256 after fill: '+pin,'receipt')
    return doc.decode('utf-8-sig').split(chr(96)*3+'claims',1)[0]
def line(text,label,fields):
    rows=[s.strip().split() for s in text.splitlines() if s.strip().startswith(label+' ')]
    need(len(rows)==1 and len(rows[0])>=1+fields and
         all(re.fullmatch(r'(?:\[C[0-9]+\])+[。.]?',s) for s in rows[0][fields+1:]),'unique')
    return rows[0][1:1+fields]
def slot(release):
    text=page(release['doc'],release['proof'],release['order_pin'],release['proof_pin'])
    need(all(j.digest(release[f]) for f in ('entry_pin','annex_pin','ack_pin','request_pin')),'pins')
    need(sha(Path(__file__).read_bytes())==release['entry_pin'],'self')
    parts=line(text,'DT29P_SLOT',8)
    need(parts[:6]==[*EXPECTED[:4],'2',str(TIMEOUT)],'business')
    need(all(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00',s) for s in parts[6:]),'time')
    need(line(text,'DT29P_CODE',3)==[release['entry_pin'],FILES,j.BASE],'code')
    lo,hi=(datetime.datetime.fromisoformat(s) for s in parts[6:])
    need(lo<hi,'slot')
    return int(lo.timestamp())*10**9,int(hi.timestamp())*10**9
def window(bounds,echo,ns):
    low,high=bounds
    need(low<=ns<high,'slot-time')
    row=echo['row']
    need(type(row) is tuple and row[:3]==('DenseTNT',WALL,32<<30) and
         row[3]<=echo['admitted_ns']<=ns<row[4] and ns<=echo['last_check_ns']
         and echo['last_check_ns']+WALL*10**9<=echo['expires_ns'],'term')

def _prior(root,user):
    # Match the unique completed software prefix. The old issue entry is never called.
    names={'ssh_log','ssh_log.py','prepared.json','INSTALL_29O.sh','issued1.json',
           'registration1.json','wait1.json','retained1.json','outer1.out','outer1.err'}
    need({v.name for v in root.iterdir()}==names,'occupied')
    groups,raw_index=x.history(root/'ssh_log',user,1)
    need(x.read(root,user,'outer1.err')==b'','installation-stderr')
    first={v:x.read(root,user,v+'1.json') for v in ('issued','registration','wait','retained')}
    first['receipt']=groups[0]['stdout.txt']
    dt.bridge.installation(**first)
    stored=json.loads(first['retained'])
    need(stored['evidence']==j.logs(groups,raw_index,[x.read(root,user,'INSTALL_29O.sh')],0),'prefix')
    return first

def _prepare(first,terms,now):
    # terms are the protected resolution of the committed allocation, including
    # its independent echo and separately authorized canonical bytes.
    need(type(terms) is dict and set(terms)==set(
        'choice echo python_pin grant approved control_pin frsize other_bytes other_inodes'.split()),'terms')
    # Suppress diagnostic prints of the pinned software helpers within this domain.
    with contextlib.redirect_stdout(io.StringIO()):
        cmd=k.check_and_render(ceiling_bytes=MAX_BYTES,ceiling_nodes=MAX_INODES,
                               prior=first,now_ns=now,**terms)
    need(type(cmd) is bytes and cmd.isascii() and b'\r' not in cmd and
         cmd.count(b'\nexec ')==1 and cmd.endswith(
           (' --supervise '+terms['control_pin']+'\n').encode('ascii')),'single-body')
    return cmd

def _binding(cmd,first,terms,entry_pin):
    return j.wire(dict(key=index(),entry=entry_pin,modules=FILES,host=j.HOST,wrapper=j.BASE,
        timeout=TIMEOUT,request=sha(cmd),control=terms['control_pin'],python=terms['python_pin'],
        grant=terms['grant'],software=sha(first['receipt']),echo=terms['echo'],
        costs=[terms['frsize'],terms['other_bytes'],terms['other_inodes'],MAX_BYTES,MAX_INODES]))

def _annex(root,user,release,body):
    # Read only the separately reviewed business attachment inside existing custody.
    # This code does not create the attachment or the example registration.
    section=root.with_name(root.name+'_support')
    with p.held(section,user):
        with p.held(section/PAGE,user,False),x.inherited(section/ACK,user,False):
            raw=(section/PAGE).read_bytes()
            rc=(section/ACK).read_bytes()
    scope=page(raw,rc,release['annex_pin'],release['ack_pin'])
    need(line(scope,'DT29P_BIND',2)==[sha(body),release['request_pin']],'private-binding')
    for path,digest in [(D/'port_p.py',release['entry_pin']),(root/'ssh_log.py',j.BASE),
                        (O/'custody_o.py',pins['custody_o.py']),
                        (O/'junction_o'/'fit_junction.py',pins['fit_junction.py'])]:
        role=' | exec | T5\\'+str(path.relative_to(T))+' | '+digest
        need(sum(s.endswith(role) for s in raw.decode('utf-8-sig').splitlines())==1,'access-role')
        file(path,digest)
    actual='T5\\'+str((root/'CONTROL_AND_RUN.sh').relative_to(T))
    need(line(scope,'DT29P_TARGET',1)==[actual],'target')
    return j.wire(dict(order=release['order_pin'],claims=release['proof_pin'],
        annex=sha(raw),annex_claims=sha(rc),binding=json.loads(body)))

def for_private_review(*,terms):
    """Only within independently authorized preflight custody. No writing, issuance or transport.
    Return the actual candidate bytes and binding to the same holder for separate review.
    """
    z.flags()
    with x.locked() as (root,user):
        first=_prior(root,user)
        cmd=_prepare(first,terms,time.time_ns())
        return cmd,_binding(cmd,first,terms,sha(Path(__file__).read_bytes()))

def _locked(root,user,terms,release,bounds):
    first=_prior(root,user)
    now=time.time_ns()
    window(bounds,terms['echo'],now)
    cmd=_prepare(first,terms,now)
    need(sha(cmd)==release['request_pin'],'independent-request')
    binding=_binding(cmd,first,terms,release['entry_pin'])
    registration=_annex(root,user,release,binding)
    need(code()==pins,'software-set')
    argv=(sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',
          str(root/'CONTROL_AND_RUN.sh'),'--timeout',str(TIMEOUT))
    window(bounds,terms['echo'],time.time_ns())
    with x.before(root,user,number=2,purpose=PURPOSE,attempt=ATTEMPT,authorized_key=index(),
                  release_pin=release['order_pin'],request=cmd,expected_pin=release['request_pin'],
                  timeout=TIMEOUT) as original:
        need(original==argv,'original-wrapper')
        p.write(root/'registration2.json',registration,user)
        # Recheck admission and identical bindings immediately before the sole foreground call.
        need(_binding(cmd,first,terms,release['entry_pin'])==binding and
             x.read(root,user,'registration2.json')==registration,'registered')
        window(bounds,terms['echo'],time.time_ns())
        try:
            result=subprocess.run(original,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE,check=False,shell=False)
        except BaseException:
            p.write(root/'unresolved2.json',b'{"state":"unknown"}',user)
            raise
        for name,b in (('outer2.out',result.stdout),('outer2.err',result.stderr)):
            p.write(root/name,b,user)
        local,last=x.after(root,user,number=2,outer=result.returncode)
        need(result.returncode==0 and result.stderr==b'' and last['exit']==0 and
             dt.outgoing(local)==EXPECTED and
             x.read(root,user,'outer2.out')==result.stdout and
             x.read(root,user,'outer2.err')==result.stderr and
             x.read(root,user,'registration2.json')==registration,'retained')
    # The true business wait and complete two-entry journal still do not close the cell.
    return EXPECTED,'PRIVATE_RECONCILIATION_REQUIRED'

def on_shift(*,terms,release):
    """Original owner with authenticated current instruction only. No alternate
    command, destination, permit callback, return collector or clock parameter.
    Upstream keeps the same-generation lock through commitment, checks current
    authority, rights, observer and no competing or withdrawn use. Do not retry.
    """
    z.flags()
    bounds=slot(release)
    with x.locked() as (root,user):
        return _locked(root,user,terms,release,bounds)
