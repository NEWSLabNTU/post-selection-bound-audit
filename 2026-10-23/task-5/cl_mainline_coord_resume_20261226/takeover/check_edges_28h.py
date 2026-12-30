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
  "27": [
    "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "716": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
    "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
  ],
  "717": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
    "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
  ],
  "780": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
    "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"
  ],
  "781": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt",
    "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
  ],
  "1020": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
    "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
  ],
  "1021": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
    "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
  ],
  "1084": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md",
    "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
  ],
  "1085": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_STUDENT_AND_AUX_28C.txt",
    "dce92cbd1ce14d5d1cf8f38eef21a44ecb5a67e73b06d1ca71f3b05ef0ea67d2"
  ],
  "1090": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_aux_resume_28h.json",
    "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
  ],
  "1091": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PC_28H.md",
    "12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8"
  ],
  "1092": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PC_28H.txt",
    "186d65453aee160b752511c2b787a3ba45935c217cf03042b8292561d53b15f4"
  ],
  "1093": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  "1094": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  "1298": [
    "cl1331_wf_nuplan_142\\pc_parent_1228\\REPORT_WF_PARENT_PC_20261228.md",
    "9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544"
  ],
  "1343": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\W21_AM2_28.tsv",
    "6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7"
  ],
  "1344": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\RECEIPT_AM2_28.txt",
    "4518132154756ab5e4d39427505cb1fe8820d7626556c75caa602a2377bf50a6"
  ],
  "1664": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\W09_W12_HANDOFF_28C_r3.md",
    "aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca"
  ],
  "1665": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\CLAIMS_W09_W12_HANDOFF_28C_r3.txt",
    "25586006f5414f86766c5f615fd526c513680a296062c91f829134970f6affd3"
  ],
  "1900": [
    "cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md",
    "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
  ],
  "1901": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_REGISTER_20261228_r3.txt",
    "e7868b1bd9464116ce487c827ac6ca1779ffe16f875383aa990ca2b1c567928c"
  ],
  "1910": [
    "cl1307_keyan10\\REQUEST_NEXT_CL1307_r2.md",
    "ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec"
  ],
  "1917": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md",
    "b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b"
  ],
  "1918": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n2zero118\\DELIVERY_CL1187_118_ZERO_N2_PACKAGE_20261214.md",
    "73c59e958e759e50903931c350653aa10f0fd2f0f236f0fc0e79e17c1b1ccad9"
  ],
  "1920": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF142_PARENT_JOIN_PC_20261228.md",
    "19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6"
  ],
  "1921": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF142_PARENT_JOIN_PC_20261228.txt",
    "f326f2c03ae306ec6166176e4712b728f5eeaf961d7b3b4e1efb8c87bfa6d021"
  ],
  "1931": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\READINESS_DENSE_NOISE_118_20261213.md",
    "4424e64949284f01b5971bde8c2c97e3d09cf3b95b4e5f77940de10bdab8b9f9"
  ],
  "1932": [
    "cl1330_keyan10\\wf\\approval22\\history_service_pc03\\IMPLEMENTATION_PC.md",
    "edabe509869c1400fc4df253705e08448de7ed790f821e1fcac03786cb55218b"
  ],
  "1933": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_wf_channel\\r2\\phase.py",
    "0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa"
  ],
  "1934": [
    "wayformer_posttraining_ports\\policy31\\cl1206_7b\\cl1330\\split\\pc22\\sources\\site241\\attach241.py",
    "f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527"
  ],
  "1935": [
    "cl1330_keyan10\\wf\\approval22\\supplement_pc01\\post.py",
    "be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7"
  ],
  "1936": [
    "cl1330_keyan10\\wf\\approval22\\addenda\\after_host22.py",
    "93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d"
  ],
  "1937": [
    "cl1331_wf_nuplan_142\\pc_parent_1228\\parent.py",
    "0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd"
  ],
  "1938": [
    "cl1330_keyan10\\wf\\approval22\\issue13_r3\\SOURCES13.tsv",
    "cf6d847e0ac14c10b88d563ace06f4a7b73f3c3438eb4f18f0db7c070074f14a"
  ],
  "1939": [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/first22/port241.py",
    "222b86ee903766f73702dcfeb372571d4d75cc498b3dcc7dfd51c7d476870566"
  ],
  "1940": [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/verify22/apply_session.py",
    "add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297"
  ],
  "1941": [
    "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/host13.py",
    "a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38"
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


for i in (1091,1093,716,780,1020,1084,1664,1900,1920):pair(i)
def at(i,n,words):
    for word in words:check(f'{i}:{n} {word}',word in v[i].splitlines()[n-1],True)
check('receipt AM2',pins['1343'][1] in v[1344],True)
auth=json.loads(v[1090])['user']
check('owner',auth['type'],'userMessage')
check('decision',json.loads(auth['content'][0]['text'].splitlines()[1])[0]['answer'],'同意，代转一次并核对接办')
for i in (1917,1918):
    at(i,7,['NDPNet和DenseTNT训练准备（2）','科研（8）'])
    at(i,17,['批了我就挂上'])
at(1931,5,['科研（8）写 118 噪声放行'])
at(1910,10,['科研（10）只协调非敏感原始收货'])
at(1910,12,['额外噪声'])
p={row.split('\t')[-1]:row.split('\t')[0] for row in v[1938].splitlines()}
for i in (1933,1936,1939,1940,1941):
    f,h=pins[str(i)]
    check('SOURCES13 '+str(i),p[f.replace('\\','/')],h)
def sites(i,s):
    return sorted(n.lineno for n in ast.walk(ast.parse(v[i])) if isinstance(n,ast.Call) and ast.unparse(n.func)==s)
for i,s,ln in [(1933,'localize',190),(1933,'application',191),(1940,'apply_private',152),(1940,'sink.stage_pair',154),(1940,'sink.finish_staging',159),(1941,'p7_module.P7',28),(1941,'self.main.push',41),(1935,'h.push',79),(1936,'host.finish',8),(1936,'commit_or_raise',9),(1936,'predictions.check',14),(1937,'services.acquire',151),(1937,'services.writer.put_once',82),(1937,'services.reader.read',87),(1937,'wire.run',172),(1937,'lease.release',190)]:
    check(str(i)+' '+s,sites(i,s),[ln])
at(1937,157,['capture.rows','capture.metrics'])
at(1937,87,['services.reader.read(scope, kind)'])
at(1933,109,["permit['truth_join'] is False"])
for i in [1933,1934,1939,1940]:
    for s in ('Host','Capture','host.finish','capture.push','services.writer.put_once'):
        check(str(i)+' direct dotted symbol '+s,sites(i,s),[])
print('Limit: syntax of named source files only. No imports of task modules. No determination of runtime identity, dynamic dispatch, signed grants, custody, or available memory.')
check('post',sha(script.read_bytes()),sys.argv[1])
