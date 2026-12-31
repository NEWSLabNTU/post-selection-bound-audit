"""Original owner / 29P. No CLI or credential source. The sole real path is on_shift.
Caller authenticates the current dispatch and the independent protected attachment,
current rights, no withdrawal, slot, locks, approved code and allocator projection.
All inputs, exceptions and raw streams stay in custody. No public tracebacks.
"""
import contextlib, datetime, hashlib, io, json, re, subprocess, sys, time
from pathlib import Path
D=Path(__file__).resolve().parent
O=D.parents[1]
T=D.parents[11]
FILES='38b993eb50629a272433bc011d3142b7f32e1d86866b316d8431c6a013198d64'
ATTEMPT='P12_DT_31B01'
DOMAIN='P12_DT_31B_AUDIT01'
PURPOSE='control-supervise'
EXPECTED=('DenseTNT',PURPOSE,ATTEMPT,DOMAIN,2)
TIMEOUT=172800
WALL=86400
MAX_BYTES=64<<20
MAX_INODES=64
PAGE='DT_CONTROL_ACCESS_31B1_r2.md'
ACK='CLAIMS_DT_CONTROL_ACCESS_31B1_r2.txt'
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
    # The original control, grant, execution identity and original admission checks remain bound.
    need(release['order_pin']=='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22' and
         release['proof_pin']=='26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb' and
         release['entry_pin']=='90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e','original')
    file(D/'port_31b.py',release['entry_pin'])
    pc=release['pc']
    need(set(pc)=={'doc','proof','order_pin','proof_pin','entry_pin'} and
         all(j.digest(pc[k]) for k in ('order_pin','proof_pin','entry_pin')),'pc-roles')
    local=page(pc['doc'],pc['proof'],pc['order_pin'],pc['proof_pin'])
    need(pc['order_pin']!=release['order_pin'] and
         line(local,'DT31B1_PC',5)==[release['order_pin'],release['entry_pin'],pc['entry_pin'],PAGE,ACK],'pc-authority')
    need(Path(__file__)==D/'port_31b_r2.py' and sha(Path(__file__).read_bytes())==pc['entry_pin'],'self')
    parts=line(text,'DT31B1_SLOT',8)
    need(parts[:6]==[*EXPECTED[:4],'2',str(TIMEOUT)],'business')
    need(all(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00',s) for s in parts[6:]),'time')
    need(line(text,'DT31B1_CODE',3)==[release['entry_pin'],FILES,j.BASE],'code')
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
    names={'ssh_log','ssh_log.py','prepared.json','INSTALL_31B1.sh','issued1.json',
           'registration1.json','wait1.json','retained1.json','outer1.out','outer1.err'}
    need({v.name for v in root.iterdir()}==names,'occupied')
    groups,raw_index=x.history(root/'ssh_log',user,1)
    need(x.read(root,user,'outer1.err')==b'','installation-stderr')
    first={v:x.read(root,user,v+'1.json') for v in ('issued','registration','wait','retained')}
    first['receipt']=groups[0]['stdout.txt']
    dt.bridge.installation(**first)
    stored=json.loads(first['retained'])
    need(stored['evidence']==j.logs(groups,raw_index,[x.read(root,user,'INSTALL_31B1.sh')],0),'prefix')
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
    with p.held(section,user),p.held(section/'business31b',user):
        old=section/'business31b'
        need(x.read(old,user,'ordered_binding.json')==body and
             sha(x.read(old,user,'reviewed_command.sh'))==release['request_pin'] and
             sha(x.read(old,user,'approved_control.json'))==json.loads(body)['control'],'same-request')
        with p.held(section/PAGE,user,False),x.inherited(section/ACK,user,False):
            raw=(section/PAGE).read_bytes()
            rc=(section/ACK).read_bytes()
    scope=page(raw,rc,release['annex_pin'],release['ack_pin'])
    need(line(scope,'DT31B1_BIND',2)==[sha(body),release['request_pin']],'private-binding')
    need(line(scope,'DT31B1_PC_PROOF',2)==[release['pc']['order_pin'],release['pc']['proof_pin']],'annex-amendment')
    for path,digest in [(D/'port_31b_r2.py',release['pc']['entry_pin']),(D/'port_31b.py',release['entry_pin']),(root/'ssh_log.py',j.BASE),
                        (O/'custody_o.py',pins['custody_o.py']),
                        (O/'junction_o'/'fit_junction.py',pins['fit_junction.py'])]:
        role=' | exec | T5\\'+str(path.relative_to(T))+' | '+digest
        need(sum(s.endswith(role) for s in raw.decode('utf-8-sig').splitlines())==1,'access-role')
        file(path,digest)
    actual='T5\\'+str((root/'CONTROL_AND_RUN.sh').relative_to(T))
    need(line(scope,'DT31B1_TARGET',1)==[actual],'target')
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

class DiagnosticStop(ValueError):
    """Terminal failure only. Never treat this exception as a receipt or retry."""
    def __init__(self,phase,category):
        super().__init__('terminal-failure')
        self.phase=phase
        self.category=category

def _projection(raw_index,raw_error,request,outer):
    # Only after unchanged x.after has validated the two requests and raw hashes
    # through j.logs and stopped on the second non-zero exit.
    need(type(outer) is int and outer==0 and type(raw_error) is type(raw_index) is bytes,'wrapper')
    rows=raw_index.splitlines(keepends=True)
    need(len(rows)==2,'sequence')
    prev,rec=(json.loads(row) for row in rows)
    for n,obj,row in zip((1,2),(prev,rec),rows,strict=True):
        need(type(obj) is dict and set(obj)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split())
             and row==j.win((json.dumps(obj)+'\n').encode()) and type(obj['n']) is int and obj['n']==n
             and obj['host']==j.HOST and type(obj['rc']) is int and obj['rc']==n-1,'sequence')
    need(prev['request_sha256']==j.PIN and prev['stderr_sha256']==sha(b'')
         and rec['request_sha256']==sha(request)!=j.PIN and rec['stdout_sha256']==sha(b''),'binding')
    need(len(raw_error)<=128,'bytes')
    msg=json.loads(raw_error)
    need(type(msg) is dict and set(msg)=={'phase','category'}
         and type(msg['phase']) is type(msg['category']) is str,'fields')
    phase,category=msg['phase'],msg['category']
    need((phase in dt.e._PHASES and category in dt.e._CATEGORIES) or
         (phase=='supervisor' and category in ('unverified','unclaimed')),'enum')
    line=j.wire(msg)+b'\n'
    need(raw_error in (line,j.win(line)) and rec['stderr_sha256']==sha(line),'whole-frame')
    return phase,category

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
        try:
            local,last=x.after(root,user,number=2,outer=result.returncode)
        except ValueError as stopped:
            if stopped.args!=('inner-exit',):raise
            # No second remote call. Preserve the failure in full. Recheck only this
            # fresh, private PC wrapper index under the original lock. No old domain.
            try:
                index_path=root/'ssh_log'/'index.jsonl'
                with x.inherited(index_path,user,False):
                    brief=_projection(index_path.read_bytes(),result.stderr,cmd,result.returncode)
            except Exception:
                brief=('supervisor','unverified')
            raise DiagnosticStop(*brief) from stopped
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
    need(terms['grant']==release['order_pin'],'fixed-grant')
    with x.locked() as (root,user):
        return _locked(root,user,terms,release,bounds)
