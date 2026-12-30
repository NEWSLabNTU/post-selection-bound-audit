"""One original custodian process, same relative tree. Not a credential issuer or CLI."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import time
import json
import sys
from dataclasses import replace

P=Path(__file__).resolve().with_name('foreground_29n.py')
if sha256(P.read_bytes()).hexdigest()!='ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164':
    raise ValueError('engine-version')
_spec=importlib.util.spec_from_file_location('_p12_foreground',P)
f=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f)
b=f.budget
check=f.check
GiB=1<<30
TREE=32*GiB
SYSTEM=8*GiB
SECONDS=86400
DENSE='DenseTNT'
ND='NDPNet'

def request(cell,source,other,fit_retained,overhead,*,scratch,inodes,tasks,minimum_margin,
            cpu_seconds=None,wall_estimate=None):
    values=(source,other,fit_retained,overhead,minimum_margin)
    check(cell in f.CELLS and all(type(x) is int and x>0 for x in values),'costs')
    check(all(type(x) is int and x>=0 for x in (scratch,inodes)) and type(tasks) is int and tasks>=3,'charges')
    if cell==DENSE:check(source>=b.DENSE_BASE,'source-floor')
    work=sum(values[:4])
    check(work+minimum_margin<=TREE,'reprice')
    return b.Need(cell,source,other,fit_retained,overhead,TREE-work,SECONDS,
                  cpu_seconds,wall_estimate,tasks,scratch,inodes)

def options(sample,scope,ready,now_ns):
    check(scope.reserve>=SYSTEM,'reserve')
    check(all(v.rss_limit==TREE and v.wall_limit_s==SECONDS for v in ready),'approved-budget')
    return b.assessment(sample,scope,ready,now_ns)

def reserve_rows(sample,scope,chosen,now_ns):
    # Pure calculation under original operator's same-generation allocation lock.
    # A later separate single-cell offer must already account for previous reservations.
    options(sample,scope,chosen,now_ns)
    return b.proposal(sample,scope,chosen,now_ns)

def _valid(name,row):
    check(type(row) is tuple and len(row)==5 and name in f.CELLS and row[0]==name
          and all(type(x) is int for x in row[1:]) and row[1:3]==(SECONDS,TREE)
          and 0<row[3]<row[4],'grant')

def _overrun(row,clock_ns,receipt,child_peak):
    # Whole call and measured worker tree. Do not claim instantaneous whole-tree enforcement.
    return dict(elapsed_over=clock_ns>row[1]*10**9,
                observed_rss_over=max(child_peak,receipt['stages']['total']['tree_peak_rss_bytes'])>row[2])

def parent(name,owner,args,attempt,sample,scope,chosen,confirmed_row,*,mode='29K',applied=None):
    """In an authenticated dedicated parent, before its single original supervise() call.
    owner=(module, approved absolute software path, digest). NDP args=(entry,entry_digest).
    Dense owner=meter_r3 binding, args=(parent_capability,). No second reservation of resources.
    """
    _valid(name,confirmed_row)
    options(sample,scope,chosen,time.time_ns())
    receipt=f.foreground(name,owner,args,attempt,sample,scope,chosen,confirmed_row,mode,applied)
    folder=Path(attempt)
    end=json.loads((folder/'end.json').read_bytes())
    check(end['report']==receipt,'admin-readback')
    flags=_overrun(confirmed_row,end['elapsed_ns'],receipt,end['max_child_rss_bytes'])
    f._save(folder,'limits',flags)
    check(not any(flags.values()),'over-budget')
    return receipt

def _dispatch(name,api,handle,row,batch):
    _valid(name,row)
    if name==DENSE:
        check(batch is not None,'batch-required')
        return batch.worker(handle,api)
    check(batch is None,'wrong-batch')
    return f._child(name,api,handle,row)

def worker(name,owner,handle,confirmed_row,*,dense_batch=None):
    """Only in the original reviewed child script. No receipt or provider via argv."""
    f._runtime()
    check(sys.argv[1:]==['--p12-meter-worker',name],'worker-argv')
    api=f._which(name,owner)
    batch=f._which(name,dense_batch) if dense_batch is not None else None
    return _dispatch(name,api,handle,confirmed_row,batch)
