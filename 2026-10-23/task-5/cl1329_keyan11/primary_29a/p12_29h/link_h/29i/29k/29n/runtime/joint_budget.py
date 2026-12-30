"""Capacity planning only. Does not call an owner, controller, child, shell or filesystem."""
from dataclasses import dataclass
from itertools import combinations
from typing import Optional, Tuple

CELLS=("NDPNet","DenseTNT")
DENSE_BASE=16029416030

def need(ok,why):
    if not ok:raise ValueError(why)

def num(x,least=0):
    return type(x) is int and x>=least

@dataclass(frozen=True)
class Need:
    cell:str
    # Non-overlapping resident components at a conservative concurrent peak.
    # Dense base already contains seed wire + arrays, do not add wire again.
    source:int
    other_inputs:int
    fit_draw_retained:int
    processes_allocator:int
    rss_margin:int
    wall_limit_s:int
    estimated_cpu_s:Optional[int]=None
    estimated_elapsed_s:Optional[int]=None
    tasks:int=3                  # owner parent + child + sampling thread, plus any actual extras
    scratch:int=0
    inodes:int=0
    @property
    def work(self):
        return self.source+self.other_inputs+self.fit_draw_retained+self.processes_allocator
    @property
    def rss_limit(self):
        return self.work+self.rss_margin

@dataclass(frozen=True)
class Envelope:
    # Bound outside this calculator to the same generation and placement.
    sampled_ns:int
    expires_ns:int
    available:int                 # lower of visible sample and any additional parent controls
    pending:Tuple[Tuple[str,int,int],...] # id, projected concurrent total, already charged now
    reserve:int
    spare_microcores:int          # available quota for this batch per scheduler, no idle test
    spare_tasks:int               # remaining allowance including operator restrictions
    scratch:int                   # original quota and filesystem minimum net of pending growth
    inodes:int
    verified_scope:bool            # same placement, ancestor coverage and relevant limits reviewed

def assessment(sample,env,needs,now_ns):
    need(type(env) is Envelope and env.verified_scope is True,'scope')
    need(sample['state']=='sample_only' and sample['version']==1,'sample')
    need(all(num(x,1) for x in (sample['start_ns'],sample['end_ns'],now_ns,env.expires_ns,env.sampled_ns))
         and sample['start_ns']<=sample['end_ns']==env.sampled_ns<=now_ns<env.expires_ns,'generation')
    need(all(num(x) for x in (env.available,env.spare_microcores,env.spare_tasks,env.scratch,env.inodes,
        sample['usable_bytes'],sample['hard_headroom_bytes'],sample['host_bytes'],sample['quota_microcores']))
        and sample['usable_bytes']<=sample['hard_headroom_bytes']<=sample['host_bytes']
        and num(env.reserve,1),'bounds')
    pending=0
    seen=set()
    for key,total,charged in env.pending:
        need(type(key) is str and key and key not in seen and num(total) and num(charged),'pending')
        seen.add(key)
        pending+=max(0,total-charged)
    available=min(env.available,sample['usable_bytes'])
    net=available-pending-env.reserve
    cpu=min(env.spare_microcores,sample['quota_microcores'])
    tasks=sample['pid_headroom']
    need(tasks is None or num(tasks),'tasks')
    slots=env.spare_tasks if tasks is None else min(tasks,env.spare_tasks)
    need(type(needs) is tuple and 1<=len(needs)<=2 and all(type(v) is Need for v in needs)
         and len(set(v.cell for v in needs))==len(needs),'cells')
    for v in needs:
        need(v.cell in CELLS and v.cell not in seen,'cell')
        need(all(num(x,1) for x in (v.source,v.other_inputs,v.fit_draw_retained,
             v.processes_allocator,v.rss_margin,v.wall_limit_s)) and num(v.tasks,3)
             and num(v.scratch) and num(v.inodes),'demand')
        need(all(x is None or num(x,1) for x in (v.estimated_cpu_s,v.estimated_elapsed_s)),'time')
        need(v.cell!='DenseTNT' or v.source>=DENSE_BASE,'dense-floor')
    options=[]
    for n in range(len(needs),0,-1):
        for group in combinations(needs,n):
            d={'rss':net-sum(v.rss_limit for v in group),
               'microcores':cpu-1000000*n,'tasks':slots-sum(v.tasks for v in group),
               'scratch':env.scratch-sum(v.scratch for v in group),
               'inodes':env.inodes-sum(v.inodes for v in group)}
            blocked=tuple(k for k,x in d.items() if x<0)
            if any(v.estimated_elapsed_s is not None and v.estimated_elapsed_s>v.wall_limit_s for v in group):
                blocked+=('deadline',)
            options.append((tuple(v.cell for v in group),blocked,d))
    return dict(available=available,pending=pending,net=net,options=options)

def proposal(sample,env,group,now_ns):
    """Input to the original external allocator only. Not an enforceable grant."""
    result=assessment(sample,env,group,now_ns)
    need(not result['options'][0][1],'insufficient')
    return tuple((v.cell,v.wall_limit_s,v.rss_limit,env.sampled_ns,env.expires_ns) for v in group)

@dataclass(frozen=True)
class Applied:
    row:tuple
    whole_tree:bool
    before_parent:bool
    rss_hard:bool
    clock_hard:bool
    single_cpu:bool
    no_gpu:bool
    hit_and_exit_receipt:bool

def owner_args(row,applied,now_ns):
    """Validate semantics after independent grant authentication. No issue or enforcement here."""
    need(type(row) is tuple and len(row)==5 and row[0] in CELLS and all(num(x,1) for x in row[1:])
         and num(now_ns,1) and row[3]<=now_ns<row[4],'expired')
    need(type(applied) is Applied and type(applied.row) is tuple and applied.row==row
         and all(type(x) is int for x in applied.row[1:]),'mismatch')
    need(all(x is True for x in (applied.whole_tree,applied.before_parent,applied.rss_hard,
         applied.clock_hard,applied.single_cpu,applied.no_gpu,applied.hit_and_exit_receipt)),'external')
    return row[:3]
