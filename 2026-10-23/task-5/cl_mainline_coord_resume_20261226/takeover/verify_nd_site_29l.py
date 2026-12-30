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
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5250": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5252": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "5254": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "5315": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/HANDOFF_NDP_29L.md",
  "dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82"
 ],
 "5316": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/CLAIMS_HANDOFF_NDP_29L.txt",
  "ae9cda52f218001594aa811db9fe95b3d883b9009e694646fc83e63d1548d380"
 ],
 "5317": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "5320": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "5321": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "5327": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "5350": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "5351": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_BASE_29L.txt",
  "d2ec1c4190dfa1713c38c29a5dd2aaa9bc5e86a64ed2f3a80c47c8771bbb6bb0"
 ],
 "5370": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/HANDOFF_WOMD29.md",
  "6212cd08fa49dac1e24b06c14cdd08e8edd84fa8fa50ed8dc6bab83cbe93f153"
 ],
 "5371": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_womd/CLAIMS_HANDOFF_WOMD29.txt",
  "3ea3f37bf20b78132470550290e7822ba35730922798ecd9b5b18469ee190c19"
 ],
 "5380": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/HANDOFF_DENSE_A04_29L.md",
  "bd8b2c63545d038c8fd3bf3451c680c0166e7328a19e0999297bf4074d0f55de"
 ],
 "5381": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_29l/CLAIMS_HANDOFF_DENSE_A04_29L.txt",
  "8e37608b57f4e3a3cc56c057ba53223a6fab7c22302b9c7879990b155b6a28d1"
 ],
 "5390": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/HANDOFF_MT_29L.md",
  "27def9dd918df87b97b8833d1a57c0e6293d6af50137342372e234e12096df2d"
 ],
 "5391": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_29l/CLAIMS_HANDOFF_MT_29L.txt",
  "e0a2dd1c7f5680a8a151207279ae258ff58e6cb7df32ff013d4f93447e67ec90"
 ],
 "5392": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/HANDOFF_P09_COMBO_29L.md",
  "c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b"
 ],
 "5393": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_COMBO_29L.txt",
  "471e5571f35e12f00f6d67ce8a6df7f7d1893247a231c8932c534d32afee4396"
 ],
 "5400": [
  "cl1328_wf_origin/aux_29l/HANDOFF_WF_AUX_29L_r2.md",
  "bdd505b3ebc47405c6628c3de2fa9570850c0dc1a3609f4d937fc486d78a7a91"
 ],
 "5401": [
  "cl1328_wf_origin/aux_29l/CLAIMS_HANDOFF_WF_AUX_29L_r2.txt",
  "36a40893391b347677f0a4418817da335b2e9111018dee7e9b3e67b1da5ba068"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5412": [
  "cl1329_keyan11/aux_29l_site/assemble_nd_v2.py",
  "43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351"
 ],
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5415": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "5416": [
  "cl1329_keyan11/aux_29l_site/records/assemble_v2.txt",
  "b19923803879af439e8908d11d98b11bc89dda1cb329569d2c71544437040e64"
 ],
 "5417": [
  "cl1329_keyan11/aux_29l_site/records/site_v2.diff",
  "5231e575de8ea55e17380ba196645db42bdf8986b4755111a98de2755b610f9b"
 ],
 "5418": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_SITE.md",
  "6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f"
 ],
 "5419": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_SITE.txt",
  "a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217"
 ],
 "5420": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "5421": [
  "cl1329_keyan11/aux_29l_site/records/cold_nd.txt",
  "3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d"
 ],
 "5422": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "5423": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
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

for j in [5160,5262,5315,5320,5350,5370,5380,5390,5392,5400,5418]:pair(j)
def value(code,name):
    return next(ast.literal_eval(node.value) for node in ast.parse(code).body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id==name)
worker=v[5413].split("cat > worker.py <<'END_29L_ND'\n")[1].split("END_29L_ND\n")[0]
check('worker digest',sha(worker.encode()),'f4f2914649d9d33b85ab35576cfffcd29266c4f8370bdd5b64fe7adb94e6fff8')
modules=value(worker,"modules")
order=[5327,5422,5125,5423,5124,5123,5251,5250,5317,5415,5411,5410]
check('modules',len(modules),len(order))
for i,(name,raw,h) in zip(order,modules):
    check('source C%d'%i,[name,sha(raw),h],[Path(pins[str(i)][0]).stem,pins[str(i)][1],pins[str(i)][1]])
    ast.parse(raw)
check('role-root',ast.literal_eval(worker.splitlines()[1].split('=',1)[1]),(value(v[5252],'NDP_ROOT'),value(v[5252],'ROOT'),'/home/thsxw/cl1329_b2_01/AUX29L-ND01'))
for key,n in [('PIN',5413),('WRAP',3895)]:
    check(key,value(v[5414],key),pins[str(n)][1])
for name in ('build_matrix','matrix_digest'):
    defs=[next(ast.dump(f) for f in ast.parse(v[i]).body if isinstance(f,ast.FunctionDef) and f.name==name) for i in (5254,5415)]
    check(name+' same',defs[0]==defs[1],True)
check('prior and six', "io.used==set(INPUTS)|{'prior'}" in v[5410],True)
check('no choice','S_action' in v[5410],False)
check('skip ID',"ITEM.update(slots='length',outside='length',actions='layout')" in v[5410],True)
check('condition','numpy.random.PCG64' in v[5410],True)
check('permutation','restore(ordered,record)==order.keys' in v[5411],True)
check('no new H',"result[E.TAG]=={'missing':'H_native_mm'}" in v[5410],True)
check('allows',[value(v[5414],'HOST'),value(v[5414],'RESULTS')],['10.4.42.241',{b'AUX29L-ND01 STORED\n':'STORED'}])
for name in ('claimed_nd_site.json','admin_nd_site.json'):
    check(name,(Path(pins['5414'][0]).parent/'records'/name).exists(),False)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
