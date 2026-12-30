from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3319": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "3353": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "3404": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child_open.py",
  "cb1a88ac50e50c72c55866711e74c5606f11b3a724ef45a109c504eff7eaf3c1"
 ],
 "3422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/standin_sup_open.py",
  "b653a4d3584690a610ffafef45229c375c1bdcb41fb194d3df4af2e4ac6e90e1"
 ],
 "3426": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_open.tsv",
  "bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import os,json
for n in (3319,3353,3404,3420,3421,3422,3426):raw(n)
import supervise_p12_open as s
labels=['total','read','project-and-draw']+[w+'/'+step for w in ('AB','none','A','B')
           for step in ('generate','fit-combine','fixed','profile')]
expected_rows={k:dict(seconds=2,tree_peak_rss_bytes=4096,misses=0,status='ok') for k in labels}
after=s.meter.after_wait
launch=s.subprocess.run
order=[]
messages=[]
def wait(*args,**kwargs):
    p=launch(*args,**kwargs)
    order.append(('waited',p.returncode))
    messages.append(p.stdout)
    return p
def counted(report,code):
    order.append(('after_wait',code))
    return after(report,code)
s.subprocess.run=wait
s.meter.after_wait=counted
for case,cell,rc,status in (
        ('hook','Wayformer',0,'ok'),
        ('normal','AutoBot',0,'ok'),
        ('late','AutoBot',17,'incomplete'),
        ('missing','AutoBot',0,'incomplete'),
        ('failure','Wayformer',1,'incomplete'),
        ('repeat','Wayformer',1,'incomplete')):
    order.clear()
    os.environ['P12_SUPERVISION_CASE']=case
    script=D/('audit_child_open.py' if case=='hook' else 'standin_sup_open.py')
    r=s.supervise(cell,script)
    print('raw receipt',case,json.dumps(r,sort_keys=True),flush=True)
    ck(case+' one real wait before one after_wait',order,[('waited',rc),('after_wait',rc)])
    ck(case+' receipt status',(r['worker_exit'],r['terminal']),(rc,status))
    expected={k:v.copy() for k,v in expected_rows.items()}
    if case=='missing':expected['read']['seconds']=None
    ck(case+' exact output fields, values and omissions',r==dict(stages=expected,terminal=status,
       worker_exit=rc,sample_misses=0,failed_stages=[],unmeasured=['read'] if case=='missing' else []),True)
    ck(case+' no extra child text or injected values',b'SYNTHETIC-PRIVATE-FIELD' in messages[-1],False)
    wire=json.loads(messages[-1])
    ck(case+' only meter fields',sorted(wire)==sorted(('completed','terminal','stages','failure_class',
         'resource_error','failed_stages','sample_misses','unmeasured')) and
         set(wire['stages'])==set(labels) and all(set(v)=={'seconds','tree_peak_rss_bytes','misses','samples','status'}
                        for v in wire['stages'].values()),True)
    if case=='late':ck('byte-identical meter before exit',messages[1]==messages[2],True)
ck('child attempts',len(messages),6)
for n in (3319,3353,3404,3420,3421,3422,3426):raw(n)
print('RESULT: PASS')
