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
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4262": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh",
  "752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb"
 ],
 "4275": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_SOFTWARE_ORDER_29I_r2.md",
  "d5900fb74b21034a5b0372bd162e8bdfbe2d15f7e6f9bd29fee7cf6b9706783a"
 ],
 "4276": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt",
  "ef60cb614b821faeb7726971ff6c64e39a39726df0e8f00d2ee1343d72e1df6e"
 ],
 "4293": [
  "cl_mainline_coord_resume_20261226\\takeover\\dep29i/dep.py",
  "c42a3d7cf24db5ce412a0f36354fd1fedb05fc5740ebe28701a4182050528fe8"
 ],
 "4294": [
  "cl_mainline_coord_resume_20261226\\takeover\\dep29i/records/dep.txt",
  "4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7"
 ],
 "4302": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/HANDOFF_AB_ACTIONS_29I.md",
  "5e50deaf5285be75112327bbf8a9ee3fedc2cce8b91800efd5c5254f7970f2b8"
 ],
 "4303": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/CLAIMS_HANDOFF_AB_ACTIONS_29I.txt",
  "aedab41bfd75663297f8f947d8a1c5444a381bdcfcd9fa411611787d725a6faf"
 ],
 "4314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_worlds.txt",
  "1436e21fdc3d3be23efc3526413a951c9ec6cceac81abee76ff8dd3d60f92ef4"
 ],
 "4315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_chain.txt",
  "c067133fe4d34452a7206b2b9c384bac85f7afe2fc033e608e79fd74e65700c9"
 ],
 "4316": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/records/verify_ab_i.txt",
  "5ec1f8e566943b6360c1c098f0451c701c7a1e43db6dd10deae89ab040d3811c"
 ],
 "4324": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/HANDOFF_COMMON_29I.md",
  "1f57b3fa297f3af4c91b5fb7198d56a892ddbcd09a9ac13b80ff78618b95b04d"
 ],
 "4325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/CLAIMS_HANDOFF_COMMON_29I.txt",
  "204567afc85419080c5bc49a50e2294aa85653922cc2f70cbd52d58cbcce788f"
 ],
 "4326": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/autobot_actions_29i.py",
  "96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0"
 ],
 "4327": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/original_selection.py",
  "cf165c9e143ced55fa2ecada535bcbb35ab85309ac196a5f772e645bb8556bb2"
 ],
 "4330": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/meta.json",
  "4e806fc214fe3180b9893e0e4f27e8f2a792de64d99fb2eb242c9a3858ad24cf"
 ],
 "4331": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/request.txt",
  "4baccb1e3b4033fec21d2632613cb356bd03f474c1a5e7e1ee6296ae2148caad"
 ],
 "4332": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stdout.txt",
  "04f1afbe37824d327c2bddcc060d1829d7a1b9dcfc3f8d69ced55afa3e2bfd70"
 ],
 "4333": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4344": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "4346": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/ab_p12_prereq_29i.sh",
  "819fd74aa18ecc4beabd229badd225e8555c0e67c7a46ab2fc58957e092358e5"
 ],
 "4347": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/PLAN_PREREQ_29I.md",
  "06fb2b61f869ebc481f35c47fb2adffb69cdef1d530e478146f1edb8a7ac3492"
 ],
 "4348": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/prereq_first.txt",
  "ef3177884eb8d61947d5d1ed0209ba582d215d92b5ac7e1c4989eed8a974464d"
 ],
 "4349": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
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

for j in [4275,4324,4302]:pair(j)
m=json.loads(v[4330])
check('n',m['n'],12768)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4262'][1])
check('logged request LF',sha(v[4331].encode()),pins['4262'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4332+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4333]),'expected 0 on success')
check('ssh',m['rc'],0)
check('empty error',v[4333],'')
y=json.loads(v[4332]);ref=json.loads(v[4063]);check('key',(y['kind'],y['origin'],y['position']),('software_status','P06_29I_241_SOFTWARE_118','POSITIONS_ONLY'))
for role in ('python','numpy','h5py'):
    o=y[role];check(role+' structure',set(o),{'version','path','real','sha256'});check(role+' digest',bool(re.fullmatch('[0-9a-f]{64}',o['sha256'])),True);print('observed version only',role,o['version'],'expected independent source unverified')
check('interpreter',y['python']['path'],ref['python_path'])
a=ast.parse('\n'.join(v[4344].splitlines()[3:-1]))
x={e.targets[0].id:ast.literal_eval(e.value) for e in a.body if isinstance(e,ast.Assign) and getattr(e.targets[0],'id','') in ('paths','bundle','expected')}
check('candidate root',x['bundle'],ref['bundle'])
original=tuple((s[66+len('bundle_s06/candidate_01/'):],s[:64]) for s in v[4349].splitlines()[1695:1720])
check('members',len(original),25);check('pinned sequence',x['expected']==original,True)
check('single nested dir',{s.rsplit('/',1)[0] for s,_ in original if '/' in s},{'wfledger'})
for j in (4314,4315,4316):
    check(str(j),v[j].strip().splitlines()[-3:][::2],['RESULT: PASS','exit observed 0 expected 0'])
check('AB tested',pins['4346'][1] in v[4347],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
