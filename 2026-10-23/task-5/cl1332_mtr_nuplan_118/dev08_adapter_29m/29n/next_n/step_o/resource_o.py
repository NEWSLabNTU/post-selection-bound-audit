"""Only the resource projection of an independently authenticated generation.

No remote IO, allocation, admission or grant. Caller holds the original lock,
verifies the authority, scope, placement, account and quota documentation,
and supplies the authenticated live values. No default for unknown limits.
"""
import hashlib
import json
import re

REQUEST="fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
HOME="/home/thsxw"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(ok,k):
    if not ok:
        raise ValueError(k)


def number(x,minimum=0):
    return type(x) is int and x>=minimum


def pin(x):
    return type(x) is str and re.fullmatch("[a-f0-9]{64}",x) is not None and x!="0"*64


def frame(raw):
    d=json.loads(raw)
    need((json.dumps(d,separators=(",",":"),allow_nan=False)+"\n").encode()==raw,"frame")
    need(set(d)==set("sample affinity placement host uid home effective_quota commitments".split())
         and d["effective_quota"] is None and d["commitments"] is None,"independence")
    need(d["host"]=="newslab-server-241" and number(d["uid"]) and d["uid"]==1000090
         and pin(d["placement"]),"identity")
    h=d["home"]
    need(set(h)==set("root device inode free_bytes free_inodes".split()) and h["root"]==HOME
         and number(h["device"]) and number(h["inode"],1) and number(h["free_bytes"])
         and number(h["free_inodes"]),"home")
    s=d["sample"]
    need(set(s)==set("version state start_ns end_ns host_bytes hard_headroom_bytes usable_bytes visible_levels affinity_count quota_microcores pid_headroom soft_limits".split())
         and s["state"]=="sample_only" and number(s["version"]) and s["version"]==1,"sample")
    need(number(s["start_ns"],1) and number(s["end_ns"],s["start_ns"]),"clock")
    a=d["affinity"]
    need(type(a) is list and all(number(n) for n in a) and a==sorted(set(a))
         and number(s["affinity_count"],1) and s["affinity_count"]==len(a),"affinity")
    need(all(number(s[k]) for k in ("host_bytes","hard_headroom_bytes","usable_bytes","quota_microcores"))
         and s["usable_bytes"]<=s["hard_headroom_bytes"]<=s["host_bytes"]
         and s["quota_microcores"]<=len(a)*1000000
         and (s["pid_headroom"] is None or number(s["pid_headroom"])),"capacity")
    for field,keys,least in (("visible_levels",{"memory","cpu","pids"},0),
                            ("soft_limits",{"AS","CPU","NPROC","NOFILE"},-1)):
        need(set(s[field])==keys and all(number(v,least) for v in s[field].values()),field)
    return d


def receive(submitted,stdout,stderr,meta,wrapper_rc,expected_number):
    """Use original LF request bytes, not the CRLF log copy. Window and one-shot checked by original owner."""
    need(type(wrapper_rc) is int and wrapper_rc==0 and type(meta["rc"]) is int and meta["rc"]==0
         and number(meta["n"],1) and number(expected_number,1) and meta["n"]==expected_number
         and meta["host"]=="10.4.42.241" and meta["request_sha256"]==sha(submitted)==REQUEST
         and meta["stdout_sha256"]==sha(stdout) and meta["stderr_sha256"]==sha(stderr)==sha(b""),"transport")
    return frame(stdout)


def project(b,d,control,now_ns):
    """b must be the same U.b used by the parent. Control is supplied by the original allocator.
    A digest names a verified external document. This callback cannot verify signers.
    """
    raw=(json.dumps(d,separators=(",",":"),allow_nan=False)+"\n").encode()
    frame(raw)
    s,h,c=d["sample"],d["home"],control
    need(c["raw_sha256"]==sha(raw) and c["placement"]==d["placement"]
         and c["home"]==(d["uid"],h["root"],h["device"],h["inode"])
         and c["same_scope"] is True and pin(c["scope_evidence"]),"scope")
    need(number(c["sampled_ns"],1) and c["sampled_ns"]==s["end_ns"]
         and number(c["expires_ns"],1) and number(now_ns,1)
         and s["end_ns"]<=now_ns<c["expires_ns"],"generation")
    # Quota provider certifies the net remaining effective user/group/project
    # and applicable operator caps BEFORE pending disk reservations.
    # An explicit verified absence of a tighter cap is distinct from unknown.
    q=c["quota"]
    need(pin(q["evidence"]) and q["home"]==c["home"] and q["sampled_ns"]==c["sampled_ns"]
         and q["coverage"]=="all-applicable" and q["placement"]==c["placement"],"quota scope")
    def head(key,free):
        k,v=q[key]
        if k=="verified-unlimited" and v is None:return free
        need(k=="remaining" and number(v),"quota "+key)
        return min(free,v)
    scratch=head("bytes",h["free_bytes"])
    nodes=head("inodes",h["free_inodes"])
    cpus=c["spare_cpu_ids"]
    need(type(cpus) is tuple and all(number(x) for x in cpus) and len(set(cpus))==len(cpus)
         and set(cpus)<=set(d["affinity"]),"cpu ids")
    need(all(number(c[k]) for k in ("available","spare_microcores","spare_tasks"))
         and pin(c["commitment_evidence"]) and type(c["commitments"]) is tuple,"accounting")
    # Already-charged bytes are current amounts on the same basis as available.
    # CPU and tasks are independently NET of older reservations. No second debit.
    pending=[]
    ids=set()
    for tag,total,paid,disk_delta,inode_delta in c["commitments"]:
        need(pin(tag) and tag not in ids and number(total,1)
             and all(number(x) for x in (paid,disk_delta,inode_delta)),"commitment")
        ids.add(tag)
        pending.append((tag,total,paid))
        scratch-=disk_delta
        nodes-=inode_delta
    need(scratch>=0 and nodes>=0,"reserved disk")
    micro=min(c["spare_microcores"],s["quota_microcores"],1000000*len(cpus))
    tasks=c["spare_tasks"] if s["pid_headroom"] is None else min(c["spare_tasks"],s["pid_headroom"])
    env=b.Envelope(s["end_ns"],c["expires_ns"],min(c["available"],s["usable_bytes"]),
                   tuple(pending),8<<30,micro,tasks,scratch,nodes,c["same_scope"])
    return s,env,cpus
