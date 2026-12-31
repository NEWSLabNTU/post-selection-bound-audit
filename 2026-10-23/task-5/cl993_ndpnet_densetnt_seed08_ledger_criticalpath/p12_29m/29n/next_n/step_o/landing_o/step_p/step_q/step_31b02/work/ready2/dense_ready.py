"""Local joins only, inside the original custodian. No authority, lock, IO of
tickets or records, launch, release or added supervisor. See CONTROL_READY_DT_29O.
"""
from pathlib import Path
from hashlib import sha256
import sys, json

D=Path(__file__).resolve().parent
X=D.parent/'install_ready'
N=D.parent/'variant'
T=D.parents[10]
J=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py'
def need(v,k):
    if not v:raise ValueError(k)
def pinned(p,h):
    need(p.resolve()==p,'location')
    b=p.read_bytes()
    need(sha256(b).hexdigest()==h,'software')
    return b
pinned(J,'89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926')
pinned(X/'handoff_control_o.py','90615765ef802b7e6618ae628959417bfef505b5ec521b58c412e056fd209e1f')
sys.path[:0]=[str(J.parent),str(X)]
import desk_o as desk, handoff_control_o as bridge
need(Path(desk.__file__)==J and Path(bridge.__file__)==X/'handoff_control_o.py','origin')
r=bridge.build_clean.old
e=r.e
j=bridge.j
CELL='DenseTNT'
M=1<<20
DELTA={'interpreter','generation','cpu','admitted_ns','expires_ns','resources'}
MARKS=('start','claim','opened','returned','wait','administrative','failed','incomplete')
def model():
    a=json.loads(pinned(N/'REQUEST_DENSE_ENTRY_29N.json','aeafd0f95a5ff32ecdce1f1848591345bab3570980faa0a3c392d20cb9358b0b'))
    need(a['state']=='unissued' and a['issued'] is False and a['authority'] is None and
         a['outputs']==list(MARKS) and a['template']['grant'] is None,'template')
    return a['template']

def rounded(n,b):return (n+b-1)//b*b

def increment(*,frsize,other_bytes,other_inodes):
    """Conservative offer to the allocator, not a sample. Include all other
    outstanding on-volume growth (including metadata over one directory block)
    in other_bytes/inodes. Do not rebook costs reflected by the current sample.
    """
    need(e.positive(frsize) and e.positive(other_bytes,True) and e.positive(other_inodes,True),'charge')
    b=max(4096,frsize)
    scratch=rounded(M,b)+len(MARKS)*rounded(M-1,b)+b+other_bytes
    return dict(scratch=scratch,inodes=2+len(MARKS)+other_inodes)

def canonical(*,choice,echo,now_ns,python_pin,grant):
    """Unsigned candidate for the original issuer in memory. echo comes from
    the independent committed row. Neither a hash nor constructing bytes approves it.
    Use desk here and at selection, not two different imports of the dataclasses.
    """
    need(type(echo) is dict and type(choice) is tuple and len(choice)==3,'selection')
    s,group,alloc=choice
    need(tuple(s.cpu_ids)==e.CPUS==(10,11,12,13,14,15) and len(group)==1 and
         group[0].cell==CELL and group[0].cpu==10 and group[0].threads==16 and
         s.spare_microcores==6000000 and s.spare_tasks==16,'exclusive-six')
    need(type(alloc) is dict and CELL in alloc and e.raw(echo)==e.raw(alloc[CELL]),'echo')
    delta=desk.dense_delta(choice,echo,now_ns,python_pin)
    unit,=[o for o in group if o.cell==CELL]
    expected=dict(row=(CELL,desk.U.SECONDS,desk.U.TREE,s.sample['end_ns'],s.admit_until_ns),
                  placement=s.placement,ref=unit.ref,last_check_ns=unit.last_check_ns,
                  **{k:v for k,v in delta.items() if k!='interpreter'})
    need(e.raw(expected)==e.raw(echo),'projection')
    a=model()
    need(set(delta)==DELTA and set(delta['resources'])==set(a['resources']) and
         all(v is None or delta['resources'][k]==v for k,v in a['resources'].items()),'delta')
    a.update(delta,grant=grant)
    b=e.raw(a)
    need(0<len(b)<=M,'control-size')
    e.validate(a,e.sha(b),now_ns,r.ENTRY,python_pin)
    return b

def render_for_holder(*,prior,choice,echo,now_ns,python_pin,grant,approved,control_pin,
                      frsize,other_bytes,other_inodes):
    """Only after independent grant, control bytes and digest authentication.
    Prior is the five original software fields already checked inside the lock.
    No request is written or sent. This return belongs in that same custody.
    """
    need(type(approved) is bytes and e.pin(control_pin) and e.sha(approved)==control_pin,'approval')
    candidate=canonical(choice=choice,echo=echo,now_ns=now_ns,python_pin=python_pin,grant=grant)
    need(candidate==approved,'approved-bytes')
    q=echo['resources']
    demand=increment(frsize=frsize,other_bytes=other_bytes,other_inodes=other_inodes)
    need(all(q[k]>=v for k,v in demand.items()),'reserve')
    # Preserve the original site's pre-write check even when the control already
    # belongs to the complete financial commitment. This is a fit test, not a debit.
    need(q['free_bytes']>=q['scratch']+rounded(len(candidate),max(4096,frsize))
         and q['free_inodes']>q['inodes'],'write-room')
    need(type(prior) is dict and set(prior)=={'issued','registration','wait','retained','receipt'},'software-link')
    return bridge.prepare(**prior,control=approved,control_pin=control_pin,python_pin=python_pin,
             grant=grant,generation=echo['generation'],confirmed_row=echo['row'],now_ns=now_ns)

def outgoing(index):
    need(type(index) is dict and type(index.get('sequence')) is int and
         j.wire(index)==j.wire(j.key(2,index.get('attempt'),'control-supervise'))
         and index['attempt']!='P12_DT_INSTALL_31B02','business-index')
    return tuple(index[k] for k in ('cell','purpose','attempt','domain','sequence'))

def limits(*,row,lease,generation,markers,stdout,parent_pid,child_pid):
    """Only on authenticated original administrative bytes and independent PID
    association. Caller proves absence of both hold markers and authenticates the
    evidence in private. No access to a file, clock, collector or process here.
    """
    need(type(markers) is dict and set(markers)==set(MARKS[:6]) and
         all(type(v) is bytes and 0<len(v)<M for v in markers.values()),'held-or-missing')
    need(e.pin(lease) and e.pin(generation) and e.positive(parent_pid) and e.positive(child_pid),'identity')
    root,child,opened,returned,wait=(e.strict(markers[k]) for k in MARKS[:5])
    need(type(stdout) is bytes and markers['administrative']+b'\n'==stdout,'report-binding')
    report=j.stages(stdout)
    need(e.positive(root['start']) and markers['start']==e.raw(dict(lease=lease,generation=generation,
         pid=parent_pid,start=root['start'])) and markers['claim']==e.raw(dict(lease=lease,
         generation=generation,pid=child_pid,ppid=parent_pid)),'parent-link')
    need(markers['opened']==e.raw(dict(lease=lease,roles=12,administrative=1,provider=0,
         extras=opened['extras'])) and markers['returned']==e.raw(dict(lease=lease,pid=child_pid,
         private=True)),'worker-link')
    need(set(wait)=={'lease','exit','elapsed_ns','child_peak_kib','user_s','system_s'},'wait-fields')
    e.closing(root,child,opened,returned,lease,parent_pid,wait['exit'])
    return desk.dense_limits(row,wait,report,lease)

def reconcile(*,expected,local,wrapper_exit,parent_exit,**proof):
    """After original full journal, observer, clock and counters only. Keep
    overrun flags with no closure. A failure/exception never releases a key.
    """
    flags=limits(**proof)
    if any(flags.values()):return flags,None
    child_exit=e.strict(proof['markers']['wait'])['exit']
    return flags,desk.close_index(expected,outgoing(local),wrapper_exit=wrapper_exit,
                   parent_exit=parent_exit,worker_exit=child_exit,flags=flags)
