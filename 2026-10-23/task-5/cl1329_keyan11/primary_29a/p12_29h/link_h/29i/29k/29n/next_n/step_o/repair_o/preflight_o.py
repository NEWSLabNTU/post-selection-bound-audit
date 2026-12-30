"""PC only. In-memory conversion for the existing controller. No credential/launcher.
Import in the approved relative tree. No I/O except the pinned common software.
"""
import importlib.util
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path, PurePosixPath
import re

def require(x,reason):
    if not x: raise ValueError(reason)

def _common():
    p=Path(__file__).resolve().parents[2]/'run_approved.py'
    require(sha256(p.read_bytes()).hexdigest()=='4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66','software')
    spec=importlib.util.spec_from_file_location('_admit_common_o',p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

U=_common()
ND,DT=U.ND,U.DENSE
G=1<<30
WALL=U.SECONDS*10**9
CORE=1000000
SEEDS=('20261006','20261007','20261008')
BASE=('native','cache','features')
ROLES={ND:BASE+tuple(k+'/'+s for s in SEEDS for k in ('manifest','stream')),
       DT:BASE+tuple(s+'.'+k for s in SEEDS for k in ('manifest','index','stream'))}
ND_REL='cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n'
PINS={'bridge':'737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a',
      'start':'f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0',
      'dense':'a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440',
      'render':'0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790',
      'meter':'9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8',
      'batch':'686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36'}

def pin(s):
    return type(s) is str and bool(re.fullmatch('[a-f0-9]{64}',s)) and s!='0'*64

def num(x,minimum=0):
    return type(x) is int and x>=minimum

@dataclass(frozen=True)
class Supply:
    # Opaque generation and placement references, current effective lower bounds.
    generation:str
    placement:str
    sample:dict
    admit_until_ns:int
    available:int
    pending:tuple             # other work only (ref, upper bytes, reflected bytes)
    spare_microcores:int
    spare_tasks:int
    cpu_ids:tuple             # assignable CPU ids after unrelated reservations
    quota:int                 # remaining byte quota before new cells
    free_bytes:int
    free_inodes:int           # effective remaining inode allowance
    same_scope:bool
    current_quota:bool
    complete_reservations:bool

@dataclass(frozen=True)
class Offer:
    cell:str
    generation:str
    placement:str
    ref:str                   # opaque scheduler reservation id, never an authority token
    cpu:int
    threads:int
    scratch:int               # complete increment, including markers and installation
    inodes:int
    admitted_ns:int           # planned authorization start
    last_check_ns:int         # latest covered point requiring a full window, incl worker
    expires_ns:int            # external coverage end
    roles:tuple
    coverage:tuple            # explicit source classes, in addition to ordered roles
    work_bound_bytes:int      # aggregate plan without the protected margin
    owner_costs_checked:bool
    deployment_bound:bool
    observer_bound:bool

@dataclass(frozen=True)
class Held:
    # A peer already booked by the allocator. Include only unreflected non-RSS deltas.
    cell:str
    ref:str
    cpu:int
    generation:str
    placement:str
    reflected_bytes:int
    pending_microcores:int
    pending_tasks:int
    pending_quota:int
    pending_disk:int
    pending_inodes:int

PROOFS={ND:('original-reference','landing','embedded-each','one-stream-at-once'),
        DT:('original-closure','batch-proof','size-check-in-read','one-stream-at-once')}

def _demand(o,s,now):
    require(type(o) is Offer and o.cell in ROLES and pin(o.ref),'offer')
    require((o.generation,o.placement)==(s.generation,s.placement),'generation')
    require(o.roles==ROLES[o.cell] and o.coverage==PROOFS[o.cell],'coverage')
    require(o.owner_costs_checked is True and o.deployment_bound is True
            and o.observer_bound is True,'evidence')
    require(num(o.cpu) and o.cpu in s.cpu_ids,'affinity')
    require(all(num(x,1) for x in (o.admitted_ns,o.last_check_ns,o.expires_ns))
            and s.sample['end_ns']<=o.admitted_ns<=now<=o.last_check_ns
            and o.last_check_ns+WALL<=o.expires_ns,'coverage-time')
    require(num(o.threads,3) and num(o.scratch) and num(o.inodes),'costs')
    if o.cell==ND:
        # C6248 L24-25. Standalone reader charges no disk; include actual outer costs.
        parts=(15449710969,4681310720,6942240000,2*G)
        margin=5138993031
    else:
        # C6305 L18-26,109-119. Book entire allowance, no probing of the nine sizes.
        require(o.scratch>=1048576 and o.inodes>=8,'dense-disk')
        parts=(16029416030,2224194978,7*G,6*G)
        margin=2*G
    require(num(o.work_bound_bytes,1) and sum(parts)<=o.work_bound_bytes<=U.TREE-margin,
            'reprice')
    return U.request(o.cell,*parts,tasks=o.threads,scratch=o.scratch,inodes=o.inodes,
                     minimum_margin=margin)

def _scope(s,offers,held,now):
    require(type(s) is Supply and pin(s.generation) and pin(s.placement)
            and s.same_scope is True and s.current_quota is True
            and s.complete_reservations is True,'scope')
    sample=s.sample
    require(type(sample) is dict and sample.get('state')=='sample_only'
            and type(sample.get('version')) is int and sample.get('version')==1
            and all(num(sample.get(k)) for k in ('start_ns','end_ns','usable_bytes',
                'host_bytes','hard_headroom_bytes','quota_microcores'))
            and 'pid_headroom' in sample and
            (sample['pid_headroom'] is None or num(sample['pid_headroom'])),'sample')
    require(num(now,1) and num(s.admit_until_ns,1)
            and sample['end_ns']<=now<s.admit_until_ns,'admission')
    require(all(num(q) for q in (s.available,s.spare_microcores,s.spare_tasks,
                                s.quota,s.free_bytes,s.free_inodes)),'bounds')
    require(type(s.cpu_ids) is tuple and all(num(i) for i in s.cpu_ids)
            and len(set(s.cpu_ids))==len(s.cpu_ids),'cpu-ids')
    require(type(s.pending) is tuple and all(type(r) is tuple and len(r)==3 and
            pin(r[0]) and num(r[1],1) and num(r[2]) for r in s.pending),'pending')
    require(type(offers) is tuple and 1<=len(offers)<=2 and type(held) is tuple,'group')
    need=tuple(_demand(o,s,now) for o in offers)
    require(all(type(h) is Held and h.cell in ROLES and pin(h.ref) and num(h.cpu)
                and (h.generation,h.placement)==(s.generation,s.placement)
                and num(h.reflected_bytes) and h.reflected_bytes<=U.TREE
                and num(h.pending_microcores) and h.pending_microcores<=CORE
                and all(num(v) for v in (h.pending_tasks,h.pending_quota,h.pending_disk,h.pending_inodes))
                for h in held),'held')
    group=offers+held
    ids=[x.ref for x in group]+[r[0] for r in s.pending]
    require(len(ids)==len(set(ids)) and len({x.cell for x in group})==len(group),'duplicate')
    require(len({x.cpu for x in group})==len(group),'cpu-collision')
    avail=min(s.available,sample['usable_bytes'])
    cpu=min(s.spare_microcores,sample['quota_microcores'])-sum(h.pending_microcores for h in held)
    tasks=s.spare_tasks if sample['pid_headroom'] is None else min(s.spare_tasks,sample['pid_headroom'])
    tasks-=sum(h.pending_tasks for h in held)
    q=s.quota-sum(h.pending_quota for h in held)
    disk=s.free_bytes-sum(h.pending_disk for h in held)
    ino=s.free_inodes-sum(h.pending_inodes for h in held)
    require(min(cpu,tasks,q,disk,ino)>=0,'held-deficit')
    pending=s.pending+tuple((h.ref,U.TREE,h.reflected_bytes) for h in held)
    env=U.b.Envelope(sample['end_ns'],s.admit_until_ns,avail,pending,U.SYSTEM,
                     cpu,tasks,min(q,disk),ino,True)
    return env,need,q,disk

def prepare(s,offers,now_ns,held=()):
    """For the original allocator under one generation lock. Never combine alternative offers."""
    env,needs,q,disk=_scope(s,offers,held,now_ns)
    rows=U.reserve_rows(s.sample,env,needs,now_ns)
    result={}
    for o,row in zip(offers,rows):
        others=tuple(x for x in offers if x.cell!=o.cell)
        spend=sum(x.scratch for x in others)
        pending=env.pending+tuple((x.ref,U.TREE,0) for x in others)
        resources=dict(available=env.available,commitments=[list(r) for r in pending],
            cores=env.spare_microcores-len(others)*CORE,
            tasks=env.spare_tasks-sum(x.threads for x in others),threads=o.threads,
            scratch=o.scratch,quota=q-spend,free_bytes=disk-spend,inodes=o.inodes,
            free_inodes=env.inodes-sum(x.inodes for x in others),
            allocated_bytes=U.TREE,wall_ns=WALL)
        result[o.cell]=dict(row=row,ref=o.ref,generation=o.generation,placement=o.placement,
            cpu=o.cpu,admitted_ns=o.admitted_ns,last_check_ns=o.last_check_ns,
            expires_ns=o.expires_ns,resources=resources)
    return result

def _pick(s,offers,now,held,cell):
    result=prepare(s,offers,now,held)
    require(cell in result,'cell')
    return result[cell]

def nd_args(s,offers,now_ns,*,root,entry_digest,keeper_digest,held=()):
    """Only convert. The trusted owner verifies assembly and deployment independently."""
    v=_pick(s,offers,now_ns,held,ND)
    require(type(root) is str and bool(re.fullmatch('/[A-Za-z0-9_./-]+',root))
            and not root.startswith('//') and str(PurePosixPath(root))==root
            and len(PurePosixPath(root).parts)>2 and '..' not in PurePosixPath(root).parts,'root')
    require(pin(entry_digest) and pin(keeper_digest),'entry')
    return dict(allocation=v,assembly_args=(keeper_digest,),
                parent_args=(root+'/'+ND_REL+'/entry_n.py',entry_digest))

def dense_fields(s,offers,now_ns,*,interpreter_digest,held=()):
    """Unsigned, incomplete field delta only. No grant or command. Never serialize to an admin log."""
    v=_pick(s,offers,now_ns,held,DT)
    require(pin(interpreter_digest),'interpreter')
    return dict(interpreter=interpreter_digest,**{k:v[k] for k in
        ('generation','cpu','admitted_ns','expires_ns','resources')})

def reconcile(cell,row,wait,receipt):
    """Consume original wait evidence, never wait again. Return only internal overrun flags.
    Custodian still checks parent/child linkage, hold markers, actual counters and raw integrity.
    """
    U._valid(cell,row)
    require(type(wait) is dict and all(num(wait.get(k),1) for k in ('elapsed_ns','child_peak_kib'))
            and type(wait.get('exit')) is int and wait['exit']==0 and
            all(type(wait.get(k)) in (int,float) and 0<=wait[k]<float('inf')
                for k in ('user_s','system_s')),'wait')
    U.f._validate(receipt)
    require(receipt['worker_exit']==wait['exit'],'exit')
    return U._overrun(row,wait['elapsed_ns'],receipt,wait['child_peak_kib']*1024)
