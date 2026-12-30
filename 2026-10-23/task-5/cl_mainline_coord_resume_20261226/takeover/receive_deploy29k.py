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
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4642": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29k.json",
  "d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f"
 ],
 "4644": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv",
  "3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776"
 ],
 "4647": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "4657": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/config.json",
  "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
 ],
 "4658": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json",
  "c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"
 ],
 "4660": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_METER_FIRST_29K.md",
  "2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f"
 ],
 "4661": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_METER_FIRST_29K.txt",
  "6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362"
 ],
 "4670": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/FILES.tsv",
  "dd2c4e0a56e37054656fe2dacbf5e1bb15a37f9c97101c9fbfe3a98b23e957aa"
 ],
 "4674": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/request.sh",
  "1f246cfee988e751c35014d33ad3793d0723395419ec040f125f814a8fc1403f"
 ],
 "4675": [
  "cl_mainline_coord_resume_20261226\\takeover\\verify_stage_29k.py",
  "ca951a75abc62157221f4ad9e647b5e8a6a52cc9cf56b903548bcb996677ff96"
 ],
 "4676": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/verify_stage_29k.txt",
  "c2bd482c071d6996b693b2d679fe78cddd1e89af6cc057eaff899e77bce07e29"
 ],
 "4677": [
  "cl_mainline_coord_resume_20261226\\takeover\\ab_evidence29k/verify_sources.py",
  "e3b302175fcf48126dca950d64c61017662163b6f989e1aef3888dd352edc4c7"
 ],
 "4678": [
  "cl_mainline_coord_resume_20261226\\takeover\\ab_evidence29k/records/first.txt",
  "3e177851e9ba18b6ed323996f39c0c97c15369270e757252c956a4ef64675051"
 ],
 "4681": [
  "cl_mainline_coord_resume_20261226\\takeover\\abdeploy29k/records/test_host_r2.txt",
  "889fef55cd4b685ee3135e074310f4a91b6c6fdad6809b93f9c16cfe7a591af9"
 ],
 "4698": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_DEPLOY_AB_29K_r6.md",
  "3424575c5f9d58f05de99f56f72bb5ab29dc89f7d582c6ac58a6b5077ec92901"
 ],
 "4699": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_DEPLOY_AB_29K_r6.txt",
  "c15217fa18565de68f7d2db2131e8c543b3eacbc431e739020ec2cd0e5395392"
 ],
 "4700": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12776_10.4.42.241/meta.json",
  "917e8feebe978c140b883a8bf098cbdb1d3eaa9e7603e300dec4968e45e8604f"
 ],
 "4701": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12776_10.4.42.241/stdout.txt",
  "963d61504734671a41a4a6b554ab973430a4a7ecdbfc334573db5c28d66016af"
 ],
 "4702": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12776_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4703": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12776_10.4.42.241/request.txt",
  "7cfdfba22e1f6c15dac633d0c534d39f133021ab91c4f281ea820909f7ecfb3f"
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

for j in [4660,4698]:pair(j)
def meta(base,r,expect_rc=0): 
 m=json.loads(v[base])
 check('request identity',m['request_sha256'],pins[str(r)][1])
 check('logged request LF',v[base+3],v[r])
 check('exit',m['rc'],expect_rc)
 check('stdout digest',m['stdout_sha256'],pins[str(base+1)][1])
 check('stderr digest',m['stderr_sha256'],pins[str(base+2)][1])
 check('stderr empty',v[base+2],'')
 check('host',m['host'],'10.4.42.241')
 print('time',m['start'],m['end'])
 return json.loads(v[base+1])
g=meta(4700,4674)
check('deployment state',g['state'],'SOFTWARE_READ_BACK')
check('shape',[g[i] for i in ('files','dirs','bytes')],[53,39,394845])
check('bundle',g['bundle_sha256'],pins['4670'][1])
check('stage',g['stage_sha256'],pins['4644'][1])
check('python',g['python'],[3,10,22])
check('cpu capacity',g['cpus_in_affinity']>=1,True)
check('ram',g['available_host_bytes']>0,True)
print('root:',g['root_dev_ino'],g['uid'],'available:',g['available_host_bytes'],'free',g['free_B_inodes_after'])
check('first trace',v[4678].strip().endswith('PASS static provenance only. No site verification or permission inferred.'),True)
check('configs',[sha(Path(pins[str(i)][0]).read_bytes()) in v[4647] for i in [4657,4658]],[True,True])
check('env',[json.loads(v[4658])['versions']['python'],json.loads(v[4658])['versions']['numpy']],['3.10.22','2.2.6'])
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
