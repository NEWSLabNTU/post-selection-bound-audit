"""Pure 29O joins. Trusted controller supplies current authenticated objects.
No allocator, signature, private data source, launcher or transport in this file.
Use the original single allocation lock. Treat the inputs as immutable throughout.
"""
from dataclasses import asdict
from pathlib import Path
from hashlib import sha256
import importlib.util
from math import isfinite

def need(test,key):
    if not test:
        raise ValueError(key)

def _load(path,digest):
    need(sha256(path.read_bytes()).hexdigest()==digest,'software')
    spec=importlib.util.spec_from_file_location('_desk_'+path.stem,path)
    x=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    return x

_HERE=Path(__file__).resolve().parent
p=_load(_HERE.parent/'preflight_o.py','83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8')
resource=_load(_HERE.parents[10]/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py','14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40')
U=p.U
ND,DT=p.ND,p.DT

def choose(frame,control,now_ns,ready):
    """Run inside the existing lock on resource.receive(...) and its signed control.
    Extra controller fields are generation and booked = ((cell,ref,cpu),...).
    booked indexes P12 peers already in commitments. No fresh Held debit here.
    ready is an ordered tuple of complete p.Offer instances, at most one per cell.
    """
    sample,env,cpus=resource.project(U.b,frame,control,now_ns)
    g=control['generation']
    need(p.pin(g) and type(ready) is tuple and 1<=len(ready)<=2,'ready')
    debits={key:upper for key,upper,_ in env.pending}
    prior=control['booked']
    need(type(prior) is tuple,'ledger')
    cells=set()
    ids=set()
    used=set()
    for cell,key,cpu in prior:
        need(cell in (ND,DT) and debits.get(key)==U.TREE and p.num(cpu)
             and cpu not in cpus and cpu not in used and cell not in cells and key not in ids,'ledger')
        cells.add(cell)
        ids.add(key)
        used.add(cpu)
    for offer in ready:
        need(type(offer) is p.Offer and offer.cell in (ND,DT) and offer.cell not in cells
             and offer.ref not in debits and offer.ref not in ids,'already-booked')
        need((offer.generation,offer.placement)==(g,control['placement']),'generation')
        cells.add(offer.cell)
        ids.add(offer.ref)
    # project already took min(quota, free) - pending. Carry each side separately
    # from its own gross figure. Never subtract reservations from env.scratch again.
    disk=sum(x[3] for x in control['commitments'])
    free=frame['home']['free_bytes']
    kind,left=control['quota']['bytes']
    q=free if kind=='verified-unlimited' else left
    s=p.Supply(g,control['placement'],sample,env.expires_ns,env.available,env.pending,
               env.spare_microcores,env.spare_tasks,cpus,q-disk,free-disk,env.inodes,
               control['same_scope'],True,True)
    need(min(s.quota,s.free_bytes)==env.scratch,'disk-accounting')
    # No pinning outside the allocator's CPU set. A caller may offer two
    # alternatives on a sole core, but cannot book both on it.
    available=tuple(o for o in ready if o.cpu in cpus)
    if not available:
        return None
    needs=tuple(p._demand(o,s,now_ns) for o in available)
    options=U.options(sample,env,needs,now_ns)['options']
    for names,blocked,_ in options:
        selected=tuple(o for o in available if o.cell in names)
        if blocked or len({o.cpu for o in selected})!=len(selected):
            continue
        allocation=p.prepare(s,selected,now_ns)
        return s,selected,allocation
    return None

def committed(choice,cell,receipt,now_ns):
    """Check the original allocator's independently authenticated single-cell echo.
    Receipt here is the allocation projection only. No approval inferred.
    """
    s,group,alloc=choice
    need(cell in alloc,'unselected')
    expected=alloc[cell]
    need(type(receipt) is dict and receipt==expected and
         type(receipt.get('cpu')) is int and type(receipt.get('admitted_ns')) is int
         and type(receipt.get('last_check_ns')) is int and type(receipt.get('expires_ns')) is int,
         'allocation')
    U._valid(cell,receipt['row'])
    need(p.num(now_ns,1) and expected['admitted_ns']<=now_ns<s.admit_until_ns
         and now_ns<=expected['last_check_ns'],'expired')
    return s,group

def nd_terms(choice,receipt,now_ns):
    """Carry plain budget fields to the NDP custodian, without any owner arguments."""
    s,group=committed(choice,ND,receipt,now_ns)
    env,needs,_,_=p._scope(s,group,(),now_ns)
    return dict(sample=dict(s.sample),scope=asdict(env),chosen=tuple(map(asdict,needs)),
                confirmed_row=tuple(receipt['row']))

def dense_delta(choice,receipt,now_ns,interpreter_digest):
    s,group=committed(choice,DT,receipt,now_ns)
    return p.dense_fields(s,group,now_ns,interpreter_digest=interpreter_digest)

# In-memory checks on non-research administrative quantities only. Preserve the
# original protected evidence even on overrun, incomplete transport or exception.
def nd_limits(row,end,limits,report):
    """NDP uses the actual common parent's aggregate CPU time and byte peak."""
    U._valid(ND,row)
    U.f._validate(report)
    need(end['report']==report and p.num(end['elapsed_ns'],1)
         and p.num(end['max_child_rss_bytes'],1)
         and p.num(end['start_ns'],1) and p.num(end['end_ns'],end['start_ns'])
         and row[3]<=end['start_ns']<row[4]
         and type(end['child_cpu_seconds']) in (float,int)
         and isfinite(end['child_cpu_seconds']) and end['child_cpu_seconds']>=0,'nd-end')
    flags=U._overrun(row,end['elapsed_ns'],report,end['max_child_rss_bytes'])
    need(type(limits) is dict and flags==limits and all(type(v) is bool for v in limits.values()),'nd-limits')
    return flags

def dense_limits(row,wait,report,expected_lease):
    """Custodian only. Invoke after C6305 closing and original lease/counter checks."""
    need(p.pin(expected_lease) and wait.get('lease')==expected_lease,'dense-lease')
    return p.reconcile(DT,row,wait,report)

def close_index(expected,local,*,wrapper_exit,parent_exit,worker_exit,flags):
    """Use only after independent full-stream and per-owner verification.
    Compare public index tuples only. A failure never frees an attempt for replay.
    """
    need(type(expected) is tuple and len(expected)==5 and expected[0] in (ND,DT)
         and all(type(x) is str and x.strip() for x in expected[:4])
         and p.num(expected[4],1) and type(local) is tuple and local==expected
         and type(local[4]) is int,'index')
    need(all(type(x) is int and x==0 for x in (wrapper_exit,parent_exit,worker_exit)),'exit')
    need(type(flags) is dict and set(flags)=={'elapsed_over','observed_rss_over'}
         and all(v is False for v in flags.values()),'hold')
    return expected
