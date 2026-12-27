"""Research10 scheduler. Format one local 139 group-idle handoff only.
No network, launcher, queue, retry or scientific release. The original
operator must check current priority, locks, quotas, CPU and competing I/O
at the actual handoff. This program cannot establish those facts itself.
"""
from datetime import datetime
from pathlib import Path
import hashlib,json,os,re,sys,time
D=Path(__file__).resolve().parent
P=D.parents[1]/"cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod"
OUT=D/"decision08p"
pins={"science07":"c3ec43fe29f809c3111faf5278ee1886715a3488a4b43dae9b8fd8fb14255eae",
      "common":"f68bcda9cf53bf3c0abe7c973baa7a25095f0aea0ef2dac335638e38ee39eaa5",
      "facts06":"8f221a2154e0ac291e7b90758a9bfdfc4e6ff26c96ddf93900e81d1d7fc426a7"}
msg="4e80a72d49d57a5a80ead6a72a90b43372d6dd49762cfe000724c1be82b42fea"
prio="97a432d6400ae97eac15bdc4f3b665ba9a799afbc435e0ed84465570362fd39b"
run="MT139-CL1311-08-a01"
def digest(b):return hashlib.sha256(b).hexdigest()
def need(test,label):
    if not test: raise ValueError(label)
def exact(p,h):
    b=p.read_bytes()
    need(digest(b)==h,p.name)
    return b
def build(raw):
    lines=raw.decode("ascii").splitlines()
    start,end=(datetime.fromisoformat(l).timestamp() for l in (lines[0],lines[-1]))
    for dev,root,amount in (("/dev/sdb1","/mnt/wd",130839504596),("/dev/sda1","/home",32000000000)):
        (name,free,inodes,where),=[s.split() for s in lines if s.startswith(dev+" ")]
        need(name==dev and where==root and int(free)>=amount and int(inodes)>=25000,dev)
    rows=[s for s in lines if s.startswith("epoch_ns ")]
    need(len(rows)==2,"two observations")
    stamps=[]
    for s in rows:
        match=re.fullmatch(r"epoch_ns (\d+) ram (\d+) gpu 0, GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6, 580\.105\.08, (\d+), (\d+) apps (\d+)",s)
        need(match,"identity")
        ns,ram,free,util,busy=map(int,match.groups())
        need(ram>=24*2**30 and free>=12288 and util==busy==0,"unavailable")
        stamps.append(ns)
    lo=stamps[0]//10**9
    need(start<=lo and stamps[1]-stamps[0]>=10**9 and stamps[1]//10**9<=end,"clock")
    # Seven days is this group's outer availability, not the measured run time.
    hi=lo+7*86400-300
    sched=dict(from_ns=lo*10**9,expires_ns=hi*10**9,duration_ns=120*3600*10**9,
        resource_proof=digest(raw),priority_proof=prio,peak_proof=None,
        mode="group_idle",exclusive=False,peak_mib=None,margin_mib=None,
        host_bytes=24*2**30,cpu_io_ok=True,priority_clear=True)
    record=dict(challenge=msg,run=run,common_sha=pins["common"],resource="RESERVED_08",
                valid_from=lo,valid_until=hi,schedule=sched)
    return (json.dumps(record,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def handoff(tag,receipt_sha):
    need(re.fullmatch(r"resources\d{2}",tag) and int(tag[-2:])>=3,"original next handoff only")
    need(not any(P.glob("received.*")),"already tendered")
    exact(P/"slot.py","859a5204136803d26e7407f3b55089c597143856095586d98abd23a7d573eee5")
    exact(P/"contact08.py","7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33")
    exact(P/"challenge.json",msg)
    exact(D/"PRIORITY139_08.md",prio)
    exact(D/"OWNER08P_r2.txt","aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2")
    for key,h in pins.items():exact(OUT/(key+".json"),h)
    exact(P/(tag+".cmd"),"3b7c5f3ab30e98b1addfcd98b2d6d8e8f92a901646d75f5e0e13f76196700f84")
    t0,t1,rc=json.loads((P/(tag+".status")).read_bytes())
    need(rc==0 and not (P/(tag+".err")).read_bytes(),"receipt")
    raw=exact(P/(tag+".out"),receipt_sha)
    b=build(raw)
    # Compare elapsed intervals on their own clocks, not PC time against 139.
    begin,finish=map(lambda s:datetime.fromisoformat(s).timestamp(),(t0,t1))
    need(begin<=finish<=time.time()<=finish+300,"fresh handoff")
    need(abs(finish-datetime.fromisoformat(raw.decode().splitlines()[-1]).timestamp())<=300,"clock skew")
    with (OUT/"resource.json").open("xb") as f:
        f.write(b);f.flush();os.fsync(f.fileno())
    exact(OUT/"resource.json",digest(b))
    print("resource",digest(b),"source",receipt_sha,"challenge",msg)
if __name__=="__main__":handoff(*sys.argv[1:])
