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
 "4558": [
  "cl_mainline_coord_resume_20261226\\takeover\\SIGNED_AND_DISPATCH_SUPP04_29J.md",
  "c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658"
 ],
 "4559": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt",
  "b230c8ad3ab3653148a37384c6a087b62b5b05bf74408ff0f78bd19aecde7b62"
 ],
 "4622": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "4623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "4626": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_ENDPOINTS_29J.md",
  "7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936"
 ],
 "4627": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_ENDPOINTS_29J.txt",
  "8c9b7983911cf169a6bb74345d6bda5525eb14ab0ece56b9e07807f8de58f276"
 ],
 "4960": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/P06_FIRST_29J.md",
  "6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7"
 ],
 "4961": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_P06_FIRST_29J.txt",
  "c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94"
 ],
 "4962": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/PLAN_29J.md",
  "8f44016b0d44507270abed01a02c5b9624894cf832ffa0c4934a3d64c97a508e"
 ],
 "4963": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_PLAN_29J.txt",
  "b78f8797f6526322a24645edcd36a09258822e39989ef1c9e15531d44fb4f282"
 ],
 "4964": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/live29j.py",
  "3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8"
 ],
 "4965": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/records/first_live.txt",
  "7d3d5dd86ca403df8f3d515bea18d089ecd72b08cbdccab013630597310fd779"
 ],
 "4966": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/HANDOFF_P09_ENDPOINTS_29J.md",
  "b1d7bdabfed165aa5a663ccce3ee44453110084b3b85338fa931544504a7ab2f"
 ],
 "4967": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29j/CLAIMS_HANDOFF_P09_ENDPOINTS_29J.txt",
  "089bbc38ebfd368e31ecf8e63150985d4a17646711c44c619c412f4563c81ee7"
 ],
 "4968": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py",
  "5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41"
 ],
 "4969": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/HANDOFF_P09_MUTEX_29J.md",
  "90ee24434f2eb88ed150263991a90597bf04da7ba538d5b4f958d068c1135bf3"
 ],
 "4970": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/CLAIMS_HANDOFF_P09_MUTEX_29J.txt",
  "3a4a1f3eec296b7bdd864f37ce210161a0f5530fd1447e0eae630aafb4e0b2f1"
 ],
 "4971": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records/first.txt",
  "5c2d32cb49c4e3f49e7df4d741543bd91db087cbb80a59f275088d5a18136d12"
 ],
 "4972": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_FIRST.md",
  "73a7751d51847a4ebdec6c486884e8effbc1d789a974dc11e78fed4adf969d96"
 ],
 "4973": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_PENDING.md",
  "942601c040920a37f11953da7a9836cf0033a570b2330d99c21544e949639802"
 ],
 "4974": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_FIRST.txt",
  "3eb6dd6ea95577fd12bfd70616db8062e1a319d26eef2ca98e1ab2ae0dc7599e"
 ],
 "4975": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_PENDING.txt",
  "9774267745881f9ceacf67f23141404e6628ac2fca49f7d7f1a0c4402ce7ffb3"
 ],
 "4976": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "4977": [
  "cl_supp04_paired_futures_20261229\\paired_b2.py",
  "5d96cc189d2e51233f00a86c2083eee5791f5fdc5c65820defb8655296a85e34"
 ],
 "4978": [
  "cl_supp04_paired_futures_20261229\\records\\b2\\timing.txt",
  "c4de53a8ab9b64d20a892f24efa4fb438149eba0a8e00633df796e876235ec28"
 ],
 "4979": [
  "cl_supp04_paired_futures_20261229\\records\\evidence.txt",
  "6a8c2e4a10dbd268a2e8f034e804f5444363cda0e1215562ca66f494422294a4"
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

for j in [4558,4622,4626,4960,4969]:pair(j)
for first,letter in [(4972,4974),(4973,4975)]:
 check('receipt sha',v[letter].splitlines()[1],'draft sha256 after fill: '+pins[str(first)][1])
 check('approved receipt',v[letter].strip().splitlines()[-1],'RESULT: PASS')
check('P06 first refusal', v[4963].strip().splitlines()[-1], 'RESULT: REFUSE')
check('reason','claim C6131 failed' in v[4963] and 'flags: 1\n' in v[4963],True)
check('location',[n for n,l in enumerate(v[4976].splitlines(),1) if l.startswith('OUTER =')],[21])
check('P09 first refusal',v[4967].strip().splitlines()[-1],'RESULT: REFUSE')
ix=list(map(int,re.findall('(?m)^line ([0-9]+):',v[4967])))
check('cites',ix,[54,64,67,72,76,77,78,81,82])
for j in ix:
 l=v[4966].splitlines()[j-1]
 check('line '+str(j),l.startswith('SUPERSEDED-OK ') and bool(re.search(r'。 \[C\d+\]',l)),True)
check('local mutex',v[4971].strip().splitlines()[-1],'RESULT: PASS')
for i in [4977,4978,4979]:check('supp04 '+str(i),pins[str(i)][1] in v[4972],True)
check('exception', 'negative_cost=-A*cost' in v[4977].splitlines()[221] and 'TypeError: The numpy boolean negative' in v[4978],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
