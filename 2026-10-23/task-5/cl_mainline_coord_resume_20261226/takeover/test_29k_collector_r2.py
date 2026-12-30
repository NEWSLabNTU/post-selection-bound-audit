from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4774": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4777": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "4778": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_FOREGROUND_29K_r2.txt",
  "5f91c8c36be4ca17d489b4a99596fdc6ba1e1da185189950dddda7d7c885cbfc"
 ],
 "4780": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stdout.txt",
  "17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4856": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "4857": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_FRONT_29K.txt",
  "d4b5d067267ff4e45780cd4d50ff48b3597dea31fbc461739c44cc336fa5bc64"
 ],
 "4881": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/stdout.txt",
  "4b48ae4593065350125a9445e99a71eedcc1a7f7febde97595330d2bdf7f95ee"
 ],
 "4888": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12781_10.4.42.241/request.txt",
  "a329c516b92c5d6df0b71dc0d8df7aadc8b9985edf0a1b53028319fe0a5b717b"
 ],
 "4889": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12787_10.4.42.241/request.txt",
  "548e186785a7f6a86a74dd5780241889c4e2bd324419ea54b6ad0e7e3f28c4c2"
 ],
 "4982": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_29K_terminal_pc.py",
  "c2b2f4a05c5d4a84e3672ae11cfed3034ca10e15641b4d589d9ec89d295b0cbd"
 ],
 "5044": [
  "cl_mainline_coord_resume_20261226\\takeover\\collect_29k_time_r2.py",
  "fb2b99bb6d2e0e690ec3f26e7843b1677d390548e7d43302cb179e37874020ea"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4777,4856]:pair(j)
from copy import deepcopy
from types import ModuleType
from tempfile import TemporaryDirectory
z=ModuleType('receipt')
z.__file__=pins['5044'][0]
exec(compile(v[5044],z.__file__,'exec'),vars(z))
for i,p in enumerate(z.expected):
    z.request(p)
    check('pinned metadata tuple',[p['raw'],p['request'],p['start'],p['bind']],[pins[str((4774,4835)[i])][1],pins[str((4888,4889)[i])][1]]+[json.loads(v[(4780,4881)[i]])[k] for k in ('start_ns','bind')])
    ss={k:dict(misses=0,status='ok',seconds=2.75 if k=='total' else .1,tree_peak_rss_bytes=2**31) for k in z.labels}
    d=dict(attempt=p['tag'],start_ns=p['start'],bind=p['bind'],end_ns=p['start']+3*10**9,elapsed_ns=3*10**9,max_child_rss_bytes=2**31,state='COMPLETE',rc=0,
           report=dict(terminal='ok',worker_exit=0,unmeasured=[],failed_stages=[],sample_misses=0,stages=ss))
    if i:d['journal']=dict(last=['returned','worker'],events_per_role=dict(history=11716,trajectory=35148,read=1,consume=1))
    with TemporaryDirectory() as td:
        root=Path(td)
        so=json.dumps(d).encode('ascii')
        (root/'stdout.txt').write_bytes(so)
        (root/'stderr.txt').write_bytes(b'')
        m=dict(n=p['n'],host='10.4.42.241',rc=0,request_sha256=p['raw'],stdout_sha256=sha(so),stderr_sha256=sha(b''))
        (root/'meta.json').write_bytes(json.dumps(m).encode())
        res=z.ingest(p,root)
        check('mock rendering '+p['tag'],all(x in res for x in (p['model'],'2.750000 s','3.000000 s','2.0000 GiB')),True)
        m['rc']=1
        (root/'meta.json').write_bytes(json.dumps(m).encode())
        try:z.ingest(p,root);ok=False
        except ValueError as e:ok=str(e)=='ssh'
        check('bad ssh',ok,True)
    for way,x,reason in [('attempt','X','identity'),('bind','other','identity'),('start_ns',0,'identity'),('state','RUNNING','remote'),('rc',1,'remote'),('report.worker_exit',1,'worker'),('report.failed_stages',['read'],'measurement'),('report.unmeasured',['total'],'measurement'),('report.sample_misses',1,'measurement'),('report.stages.total.tree_peak_rss_bytes',0,'peak'),('report.stages.read.status','failed','stage'),('report.stages.read.misses',1,'stage'),('report.stages.total.seconds',4.5,'bounds'),('report.stages',{},'stages')]+([('journal.last',['complete','read'],'closed'),('journal.events_per_role.trajectory',35147,'roles')] if i else []):
        g=deepcopy(d);a=g;parts=way.split('.')
        for key in parts[:-1]:a=a[key]
        a[parts[-1]]=x
        try:z.validate(g,p);seen='accepted'
        except ValueError as e:seen=str(e)
        check(way,seen,reason)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
