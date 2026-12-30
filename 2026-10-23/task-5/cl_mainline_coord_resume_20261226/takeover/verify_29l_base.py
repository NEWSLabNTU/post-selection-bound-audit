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
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4622": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "4623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "4969": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/HANDOFF_P09_MUTEX_29J.md",
  "90ee24434f2eb88ed150263991a90597bf04da7ba538d5b4f958d068c1135bf3"
 ],
 "4970": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/CLAIMS_HANDOFF_P09_MUTEX_29J.txt",
  "3a4a1f3eec296b7bdd864f37ce210161a0f5530fd1447e0eae630aafb4e0b2f1"
 ],
 "5042": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "5043": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_P09_ORIGIN_29K.txt",
  "e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "5181": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt",
  "6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4"
 ],
 "5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "5183": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/HANDOFF_P09_ORIGIN_29K.md",
  "7a830f1731610e4f521b72e9c6f017b372286ed06901c89a09c5b7b0e3b1d8e9"
 ],
 "5184": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/CLAIMS_HANDOFF_P09_ORIGIN_29K.txt",
  "b895eac957d3058743c7fcebaae2dbad7c797f33db69c70ca90c4038d20a59c0"
 ],
 "5185": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/cursor29k.py",
  "d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29"
 ],
 "5186": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/accept29k.txt",
  "c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509"
 ],
 "5187": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29k/records/first_29k.txt",
  "ca91afa39de8c0449eaa4c1798ff6c7c7c2a342add328411375f2ab87afbe7d2"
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

for j in [4622,4969,5042,5160,5180,5183]:pair(j)
for d,f in [(5180,3895),(5180,5182),(5180,5186),(5183,5185),(5183,5187)]:
    check('pinned '+str(f),any(' | sha | ' in l and l.endswith(' | '+pins[str(f)][1]) for l in v[d].splitlines()),True)
for i in (5186,5187):check('raw case result '+str(i),v[i].strip().splitlines()[-1],'RESULT: PASS')
check('case count','TOTAL PC cases 98 unique 98' in v[5186],True)
check('first',v[5182].splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
check('candidate_body',v[5182].splitlines()[-1],'P06_BASE_PY')
code='\n'.join(v[5182].splitlines()[4:-1])
ast.parse(code)
check('forbidden calls',sorted(x.func.attr for x in ast.walk(ast.parse(code)) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute) and x.func.attr in ('system','execv','popen','unlink','remove','rmdir','kill','walk','listdir','makedirs','replace')),[])
check('no package activation',[a.name for x in ast.walk(ast.parse(code)) if isinstance(x,(ast.Import,ast.ImportFrom)) for a in x.names if a.name in ('numpy','h5py','torch')],[])
check('held owner','241 环境由 118 原岗量、统筹核' in v[4038],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
