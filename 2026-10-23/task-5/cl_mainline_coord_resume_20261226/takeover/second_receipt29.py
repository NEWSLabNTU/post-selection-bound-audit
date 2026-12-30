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
 "3951": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_primary29d.txt",
  "3acad167805fe7cedfbabdac4c936b1f09e712b1a5a1ad8375f1d13660420de2"
 ],
 "3955": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SOURCE_RESPONSIBILITY_29E.md",
  "5e51248610078a340c6eb17d45449562c33bece87bbc7556996609223804b100"
 ],
 "3956": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SOURCE_RESPONSIBILITY_29E.txt",
  "8d1c66ca801be646ea9145327b0b40928443d314fa84fe70fbd17460602806df"
 ],
 "3957": [
  "cl_mainline_coord_resume_20261226\\takeover\\A21_KEEPER_SAME_29B.md",
  "e1293c7d57d655b171de9a622b2d99b3eb799e140b1bd232a960aef585963b8c"
 ],
 "3958": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_A21_KEEPER_SAME_29B.txt",
  "72f2f46b88d2d33fce4579b280d313161026d06adfc77d3812b23bbe5fab25ef"
 ],
 "3959": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/HANDOFF_DENSE_29B.md",
  "52333f65153b45998e8512df91963e8ffb96a54ea77b55a047ac3f807f2a9971"
 ],
 "3960": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/admin_29b/CLAIMS_HANDOFF_DENSE_29B.txt",
  "acbcb8e486018b53654bba3b3814bf52f5c451420fe4d33a5ab5e29f28f71597"
 ],
 "3974": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_dense_w09_29b.txt",
  "5fecf1b4a974fd379ca16f769f192e086bd953c460fd09cda1e31ef3c66b977a"
 ],
 "3975": [
  "cl_mainline_coord_resume_20261226\\takeover\\DENSE_W09_SAME_29B.md",
  "ecd9b48a44eff16c9fae9296d5ff4276b368ccfefca7280cf6549a57b754be22"
 ],
 "3976": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE_W09_SAME_29B.txt",
  "0b7918c0277f2021b2156d239d0eebbfc2bf4d703b81f1c286c15a919c131b78"
 ],
 "3977": [
  "cl1329_keyan11/primary_29a/plane_29d/PLAN_PLANE_29D.md",
  "7933cc857a4b08f952a793cfec473ec5f9e11b4f05cb725f25ac13287e36e6ae"
 ],
 "3978": [
  "cl1329_keyan11/primary_29a/plane_29d/CLAIMS_PLAN_PLANE_29D.txt",
  "8af43d9937be829b1933db17c47fb8948446d7514626e99e514dbc044b5add8e"
 ],
 "3979": [
  "cl1329_keyan11/primary_29a/plane_29d/plane_29d.py",
  "3bce433884b7d3a430fdf1c7c042ff41e1c9328d6a9ea6b6cd9e98e832248073"
 ],
 "3980": [
  "cl1329_keyan11/primary_29a/plane_29d/verify_plane.py",
  "5199be12938b34ec5972ea38475655795fb707d29ddddb2882a76a47cf8f2b63"
 ],
 "3981": [
  "cl1329_keyan11/primary_29a/plane_29d/records/verify_plane.txt",
  "717ecc9bf3f031aa91b9ae1056eeb4e84672ce88be7804df8cfa0269f5c0d93e"
 ],
 "3982": [
  "cl1328_wf_origin/admin_29b/STATUS_A21_SAME_29B.md",
  "6e0ed555e109829a07371332953581715bb5dc7c666d09c4850aa866b8804f3d"
 ],
 "3983": [
  "cl1328_wf_origin/admin_29b/CLAIMS_STATUS_A21_SAME_29B.txt",
  "0b5c93093854026f635d6d1b167dd1e234f4cff5f9e3bf2d1f57ae6864d6a518"
 ],
 "3984": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/source_replies_29e.json",
  "8414652562ebd66410b73f57cd7e5537eef5ad32b236264d65626af83a2a0fb2"
 ],
 "3985": [
  "cl_mainline_coord_resume_20261226\\takeover\\W09_SINGLE_AUDIT_29B.md",
  "22cbb646578e159fd5b3af0203efac167e6441699a82583b03ceebe5739ffbfc"
 ],
 "3986": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W09_SINGLE_AUDIT_29B.txt",
  "7ac29c2a0f40434e2724831e0e09970dc8deac59f91daaf9978bbd194114de9c"
 ],
 "3987": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md",
  "5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75"
 ],
 "3988": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt",
  "55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668"
 ],
 "3989": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/records/accept_d.txt",
  "799d84c1e694003403600caa71c5ad07d24a392d0dd9909bdc5a4d5d28696d1c"
 ],
 "3990": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/DELTA_AND_INPUTS_P06_29D.txt",
  "594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5"
 ],
 "3991": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "3992": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ],
 "3994": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_ADMIN_COLLECTION_PREP_29F.md",
  "61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38"
 ],
 "3995": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt",
  "eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb"
 ],
 "3996": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "3997": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/CLAIMS_HANDOFF_PLANE_29D_r2.txt",
  "2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622"
 ],
 "3998": [
  "cl1329_keyan11\\primary_29a\\plane_29d_r2\\plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3999": [
  "cl1329_keyan11\\primary_29a\\plane_29d_r2\\verify_plane.py",
  "18e79040b0e0cf681757168ac5e238e1c1458780637a7f187c8ca6d5526c34b0"
 ],
 "4000": [
  "cl1329_keyan11\\primary_29a\\plane_29d_r2\\records\\verify_plane_r2.txt",
  "7d900c2dc76a81e6c16a26d277cc09abda9a732c2d6e94a5b71791611d8556ef"
 ],
 "4001": [
  "cl1331_wf_nuplan_142/primary_29a/writer_29d/HANDOFF_P09_29D.md",
  "8558a3c5e1a1c53d51236657ed463cc0af3ed9630c6d52163bd5f180c2ed4cd5"
 ],
 "4002": [
  "cl1331_wf_nuplan_142/primary_29a/writer_29d/CLAIMS_HANDOFF_P09_29D.txt",
  "457cae1609b9a7e88559f88a3c3967c2bf42335e6f3bb79eb352d1478fbde848"
 ],
 "4003": [
  "cl1331_wf_nuplan_142\\primary_29a\\writer_29d\\records\\count29d.txt",
  "86cab1be86d1895cf7e159505ff7600dd1ae98809148a66f63d3505b5604b53d"
 ],
 "4004": [
  "cl1331_wf_nuplan_142\\primary_29a\\writer_29d\\records\\write_case29d.txt",
  "e900f86ea61c437ccfedab7d2e7f8ffe314c209a5c9cdfc21dbf90079ed1270c"
 ],
 "4005": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/active29.json",
  "5e1211d9fd26463ee4a3cff73279dd8b01f425d03e1075f806df20cd90c2f862"
 ],
 "4006": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_BLOCK_PLANE_29G.md",
  "58bb626f676096300d59ed1f81d511c5f8a94eace6d6de61e34ca9aec12820b4"
 ],
 "4007": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_BLOCK_PLANE_29G.txt",
  "5c212218453f318ee2bf093a44b94a2e86d7e26bf80d8c61fcc0be33857be7ea"
 ],
 "4008": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_RESOURCE_INPUTS_29G.md",
  "55131542be5734cc86194d2e8f2efd2fac82918176c16d26bc47dbb949046efd"
 ],
 "4009": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_RESOURCE_INPUTS_29G.txt",
  "b1ac2a701abe06b958d6b1ae0fcdb139ae325544af40bfad0b4958d64c6fe5b9"
 ],
 "4014": [
  "cl_mainline_coord_resume_20261226\\takeover\\W09_AUDIT_SCOPE_29B.md",
  "ff0553d56e65b605e516dd836ae6979472a26c034f02b0e31c492309fc5eb710"
 ],
 "4015": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W09_AUDIT_SCOPE_29B.txt",
  "6dbba1a5dd4609f4326ce60aea899b4f8fed2073d3e18d9bdea068ab4e310a8e"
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

for j in [3955,3957,3959,3975,3977,3982,3985,3987,3994,3996,4001,4006,4008,4014]:pair(j)
check('first stopped',"TypeError: bad operand type for abs(): 'tuple'" in v[3981] and "exit observed 1 expected 0" in v[3981],True)
check('only matrix denominator',v[3979].replace("max(sum(map(abs,r)))","max(sum(map(abs,row)) for row in r)")==v[3998],True)
check('only target path and version',v[3980].replace('/plane_29d/plane_29d.py','/plane_29d_r2/plane_29d.py').replace(pins['3979'][1],pins['3998'][1])==v[3999],True)
check('plane result',v[4000].strip().splitlines()[-1],'exit observed 0 expected 0')
check('plane rejects',len([x for x in v[4000].splitlines() if x.startswith('REJECT ')]),5)
check('nonoptimal kept',any(x.startswith('PROOF 24 correction path orthogonal') and float(x.split(' gap ')[1].split()[0])>0.001 for x in v[4000].splitlines()),True)
check('bridge','PROOF link two-axis path inverse upper 218.75 lower 218.75 gap 0.0' in v[4000],True)
stages=[s for s in v[4003].splitlines() if s.startswith('conditional subtotal ')]
check('15 stages',len(stages),15)
check('gather',stages[5],"conditional subtotal donor_gather 22269030994 plus {'M': 1, 'ptr': 269752, 'R': 768} plus residuals")
check('range','R interval and corresponding swap payload B per batch 4821368 4970633 3471384960 3578855760' in v[4003],True)
check('conditional bytes only',[22269030994+4817*30+269752*8+768*r for r in (4821368,4970633)],[25974144144,26088779664])
check('write case','new inventory observed (9, 8951, 40960) expected (9, 8951, 40960)' in v[4004],True)
for k in [4003,4004]:check('status '+str(k),v[k].strip().splitlines()[-1],'RESULT: PASS')
rows=[s for s in v[3989].splitlines() if re.match(r'^D[1-5]\.',s)]
check('D1 to D5',len(rows),22)
for r in rows:
    a,b=r.split(' expected ');check(a.split(' observed ')[0],a.split(' observed ')[1],b)
m=json.loads(v[3991]);check('six awaited',m['independent'],dict.fromkeys(['disks','runtime_observed','runtime_expected','initial','log_meta','costs']))
check('no dispatch', [m[f] for f in ['holder_authority','dispatch','permit','lease','issue','request_bytes','send']],[None]*7)
check('current step',m['scope']['step'],'01_s06_f3')
check('binding count',len(m['bindings']),8)
check('P09 digest',pins['4001'][1],'8558a3c5e1a1c53d51236657ed463cc0af3ed9630c6d52163bd5f180c2ed4cd5')
print('Only local engineering evidence. No authority or approval of a production result.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
