"""PC only. Bind the verified active-C interval without touching the 08 release."""
from pathlib import Path
import sys, json, time, os, hashlib
from datetime import datetime
H=Path(__file__).resolve().parent
assert hashlib.sha256((H/'slot_trace07_139.py').read_bytes()).hexdigest()=='998bf35fdb9330be10227dd677688727cc017df510c6ed89409922f906881b18'
sys.path.insert(0,str(H))
import slot_trace07_139 as p
p.verify_previous()
prior=json.loads(p.exact(H/'review_trace139r1.json','b7d34bce6c4afd9b56aa206c529551d31ecd7fdd7dac8e17976d86a8a903428f'))
for n,k in [('DECISION_07B.md','request'),('OWNER08P_r2.txt','owner'),('DIAG07_HANDOFF.md','handoff')]:
    p.exact(H/n,prior[k])
t=p.MT/'trace139r2'
manifest='4f59b50e05e000133d1f2922e4b4c9b9afb36cd51432c227da065485a432d922'
pkg='d0e2db6f4c38038f265f8a70cc5033631d29cd69761cfb7f0bdb3a31fc686547'
for line in p.exact(t/'REVIEW.sha256',manifest).decode().splitlines():
    pin,name=line.split('  ')
    p.exact(t/name,pin)
for n,h in json.loads(p.exact(t/'FILES',pkg)).items():p.exact(t/n,h)
b=p.ORIGIN/'trace139r2_joint'
p.exact(b.with_suffix('.cmd'),'348265cbe40f7c18e9239eae151b6aa35a22288e388a3062a635f30ae5515cfd')
joint='4e1317db361ede3bcc0a00908f2284fb99d6473b1d48db21f42afb49f6e0b232'
receipt=p.exact(b.with_suffix('.out'),joint)
beg,end,rc=json.loads(p.exact(b.with_suffix('.status'),'14747aa62d853993348dc96b5ebcba2051108e9d966ff0dffc07e0b343ecc193'))
assert rc==0 and not b.with_suffix('.err').read_bytes() and b.with_suffix('.input.sha256').read_bytes()==p.sha(b'').encode()
assert datetime.fromisoformat(end).timestamp()<=time.time()<datetime.fromisoformat(beg).timestamp()+1800
obs=[s.replace(',','').split() for s in receipt.decode().splitlines() if s.startswith('sample ')]
assert len(obs)==4 and all(v[2:7]==['731','438340',p.GPU,'580.105.08','25656'] and v[9]=='[6444]' for v in obs)
epoch=int(obs[-1][1])
assert epoch==1797782323185479790 and min(int(v[11]) for v in obs)>=40<<30
assert min(int(v[6]) for v in obs)-12288-(12288-6444)==7524
assert not any((p.ORIGIN/('trace139r2_issue.'+ext)).exists() for ext in ['cmd','status','out'])
r={k:prior[k] for k in ('review','scope','seed','host','run','request','owner','handoff','original_review','resource08','require07','mode','sample_mib','margin_mib','trace_mib','trace_bytes','scientific_release','allow_retry')}
r.update(manifest=manifest,package=pkg,joint=joint,check_receipt=p.sha((t/'fixture_c.txt').read_bytes()),
         slot_formatter=p.sha(Path(__file__).read_bytes()),require08=['formal_verified','same_active_certificate_producer','no_hold','no_common_stop','fresh_resource_check'],
         c_observed_mib=6444,c_growth_mib=5844,c_bytes=24<<30,unmodified_08_final_check_mib=24576,prior_C07_end='UNKNOWN')
review=p.pack(r)
s=dict(seed='07',run=r['run'],resource_sha=joint,package=pkg,budget_sha=p.sha(review),sample_sha=p.SAMPLE,
       sample_mib=6718,margin_mib=5570,trace_mib=12288,trace_bytes=p.RAM,upper_bound=False,
       continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True,
       start08=p.START,issue08=p.ISSUE,boot='b35a1891-b2cd-4c17-b713-602f9e4d28bc',epoch_ns=epoch,
       from_ns=epoch,until_ns=epoch+p.WINDOW,reserve_ns=p.DURATION,parent_pid=4021607,parent_tick=1141562446,
       c_pid=3217429,c_tick=1142361740,windows=731,actions=438340,c_mib=6444,c_budget_mib=12288,c_bytes=24<<30,
       other_unfunded_bytes=0,other_unfunded_mib=0)
sys.path.insert(0,str(t))
import sharing139
assert sharing139.ticket(p.pack(s),receipt,pkg,p.sha(review))==s
for name,data in [('review_trace139r2.json',review),('slot_trace07_139c.json',p.pack(s))]:
    dest=H/name
    with dest.open('xb') as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    p.exact(dest,p.sha(data))
    print(name,p.sha(data))
print(epoch,s['until_ns'],s['reserve_ns'],pkg)
