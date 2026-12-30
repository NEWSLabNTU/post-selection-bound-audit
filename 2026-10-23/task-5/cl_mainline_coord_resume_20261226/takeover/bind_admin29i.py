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
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "4332": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12768_10.4.42.241/stdout.txt",
  "04f1afbe37824d327c2bddcc060d1829d7a1b9dcfc3f8d69ced55afa3e2bfd70"
 ],
 "4344": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "4356": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/ab_p12_prereq_29i_r2.sh",
  "5ebea2b86c0786bef03acc0ef6c1534c1301afcba2e7fd49fb598d65a0cc683d"
 ],
 "4362": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "4400": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "4401": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "4402": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DIR_PREP_29I.md",
  "e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7"
 ],
 "4403": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DIR_PREP_29I.txt",
  "5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5"
 ],
 "4410": [
  "cl_mainline_coord_resume_20261226\\takeover\\verify71_72.py",
  "c506cb0bef18a1f2171fd062c418687beb43a0df946f6af9e7b455c2c875a5e6"
 ],
 "4411": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/verify71_72.txt",
  "40fcf4b2486c0d2a741adc15c04e0b9b67bb37d3fa905db71eb07590a9c75120"
 ],
 "4414": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/HANDOFF_WF_29I.md",
  "e136a3bef4d38eae6c1354ecdeeaab42218ec126c46aa7a049513defb94392d5"
 ],
 "4415": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/CLAIMS_HANDOFF_WF_29I.txt",
  "1818382da327e84edc411354252ca59774965099937cce1d0e2604ec2085cffc"
 ],
 "4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "4418": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/HANDOFF_P09_NEXT_29I.md",
  "34ab88d63ce1101300752935151934e134bd22b16df11ededdb3c3ff509b938b"
 ],
 "4419": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/records/gate.txt",
  "ffa8a979640031bba3439072eee4454e451aae20e6f0f8c7d97ee2c8fa6864cc"
 ],
 "4420": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/HANDOFF_P09_READER_CLAIM_29I.md",
  "ddb7ba61481dd1bf1079f554e0813deba18de2446f68cf877b8844cae2c4d064"
 ],
 "4421": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/CLAIMS_HANDOFF_P09_READER_CLAIM_29I.txt",
  "6d2895cd459a2a8da04a31dab1f06e8b8c829582cc585c5946ca3756b4844266"
 ],
 "4422": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/claim29i.py",
  "332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a"
 ],
 "4423": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/records/first.txt",
  "8b223c0f57be854d6d3cc31199d9a2fd324dbc910881c1ef1795efda28be45c6"
 ],
 "4424": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/records/deploy.txt",
  "9692dcc5497cada65678d964789beebdc46c9e1d99f5b7602a39c168f2e705fc"
 ],
 "4425": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/records/deploy_rc.txt",
  "440ba74a7d0d65f83681c76acf9f7151b53d37792beb4034305768c3baf20074"
 ],
 "4426": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/DEPLOY29I.json",
  "34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7"
 ],
 "4427": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py",
  "a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e"
 ],
 "4428": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/records/v2/checked.txt",
  "6536cfe589ccbcd44b97097290475fefddbecb5e2d1698d0b09830958c2f85d6"
 ],
 "4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "4431": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md",
  "9ed1b802e8908984c839be4fedad75623c53d69356e0fede90880f1659bae080"
 ],
 "4432": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt",
  "b3b065f00691050331bc0266c03cea59f003c678e22b2194fe5bd18d1059e7a1"
 ],
 "4433": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/HANDOFF_A19_29I_TERMINAL_R2.md",
  "cfc4d2e44b8ab04460820086b81ae78285ac4b2c0ef6a07339e390325c110923"
 ],
 "4434": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/CLAIMS_HANDOFF_A19_29I_TERMINAL_R2.txt",
  "a5eaa19edc6fdad8264c78b2a615993ffdc76552d45870afe9c65fd481342337"
 ],
 "4435": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_PREREQ_29I_R2.md",
  "6366661c09a84f66ab2571edfcd795d546b20c4db086adad9d7498d4366e1c48"
 ],
 "4436": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_PREREQ_29I_R2.txt",
  "873621928d191a7676a1b380709a8cf4ba3d2090dda459605ba47633db8ab3cd"
 ],
 "4606": [
  "cl1332_mtr_nuplan_118\\primary_29a\\collect_29f\\disks06.py",
  "69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"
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

for j in [4402,4414,4420,4431,4433,4435]:pair(j)

s=v[4430].splitlines()
check('software only start',s[:3],v[4344].splitlines()[:3])
a=ast.parse('\n'.join(s[3:-1]))
plan=ast.literal_eval(a.body[1].value)
dirs=json.loads(v[4344].splitlines()[5].split(' = ')[1])
t=json.loads(v[4362])['results']
check('plan roles',[r[0] for r in plan],['home','evo','control'])
check('new components',[len(r[2]) for r in plan],[1,2,2])
for k,base,tail,anchor in plan:
    check(k+' joined','/'+('/'.join(base+tail)),dirs[k])
    check(k+' starts at missing',len(base),t[k]['depth'])
    check(k+' identity',list(anchor)==t[k]['anchor'],True)
check('permission',sum(isinstance(x,ast.Call) and ast.unparse(x)=='os.mkdir(name, 448, dir_fd=fd)' for x in ast.walk(a)),1)
print('os calls',sorted({ast.unparse(n.func) for n in ast.walk(a) if isinstance(n,ast.Call) and ast.unparse(n.func).startswith('os.')}))
check('role',json.loads(v[4401])['spec_template']['control'],dirs['control'])
check('controls',all(x in v[4606] for x in dirs.values()),True)
check('ab pin',pins['4356'][1] in v[4435],True)
j=json.loads(v[4332])
check('previous python bytes',("EXE='"+j['python']['sha256']+"'") in v[4416],True)
check('previous numpy bytes',("pin(p,'"+j['numpy']['sha256']+"')") in v[4416],True)
check('previous numpy version',("numpy_version()=='"+j['numpy']['version']+"'") in v[4416],True)
for i in [4423,4424,4428]:check('tail '+str(i),v[i].strip().splitlines()[-1],'RESULT: PASS')
check('deploy external exit',v[4425].splitlines()[0],'exit=0')
check('members',len(json.loads(v[4426])['modules']),48)
check('writer',pins['4427'][1] in v[4428],True)
check('purpose',all(pins[str(k)][1] in v[4418] for k in (4424,4425,4426,4427,4428)),True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
