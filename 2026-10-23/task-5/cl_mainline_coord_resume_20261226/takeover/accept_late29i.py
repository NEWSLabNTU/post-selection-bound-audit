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
 "4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "4362": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "4400": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "4414": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/HANDOFF_WF_29I.md",
  "e136a3bef4d38eae6c1354ecdeeaab42218ec126c46aa7a049513defb94392d5"
 ],
 "4415": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/CLAIMS_HANDOFF_WF_29I.txt",
  "1818382da327e84edc411354252ca59774965099937cce1d0e2604ec2085cffc"
 ],
 "4417": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "4420": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/HANDOFF_P09_READER_CLAIM_29I.md",
  "ddb7ba61481dd1bf1079f554e0813deba18de2446f68cf877b8844cae2c4d064"
 ],
 "4421": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/claim/CLAIMS_HANDOFF_P09_READER_CLAIM_29I.txt",
  "6d2895cd459a2a8da04a31dab1f06e8b8c829582cc585c5946ca3756b4844266"
 ],
 "4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "4433": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/HANDOFF_A19_29I_TERMINAL_R2.md",
  "cfc4d2e44b8ab04460820086b81ae78285ac4b2c0ef6a07339e390325c110923"
 ],
 "4434": [
  "cl436_womd_reader_implementation/s12/records/admin_29b/29i/CLAIMS_HANDOFF_A19_29I_TERMINAL_R2.txt",
  "a5eaa19edc6fdad8264c78b2a615993ffdc76552d45870afe9c65fd481342337"
 ],
 "4439": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/HANDOFF_P09_NEXT_29I_r2.md",
  "48d4bda2ec370cd14d9c6c8a0e8ca37af84760a70c9251db8ae49989dc565181"
 ],
 "4440": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/CLAIMS_HANDOFF_P09_NEXT_29I_r2.txt",
  "bedc7b6af85c107fa60cad474bad3962191ceffde1700aecb1549cf3c17cd9ab"
 ],
 "4441": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_DIRS_29I.md",
  "d61bb97eed275559b4a1887869048126388fac1ce2c9bb795b6b1be2dddca296"
 ],
 "4442": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_DIRS_29I.txt",
  "50d42c94b576838b486ed2c0655a1cc0a21f6c699450e562109042b192e57400"
 ],
 "4450": [
  "cl_mainline_coord_resume_20261226\\takeover\\pair29i/PLAN.md",
  "09811c7689612ca0eec87f73dc23c6ad9605edad2bc1290acfb2ad30b639facc"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226\\takeover\\pair29i/records/pair.py",
  "86967342347bd0558c7b3080ffe07bb222f7de2f7ac03ca1e8c5f45e253c0b9c"
 ],
 "4452": [
  "cl_mainline_coord_resume_20261226\\takeover\\pair29i/records/first.txt",
  "94a549338b03d8ce2e9b036770a3471be6eaa48b29b905973b80621757a15127"
 ],
 "4453": [
  "cl_mainline_coord_resume_20261226\\takeover\\pair29i/records/scan.txt",
  "040e9ccf5759099334573410fe68859971731799f9d8081ad1f2e4dd4654b02a"
 ],
 "4456": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CREATE_AND_MEASURE_29I_r3.md",
  "542f65046bda4f0668b97e1977f55b5846b4a249c82714934cc01346f1c7735a"
 ],
 "4457": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt",
  "9195ab7c464caa1c6f839e25f29552df5f908f5699813d4f82aa97e1a070ea7f"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "4459": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/CLAIMS_HANDOFF_FULL_NEXT.txt",
  "db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1"
 ],
 "4463": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4464": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "4465": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "4466": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "4467": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json",
  "895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da"
 ],
 "4468": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/request.txt",
  "d6e0fe6b31ce97ec6914441d21b919531f4230cfc857709178db729912405b6b"
 ],
 "4469": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt",
  "f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049"
 ],
 "4470": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4471": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/meta.json",
  "c508fd2bf2439bdad2067c07dcb8b168d60f341b2b6c3cfe143b8948a5754a3c"
 ],
 "4472": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/request.txt",
  "9e62ded4cd1c5ff6a35c6a90518d64d1d351ef4c1eac8a4f88783e802348a441"
 ],
 "4473": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt",
  "3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b"
 ],
 "4474": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4480": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_SUPERVISOR_29I.md",
  "6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa"
 ],
 "4481": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_SUPERVISOR_29I.txt",
  "af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516"
 ],
 "4482": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md",
  "7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f"
 ],
 "4483": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt",
  "35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b"
 ],
 "4490": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md",
  "271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"
 ],
 "4494": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "4807": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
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

for j in [4456,4441,4439,4420,4458,4480,4482,4433,4414]:pair(j)
m=json.loads(v[4467])
check('n',m['n'],12773)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4430'][1])
check('logged request LF',sha(v[4468].encode()),pins['4430'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4469+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4470]),'expected 0 on success')
check('dir rc/error',(m['rc'],v[4470]),(0,''))
a=json.loads(v[4362])['results']
d=json.loads(v[4469])
check('made',[d[k] for k in ('state','phase','made','role','level')],['CREATED','final',5,'control',2])
exp=['control1','control2','home1','evo1','evo2']
check('roles',sorted(d['verified']),sorted(exp))
check('unique',len({tuple(x) for x in d['verified'].values()}),5)
for k in exp:
    check(k+' device',d['verified'][k][0]==a[k[:-1]]['anchor'][0],True)
    check('positive inode',d['verified'][k][1]>0,True)
last=m['end']
m=json.loads(v[4471])
check('n',m['n'],12774)
check('host',m['host'],'10.4.42.241')
check('time',m['end']>=m['start'] and m['start'].startswith('2026-12-29T') and m['end'].endswith('+08:00'), True)
check('metadata request',m['request_sha256'],pins['4230'][1])
check('logged request LF',sha(v[4472].encode()),pins['4230'][1])
for j,t in enumerate(('stdout_sha256','stderr_sha256')):check(t,m[t],pins[str(4473+j)][1])
print('SSH_RC',m['rc'],'expected 0 on success; classify on status and actual receipt')
print('stderr length',len(v[4474]),'expected 0 on success')
check('read rc/error',(m['rc'],v[4474]),(0,''))
check('after creation',m['start']>last,True)
x=json.loads(v[4473])
t=json.loads(v[4807])
check('state',(x['state'],x['code'],x['synthetic']),('OBSERVED',None,False))
check('template',x['template'],pins['4807'][1])
p=x['packet']
check('scope and collector',(p['scope'],p['recipient'],p['kind']),(t['scope'],t['collector'],'disks'))
check('authenticated origin',p['origin']==x['origin']=='P06_29I_241_DISKS_118',True)
dis=t['branches']['disks']
z=p['body']
check('control',z['control']==dis['control'] and z['control_dev']==a['control']['anchor'][0],True)
r=z['rounds']
check('rounds',len(r),2)
check('elapsed at least 1s',r[1]['at_ns']-r[0]['at_ns']>=10**9,True)
check('separated',a['home']['anchor'][0]!=a['evo']['anchor'][0],True)
for it in r:
    par=it['parents']
    check('two only',sorted(par),['evo','home'])
    for key,row in par.items():
        check('original dev and parent',row['st_dev']==a[key]['anchor'][0] and row['resolved']==dis['parents'][key],True)
        check('usable',all(row[k] is True for k in ('directory','writable','searchable')),True)
        check('counter type',all(type(row[k])==int and row[k]>=0 for k in ('f_bavail','f_frsize','write_sectors')),True)
        check('volume identity',len(row['underlying'])>0,True)
        print('sample',key,'free bytes',row['f_bavail']*row['f_frsize'],'expected measured only')
    check('disjoint',set(par['evo']['underlying']).isdisjoint(par['home']['underlying']),True)
check('floor retained',"v['home']['free']>=200_000_000_000" in v[4494],True)
for k in ('home','evo'):
    f,l=[i['parents'][k] for i in r]
    check(k+' stable',f['underlying']==l['underlying'],True)
    change=l['write_sectors']-f['write_sectors']
    check('writes monotone',change>=0,True)
    print(k,'write sector increase',change,'expected nonnegative')
    if k=='home':
        deficit=200000000000-l['f_bavail']*l['f_frsize']
        print('home deficit bytes',max(0,deficit),'expected 0 for live admission only','HOLD' if deficit>0 else 'check live')
check('P09 primary then revocation', [x.split("'")[1] for x in v[4452].splitlines() if x.startswith('claim end observed=')],['CONFIRMED','UNCONFIRMED'])
check('P09 four receipts', [x.split()[2] for x in v[4452].splitlines() if x.startswith('parent receipt ')],['primary','prior','forced','bilateral'])
check('P09 local','PASS one cold load, four receipts confirmed, second issue revoked after primary commit' in v[4452],True)
meter=json.loads(next(s[6:] for s in v[4466].splitlines() if s.startswith('METER ')))
check('artificial worlds',meter['completed'],['AB','none','A','B'])
check('19 stages',len(meter['stages']),19)
check('all observed',all(e['status']=='ok' and e['samples'] and not e['misses'] for e in meter['stages'].values()),True)
check('child exit',v[4466].strip().endswith('exit observed 0 expected 0'),True)
print('synthetic only',meter['stages']['total'],'expected nonproduction')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
