"""Separate receiver for the combined request. No SSH calls, quota grants or authority."""
import json
from hashlib import sha256
REQUEST="8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
def sha(data):return sha256(data).hexdigest()
def wire(obj):return (json.dumps(obj,separators=(",",":"),allow_nan=False)+"\n").encode()
def need(ok,why):
    if not ok:raise ValueError(why)
def num(i):return type(i) is int and i>=0
def receive(resource,submitted,stdout,stderr,meta,wrapper_rc,expected_number):
    """resource is the original independently authenticated desk_o.resource.
    Retain full original stdout and meta. Control.raw_sha256 covers ONLY the inner
    canonical projection. Authenticate both hashes in the same controller record.
    Do not call resource.receive on projected bytes or issue a synthetic SSH meta.
    """
    need(num(wrapper_rc) and wrapper_rc==0 and num(meta["rc"]) and meta["rc"]==0
         and num(expected_number) and expected_number>0 and num(meta["n"])
         and expected_number==meta["n"] and meta["host"]=="10.4.42.241"
         and meta["request_sha256"]==sha(submitted)==REQUEST
         and meta["stdout_sha256"]==sha(stdout)
         and meta["stderr_sha256"]==sha(stderr)==sha(b""),"transport")
    d=json.loads(stdout)
    need(wire(d)==stdout and set(d)=={"scope","frame","core_interval","quota","unit"}
         and d["scope"]=="P12_COMBINED_29P" and num(d["unit"]) and d["unit"]>0,"format")
    raw=wire(d["frame"])
    f=resource.frame(raw)
    h,s,q=f["home"],f["sample"],d["quota"]
    need(set(q)==set("interval device inode fs free status account_candidate policy".split())
         and q["policy"] is None and q["fs"] in ("ext-family","xfs","other")
         and num(q["device"]) and num(q["inode"])
         and (q["device"],q["inode"])==(h["device"],h["inode"]),"volume")
    a,b=d["core_interval"]
    x,y=q["interval"]
    need(all(num(t) for t in (a,b,x,y)) and s["start_ns"]<=a<=b<=x<=y<=s["end_ns"],"time")
    free=q["free"]
    need(free==[h["free_bytes"],h["free_inodes"]] and all(map(num,free))
         and free[0]%d["unit"]==0,"room")
    status=q["status"]
    need(len(status)==3 and all(t in ("unknown","inactive_report","active","incomplete","active_unresolved")
         for t in status) and status[2]!="active","quota")
    complete=all(t in ("active","inactive_report") for t in status)
    cand=q["account_candidate"]
    need(len(cand)==2 and ((complete and all(num(t) and t<=u for t,u in zip(cand,free))
        and ("active" in status or cand==free)) or (not complete and cand==[None,None])),"limits")
    return dict(frame=f,projection_sha256=sha(raw),stdout_sha256=sha(stdout),unit=d["unit"],
                quota_observation=q,core_interval=(a,b))
