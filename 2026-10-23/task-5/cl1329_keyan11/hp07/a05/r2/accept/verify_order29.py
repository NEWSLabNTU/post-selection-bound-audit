"""PC simulation with synthetic counters. Does not enter any holder, registry or live endpoint."""
from pathlib import Path
import os,sys,hashlib,json,types,time,tempfile
from types import SimpleNamespace as NS
from unittest.mock import patch
D=Path('cl1329_keyan11/hp07/a05/r2/accept')
B=D/'hp29'
R=Path('cl1329_keyan11/hp07/a05/r2/origin')
def module(p):
 m=types.ModuleType(p.stem)
 m.__file__=str(p)
 exec(compile(p.read_bytes(),str(p),'exec'),vars(m))
 return m
s=module(D/'schedule29.py')
hp=module(B/'hp25.py')
r=module(D/'receive29.py')
i=module(R/'inputs29.py')
a=module(R/'origin29.py')
k=module(B/'coordinator24.py')
orig=module(B/'origin_inputs24.py')
sup=module(B/'supply25.py')
host=module(B/'host24_r2.py')
q=module(B/'quota26.py')
prep=module(B/'prepare24_split.py')
reg=module(B/'registry24.py')
o=(R/'offer29.json').read_bytes()
offer=json.loads(o)
h=(R/'holder29.json').read_bytes()
offer['common_sha256']=json.loads(h)['common']
common={k:(R/(x+'_r2.json')).read_bytes() for k,x in [('device','device29'),('environment','environment29'),('inputs','inputs_evidence29')]}
start=time.time_ns()
controls='mtr06_resource_clear gpu0_released complete_lifetime available_inodes descriptor_capacity private_output original_identity trusted_imports isolation_ready readonly_sharing weights_deferred external_custody effective_limits peak_bounds_supported no_unresolved_attempt'.split()
dev=dict(run=s.RUN,boot=offer['boot'],holder=offer['holder'],valid_from=start,issue_by=start+10**12,valid_until=start+10**15,runtime='b'*64,domain='c'*64,source_conflicts=0,controls=dict.fromkeys(controls,True),evidence=dict.fromkeys(('technical_review','origin_admission','original_domain'),'e'*64))
obs=dict(ts=time.time_ns(),k6=0)
site,p,c,alloc=s.assemble(offer,dev,start,os.getpid(),obs,'4'*64)
disk=dict(unreflected={'other':1024*s.G,'metadata':s.G},site_net_caps={'group':4*s.G})
raw=i.disk_record(site,p,**disk)
def prior(n):
 return Path('cl131_post_seed2_tools/phase_b/ssh_log',str(n)+'_10.4.42.241','stdout.txt').read_bytes()
a01,a02=prior(9715),prior(9820)
hp.terminal_a02(k,a02,s.sha(a02))
k.k6_terminal(a01,s.sha(a01))
bundle=(B/'bound24_r2.zip').read_bytes()
bound=host.Bound(bundle)
for key in bound.refs:bound.role(key)
fake={key:key.encode() for key in sup.TERMINAL29}
sup.TERMINAL29={key:s.sha(v) for key,v in fake.items()}
def project(*args):
 l,rr=orig.project(*args)
 return l,s.wire(dict(json.loads(rr),k6_overlap_bytes=0))
k.registrar=lambda:NS(project=project)
q._measure=lambda boot:dict(boot=boot,fragment=4096,bavail=400000000,start_ns=time.time_ns(),observed_ns=time.time_ns(),fsize_cap=None)
with tempfile.TemporaryDirectory() as td:
 root=Path(td)
 auth,keep,judge=s.callbacks(root,k,site,p,c,alloc,common,offer,raw,lambda:None)
 args=a.assemble(offer=o,holder=h,common=common,live_site=site,live_schedule=p,allocation=alloc,other_ram={'incremental_reserve':p['concurrent']},costs=c,inputs=i,a01=a01,a02=a02,commitments_pin=s.sha(raw),authenticate=auth,retain=keep,adjudicate=judge,**disk)
 release=sup.release_bytes(fake,common,site,p)
 obj=dict(fake,**common,release=release)
 auth('HP07-a05/MTR06-resource-clear',sup.GPU,obj,{t:s.sha(v) for t,v in obj.items()})
 basis=keep(release)
 left=dict(site,evidence=dict(site['evidence'],mtr_accept_release=basis))
 right=dict(p,release_basis=basis)
 auth('HP07_DISK',s.sha(raw),raw,alloc)
 left,right,quota=q.bind(left,right,**disk,commitments_sha256=s.sha(raw))
 keep(quota)
 x,y=k.project(left,right,c,a01,k.FAILED_E9)
 order=k.order_bytes(alloc,x,y,k.FAILED_E9)
 try:judge(order+b' ')
 except RuntimeError:pass
 else:raise AssertionError
 assert judge(order)==s.sha(order)
 assert auth('K6_EXIT',s.sha(a02),p['k6_status'],'Registry.close')
 j=NS(identity=dict(parent=os.getpid(),coord=s.AUTH,release=s.sha(x),schedule=s.sha(y)),expiry=p['end_ns'],plan=bound.assets['PLAN.tsv'])
 rec,assessment=prep.prepare(host,bundle,j,NS(**json.loads(x),release_pin=s.sha(x)),NS(**json.loads(y),sha256=s.sha(y)))
 v=bound.role
 snapshot,margin,spare=v('phase').prepare(v('inputs'),v('o'),v('resources'),v('activation'),v('adapter'),v('pc'),j.plan,rec,time.time_ns(),assessment)
 print('SIMULATED participant/receiver/scheduler order exact, altered rejected; no registry or source access')
 print('BUDGET',margin,'phases',len(spare),'min',min(spare.values()))
 print('PASS pre-P numeric and administrative interfaces only')
