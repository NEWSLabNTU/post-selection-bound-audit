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
 "4344": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "4352": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "4353": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "4356": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/ab_p12_prereq_29i_r2.sh",
  "5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d"
 ],
 "4358": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_LIMITED_29I.md",
  "a6cdedac4c446b290a001093c4bcf19f2640be194a67dce15d8df8a406889309"
 ],
 "4359": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_LIMITED_29I.txt",
  "8948c2d6d8e540e943a443600dc92b523faf66d7f481296eceb0100d4d09575b"
 ],
 "4360": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "4361": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/request.txt",
  "b8ef96ab72f12d989df4f5f5ceb8fb04dd43e4baa641a22fc644a0775b567d8b"
 ],
 "4362": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "4363": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4364": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/meta.json",
  "dba2c79e44ede39ce56afd1e98397985b7d3363fa603f3780b38280d85b29399"
 ],
 "4365": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/request.txt",
  "920eeaa74aa089e7d2533111ca9242724387f9974bd4ec2371992031734851eb"
 ],
 "4366": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/stdout.txt",
  "6fe8f3a55d6a4a97c10a77bedd7b5056c60dda90aeffb9604ad385ee4e01962a"
 ],
 "4367": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4400": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "4401": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "4404": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py",
  "9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99"
 ],
 "4405": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py",
  "c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"
 ],
 "4406": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/adapters.py",
  "3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481"
 ],
 "4407": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/preflight.py",
  "91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f"
 ],
 "4408": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "4409": [
  "cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONFIG.json",
  "1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1"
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

for j in [4352,4358]:pair(j)
m=json.loads(v[4360])
check('n',m['n'],12771)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4344'][1])
check('logged request LF',sha(v[4361].encode()),pins['4344'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4362+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4363]),'expected 0 on success')
check('rc71',m['rc'],0);check('stderr71',v[4363],'')
t=json.loads(v[4362]);check('task71',t['origin'],'P06_29I_241_PATHS_MANIFEST_118')
r=t['results'];check('deployment',r['software'],dict(state='ALL_LISTED_MATCH',matched=25,at=None))
dirs=json.loads(v[4344].splitlines()[5].split(' = ')[1])
for k,missing in [('home','dev0607_26'),('evo','cl829_mtr_scoring/dev0607_26'),('control','dev0607_control/01_s06_f3')]:
    b=r[k]
    check(k,(b['state'],b['wx'],len(b['anchor'])),('MISSING',True,2))
    check(k+' missing','/'.join(dirs[k].split('/')[1+b['depth']:]),missing)
check('template',pins['4401'][1],json.loads(v[4063])['source_template'])
launch=json.loads(v[4401])['launch_template']
check('control-root',launch.splitlines()[3],'cd '+dirs['control'])
check('attempt reserved for launch',launch.count('mkdir attempt'),1)
m=json.loads(v[4364])
check('n',m['n'],12772)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4356'][1])
check('logged request LF',sha(v[4365].encode()),pins['4356'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4366+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4367]),'expected 0 on success')
check('rc72',m['rc'],0);check('stderr72',v[4367],'')
a=json.loads(v[4366])
check('task72',(a['key'],a['code'],a['data_opened'],a['input_digests_checked'],a['read_authorized']),('AB_P12_PREREQ_29I',0,False,False,False))
check('metadata',a['metadata'],{k:'REGULAR' for k in ['cache_index','original_folds','history_features']+[z+'_'+s for z in ['header','index','s0'] for s in ['06','07','08']]})
check('software',a['software'],{k:'MATCH' for k in ['reader','arms','loaders','features','writer_definition']})
for k in [4404,4405,4406,4408]:check('site software pin '+str(k),pins[str(k)][1] in v[4356],True)
check('cfg_s0',{str(k) for k in json.loads(v[4409])['s0_features']},{str(20261000+k) for k in range(6,9)})
check('writer','("scenario_id", *S0_NAMES)' in v[4406].splitlines()[300],True)
check('native_only','return s0_summary(arrays["traj"][s0], arrays["probs"][s0])' in v[4408],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
