"""Trusted memory handoff, one member only. No path, RPC, pickle, issuance or fit here."""
import json
from dataclasses import asdict
import numpy as np
from origin_ready import (ARM, ENGINE, FILES, PLAN, ORDER, SEEDS, basis, canon, digest,
                          is_sha, need)
from native_s0 import Snapshot
from holder_o import ADMIN, PRIVATE
import cg_supervisor_o as sup

def stamp(value):
    return is_sha(value) and value!='0'*64

def plan_bytes(plan):
    need(type(plan) is sup.Plan and plan.profile=='BOUND_DEV' and stamp(plan.runtime)
         and type(plan.batch) is str and plan.batch.strip() and type(plan.tickets) is tuple
         and len(plan.tickets)==3 and all(type(x) is sup.Ticket for x in plan.tickets)
         and tuple(t.seed for t in plan.tickets)==SEEDS,'plan fields')
    issued=set()
    for t in plan.tickets:
        need(type(t.seed) is int and stamp(t.expected_sha256) and type(t.issue) is str
             and t.issue.strip() and t.issue not in issued
             and t.issue not in {'wf%d_a01'%s for s in SEEDS},'ticket identity')
        issued.add(t.issue)
    need(len({x.expected_sha256 for x in plan.tickets})==3,'ticket reuse')
    for root,path in ((plan.admin,ADMIN),(plan.private,PRIVATE)):
        need(type(root) is sup.Root and root.path==path and type(root.device) is int
             and type(root.inode) is int and root.inode>0,'reserved root identity')
    need((plan.admin.device,plan.admin.inode)!=(plan.private.device,plan.private.inode),'two roots')
    # Identity only. Actual roots and permissions are checked by custody and joint_o independently.
    return sup.wire(asdict(plan))

def target(plan,seed,pid,body):
    plan_id=digest(plan_bytes(plan))
    need(type(seed) is int and seed in SEEDS and type(pid) is int and pid>0,'member identity')
    t=plan.tickets[SEEDS.index(seed)]
    need(type(body) is bytes and digest(body)==t.expected_sha256,'member binding')
    return canon(dict(batch=plan.batch,seed=seed,issue=t.issue,pid=pid,plan_sha256=plan_id,
                      binding_sha256=t.expected_sha256))

def document_pins(src):
    c=src['shared']['common']
    s=src['system']
    need(set(src['shared']['members'])==set(FILES),'document names')
    return dict(manifest=c['features'],folds=c['folds'],cache_index=c['cache_index'],
                ledger_header=s['ledger_header'],ledger_index=s['ledger_index'],
                **src['shared']['members'])

def encode(snap,src):
    """Only the original twelve byte documents and the projected S0 float32s. No dev group."""
    need(type(snap) is Snapshot and type(snap.seed) is int and snap.seed in SEEDS
         and snap.source_id==basis(snap.seed,src) and stamp(snap.generation),'snapshot identity')
    need(type(snap.pins) is dict and set(snap.pins)=={'columns','roster','projection'}
         and all(stamp(x) for x in snap.pins.values()),'snapshot pins')
    docs=document_pins(src)
    need(type(snap.docs) is dict and set(snap.docs)==set(docs) and
         all(type(snap.docs[k]) is bytes and digest(snap.docs[k])==v for k,v in docs.items()),
         'snapshot documents')
    keys=snap.keys
    need(type(keys) is tuple and keys and all(is_sha(k) for k in keys) and
         tuple(sorted(set(keys)))==keys and type(snap.projected) is dict
         and set(snap.projected)==set(keys),'ordered keys')
    rows=[]
    arrays=[]
    for key in keys:
        sha,t,p,best=snap.projected[key]
        need(stamp(sha) and type(best) is int and 0<=best<6,'window identity')
        for a,shape in ((t,(6,30,2)),(p,(6,))):
            need(type(a) is np.ndarray and a.shape==shape and a.dtype.str=='<f4'
                 and np.isfinite(a).all(),'window bytes')
            arrays.append(a.tobytes(order='C'))
        need(best==int(p.argmax()),'first maximum')
        rows.append([key,sha,best])
    data=b''.join(arrays)
    meta=canon(dict(seed=snap.seed,source=snap.source_id,generation=snap.generation,
                    pins=snap.pins,rows=rows,documents=docs,s0_sha256=digest(data)))
    commitment=canon(dict(seed=snap.seed,source=snap.source_id,generation=snap.generation,
                          pins=snap.pins,keys_sha256=digest(canon(keys)),windows=len(keys),
                          manifest=digest(meta)))
    return commitment,(meta,*(snap.docs[k] for k in sorted(docs)),data)

def _next(receiver):
    try:data=receiver.recv_bytes()
    except EOFError:need(False,'short transfer')
    need(type(data) is bytes,'byte frame')
    return data

def decode(receiver,commitment,src,seed):
    need(type(commitment) is bytes,'commitment type')
    approved=json.loads(commitment)
    need(canon(approved)==commitment and approved['seed']==seed and
         approved['source']==basis(seed,src) and stamp(approved['generation']),'commitment origin')
    first=_next(receiver)
    need(digest(first)==approved['manifest'],'manifest')
    m=json.loads(first)
    docpins=document_pins(src)
    need(m['seed']==seed and m['documents']==docpins and m['pins']==approved['pins']
         and m['generation']==approved['generation'] and m['source']==approved['source'],
         'member origin')
    docs={}
    for k in sorted(docpins):
        raw=_next(receiver)
        need(digest(raw)==docpins[k],'document transfer')
        docs[k]=raw
    s0=_next(receiver)
    need(digest(s0)==m['s0_sha256'] and len(s0)==len(m['rows'])*366*4,'S0 transfer')
    try:receiver.recv_bytes()
    except EOFError:pass
    else:need(False,'extra frame')
    arrays=np.frombuffer(s0,dtype='<f4').reshape(len(m['rows']),366)
    rows={}
    for (key,sha,best),a in zip(m['rows'],arrays):
        need(key not in rows,'duplicate key')
        rows[key]=(sha,a[:360].reshape(6,30,2),a[360:],best)
    snap=Snapshot(seed,m['source'],m['generation'],docs,tuple(rows),rows,m['pins'])
    # Recheck canonical identity from the received in-memory values, never re-open an original.
    need(encode(snap,src)[0]==commitment,'transfer identity')
    return snap

def binding(seed,src,summary,runtime,authorization,reservation):
    need(type(seed) is int and seed in SEEDS and stamp(runtime)
         and stamp(authorization) and stamp(reservation) and authorization!=reservation,
         'binding scope')
    view=json.loads(summary)
    need(canon(view)==summary and view['seed']==seed and view['source']==basis(seed,src)
         and type(view['windows']) is int and view['windows']==2915,'binding member')
    pins=view['pins']
    cm=dict(src['shared']['common'],scope=ORDER,registration=PLAN,program=ENGINE,runtime=runtime,
            roster=pins['roster'],columns=pins['columns'])
    sy=dict(src['system'],projection=pins['projection'],authorization=authorization,
            reservation=reservation)
    need(set(cm)==set(sup.COMMON) and set(sy)==set(sup.SYSTEM)
         and all(stamp(x) for x in (*cm.values(),*sy.values())),'binding fields')
    raw=canon(dict(arm=ARM,profile='BOUND_DEV',seed=seed,windows=2915,days=40,common=cm,system=sy))
    need(src['historical_index'] not in (digest(raw),authorization,reservation)
         and digest(raw) not in (authorization,reservation),'nonrecursive identity')
    return raw
