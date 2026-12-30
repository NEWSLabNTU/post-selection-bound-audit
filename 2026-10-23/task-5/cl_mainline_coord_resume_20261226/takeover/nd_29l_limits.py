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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5420": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "5424": [
  "cl_mainline_coord_resume_20261226\\takeover\\verify_nd_site_29l.py",
  "404ebb0c69fbccc288989f41437c59ee91696a87afc338abd5202ce111977b7a"
 ],
 "5425": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/verify_nd_site_29l.txt",
  "46c3db5ada5354babbdead698d1e6c14b145ee9d121d2031a60c9a318a5932a1"
 ],
 "5430": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md",
  "899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6"
 ],
 "5431": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_RESERVATION_29L.txt",
  "a820d76d305c40960db199ce4b6a4f6ec6b66a06b69c87de3545fa87a5ada090"
 ],
 "5433": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_CLOCK.md",
  "93d7da407ea9eed267eae17bbaf49a1a518f86937fa6f815024dc9040e4d2c0c"
 ],
 "5434": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_CLOCK.txt",
  "c61a58091938bc59c8f400c0c4aebcbb56b770fa5dce2a985da22ccf69fdf704"
 ],
 "5435": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "5436": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "5437": [
  "cl1329_keyan11/aux_29l_site/verify_site_v2.py",
  "f0960abebabd6c25854a79be3c90c107413ae9616bd6a4f30e65ffd542208035"
 ],
 "5438": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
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

for j in [5430,5433,5435]:pair(j)
for node in ast.parse(v[3895]).body:
    if isinstance(node,ast.Assign) and node.targets[0].id in ('RM','DENY'):
        pat=ast.literal_eval(node.value.args[0])
        check('C3895 '+node.targets[0].id,re.findall(pat,v[5413]),[])
check("run proof",v[5425].strip().splitlines()[-1],"ACCEPTED_CHECK 46")
for i in (5420,5438):
    check('PASS %s'%i,'RESULT: PASS' in v[i].splitlines(),True)
    check('exit %s'%i,v[i].strip().splitlines()[-1],'exit observed 0 expected 0')
for i in (5413,5437):
    check('linked %s'%i,pins[str(i)][1] in v[5438],True)
check("cold", "random before guard observed (True, ('Generator', 'PCG64'))" in v[5438],True)
for j in ('STORED','HOLD'):
    check(j,'AUX29L-ND01 '+j in v[5413],True)
check("hardware", all(s in v[5413] for s in ('-ge 10485760','-ge 16777216','CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1','nice -n 19','timeout 3600s','mkdir -m 700')),True)
for name in ('claimed_nd_site.json','admin_nd_site.json'):
    check(name,(Path(pins['5414'][0]).parent/'records'/name).exists(),False)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
