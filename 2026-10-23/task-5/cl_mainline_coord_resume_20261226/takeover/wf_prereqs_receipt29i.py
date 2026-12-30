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
 "4250": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/preflight_241.sh",
  "5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09"
 ],
 "4251": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/records/request_r2.txt",
  "b06c05b19bb850da24f3ffea321dd83f683b8d3f08082c10650a517689587b01"
 ],
 "4260": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_READY_ORDER_29I.md",
  "1f5e69ed940fd2298cdd847cbfb0b27defbc68e346a91f8023bc9ec941653f0b"
 ],
 "4261": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_READY_ORDER_29I.txt",
  "b6509a50bd99292f14231b69957544617b6583b61538e69a9d135bae5fdf0706"
 ],
 "4302": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/HANDOFF_AB_ACTIONS_29I.md",
  "5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8"
 ],
 "4303": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/CLAIMS_HANDOFF_AB_ACTIONS_29I.txt",
  "aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf"
 ],
 "4304": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12767_10.4.42.241/meta.json",
  "6bb4b0e0c091efeef8a858df1bffc28b7a1bab1e8b4df589d7b394460de57c95"
 ],
 "4305": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12767_10.4.42.241/request.txt",
  "d7233277bae56c1628f6be469b2d4768d431d6bc9f1693ce11c87c654aedc77d"
 ],
 "4306": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12767_10.4.42.241/stdout.txt",
  "058b9fa4e33f47eefef74f99f7a2dbaaf7a7fa14422f58cd894751b75d1315e6"
 ],
 "4307": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12767_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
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

for j in [4260,4302]:pair(j)
m=json.loads(v[4304])
check('n',m['n'],12767)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4250'][1])
check('logged request LF',sha(v[4305].encode()),pins['4250'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4306+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4307]),'expected 0 on success')
check('rc',m['rc'],0)
check('stderr',v[4307],'')
route=json.loads(v[4250].splitlines()[6][6:])
facts={k:'REGULAR' for k in route['fixed']}
facts.update({k:'MATCH' for k in list(route['code'])+['source_manifest']})
head,raw=v[4306].split(' ',1)
check('key',head,'WF_P12_PREREQ')
check('packet',json.loads(raw),dict(code=0,data_opened=False,facts=facts,input_digests_checked=False,read_authorized=False))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
