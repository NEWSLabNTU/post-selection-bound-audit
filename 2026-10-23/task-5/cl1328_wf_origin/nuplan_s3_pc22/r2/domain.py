"""Private item 9 stage adapter only. No access, signature or join entry point.
Use after original apply_session_r5 L132. Bind SHA in independent prejoin seal.
Host verifies the authentic bytes before the single join. No float serialization.
"""
import hashlib,json,math
import numpy as np

SEEDS=(20261006,20261007,20261008)
def need(x):
    if not x:raise ValueError("S3 domain")
def wire(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def stage_velocity(h):
    need(h.i==3 and not h.fits and tuple(h.ledgers)==SEEDS)
    v=h.v0
    need(v.dtype==np.float64 and v.shape==(len(h.batch.keys),) and not v.flags.writeable and np.isfinite(v).all() and (v>=0).all())
    out=[]
    for i,key in enumerate(h.batch.keys):
        rec,t,center=json.loads(key)
        need(center=='ego' and type(t) is int and rec==h.batch.recording[i] and wire([rec,t,center]).decode()==key)
        ident=dict(recording_id=rec,anchor_us=t,center_id=center)
        wid=sha(wire(ident))
        for s in SEEDS:
            w=h.ledgers[s].windows[i]
            need(w['window_id']==wid and w['key']==ident and w['vehicle_day']==h.batch.day[i])
        out.append([key,wid,h.batch.day[i],float(v[i]).hex()])
    need(out and len({r[0] for r in out})==len(out))
    return wire(out)
def bind(rows,ledgers,velocity_bytes,verified_velocity_sha):
    need(sha(velocity_bytes)==verified_velocity_sha and tuple(rows)==tuple(ledgers)==SEEDS)
    payload=json.loads(velocity_bytes)
    need(wire(payload)==velocity_bytes and payload and len({r[0] for r in payload})==len(payload))
    speeds=[]
    for i,(key,wid,day,hx) in enumerate(payload):
        rec,t,center=json.loads(key)
        ident=dict(recording_id=rec,anchor_us=t,center_id=center)
        need(center=='ego' and type(t) is int and sha(wire(ident))==wid)
        v=float.fromhex(hx)
        need(math.isfinite(v) and v>=0 and v.hex()==hx)
        speeds.append(v)
        for s in SEEDS:
            need(len(payload)==len(rows[s])==len(ledgers[s]))
            r,w=rows[s][i],ledgers[s][i]
            need((r['key'],r['window_id'],r['vehicle_day'])==(key,wid,day))
            need(w['key']==ident and w['window_id']==wid and w['vehicle_day']==day)
            slots=[j for j,x in enumerate(w['slot_ids']) if j and x is not None]
            L=len(w['candidate_ids'])
            need(len(w['slot_ids'])==32 and w['slot_ids'][0]==center and L==r['L'] and (not L or len(slots)==31))
            expect=[('S0',-1,-1)]+[('D',j,-1) for j in slots]+[('R',j,k) for j in slots for k in range(L)]
            need([(a['kind'],a['slot'],a['candidate']) for a in w['actions']]==expect)
    return speeds
