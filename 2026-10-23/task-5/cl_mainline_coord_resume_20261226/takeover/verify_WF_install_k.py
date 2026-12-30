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
 "4701": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12776_10.4.42.241/stdout.txt",
  "963d61504734671a41a4a6b554ab973430a4a7ecdbfc334573db5c28d66016af"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4785": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/WF_29K_STAGE.tsv",
  "91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299"
 ],
 "4786": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/WF_29K_RUNTIME.tsv",
  "e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e"
 ],
 "4817": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/FILES.tsv",
  "c914a80b23111ecf0ad3a6ad2d112448acd65106d63c11814fd7e654c1f19a0b"
 ],
 "4821": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/request.sh",
  "9c94d97ac64b34cd54187364fd12a3159d3fc537bd3e2ed9f4106c50c95861f5"
 ],
 "4832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/verify_WF_bundle_k_r2.txt",
  "835e1b0df88636368afd00f37ce08a826203558c1f5c21bf897688397ad12eb7"
 ],
 "4833": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ],
 "4834": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/CLAIMS_HANDOFF_WF_29K_r2.txt",
  "b37d8c1fdfc2ad942acee939be48691c848aed748cf653d5a3ad2d04a5991b61"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4836": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "4837": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/build.py",
  "1bd976b634a3c2652832a8ea7f5a9654c202c886c7833cefd6504834769a49e3"
 ],
 "4838": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/wf.in",
  "c193177862f68cdfb8316022e732d8fcd1b86a3355b235867f62a4eae84d4c36"
 ],
 "4839": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/check.py",
  "554762b4c9b45cd07f016e8513e841bfd32b398f5efe1a27e86cd872a00d31aa"
 ],
 "4840": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/PLAN.txt",
  "95ccbd1a1b3cd506b115edf6bc98c2802a43b1ca36f1c2eeae76b2e511e70601"
 ],
 "4841": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/records/pre.txt",
  "821b36d6ed176fab4910520685a149987342df5e9106823b880f08798d709318"
 ],
 "4842": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/records/first.txt",
  "841c42cc5a2aec7dabafb711d3b70926c31eb87ee8401c846df7bf918d24ac09"
 ],
 "4843": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/records/rc.txt",
  "382bb5744ab98a24a9ff03d38766d260384c5af3eb9ba10a85811c129c302749"
 ],
 "4844": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/pin_posix.py",
  "4c10318735554852c3e4f15a1852032621d411d4fe9c76baa89dc225c9fc8b3e"
 ],
 "4845": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/records/pin_posix.txt",
  "2be19749498edc558fa42ee0e4d5591da5251cd0a9bac3e2f7d89611636f27f5"
 ],
 "4848": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_INSTALL_29K_r2.md",
  "f8fc9f1adfbe9a389d380d279257ba8f74eb2969ef129cd67307c046894a0e63"
 ],
 "4849": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_INSTALL_29K_r2.txt",
  "e2497ae7bb51f2609532c2170c90e55c594d7e292a7211b5e3beb73b1bef336e"
 ],
 "4850": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12785_10.4.42.241/meta.json",
  "19fc7497b6473e669f2655c69e6c833a78297b5efc0a0effb85ba6ee025505eb"
 ],
 "4851": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12785_10.4.42.241/stdout.txt",
  "4431f16f4ceef35fe9b974591520158b6726045bcfbbb38129d5eec409ddec67"
 ],
 "4852": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12785_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4853": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12785_10.4.42.241/request.txt",
  "171e0ff0c200a156e6c9f5e98a5970111f49607b458fff963c7816a7496926f7"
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

for j in [4833,4848]:pair(j)
def meta(base,r,expect_rc=0): 
 m=json.loads(v[base])
 check('request identity',m['request_sha256'],pins[str(r)][1])
 check('logged request LF',v[base+3]==v[r],True)
 check('exit',m['rc'],expect_rc)
 check('stdout digest',m['stdout_sha256'],pins[str(base+1)][1])
 check('stderr digest',m['stderr_sha256'],pins[str(base+2)][1])
 check('stderr empty',v[base+2],'')
 check('host',m['host'],'10.4.42.241')
 print('time',m['start'],m['end'])
 return json.loads(v[base+1])
d=meta(4850,4821)
check('install',[d[k] for k in ('uid','state','files','dirs','bytes','bundle_sha256','stage_sha256','runtime_sha256','python')],[1000090,'SOFTWARE_READ_BACK',32,21,225396,pins['4817'][1],pins['4785'][1],pins['4786'][1],[3,10,22]])
check('private',d['ancestor_modes'],['0o700'])
check('own roots',d['root_dev_ino'] != json.loads(v[4701])['root_dev_ino'],True)
check('meter both',[all(pins[str(i)][1] in v[q] for i in (4783,4785,4786)) for q in (4835,4836)], [True,True])
print('resources',d['available_host_bytes'],d['cpus_in_affinity'],d['free_B_inodes_after'])

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
