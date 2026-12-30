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
 "6303": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/SOFTWARE.tsv",
  "739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\next_n\\launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6321": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_DT_INSTALL_PREP_29O_r4.md",
  "b2e73b9f469a9ec91e2b52e9bbe4ee3f4d374e6f61cc19f01f9305add5a92985"
 ],
 "6322": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_DT_INSTALL_PREP_29O_r4.txt",
  "55250d95a9dc8c80320616dabf11e95028b4f0a81af7886c59bd69c0ea8921c3"
 ],
 "6340": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6341": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AUDIT_29O.txt",
  "51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a"
 ],
 "6343": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/cg_single.py",
  "7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
 ],
 "6344": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/INPUT_CONTRACT_O.json",
  "222eacbd10c7a0e6c4b6fcf7e061d70f276714c61d5eba0a60e70e867633d979"
 ],
 "6370": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/HANDOFF_SINGLE_CG_29O.md",
  "481efadb0ba842457d12934630960777c94cb25ede7067f3945809ef8f5772e1"
 ],
 "6371": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/CLAIMS_HANDOFF_SINGLE_CG_29O.txt",
  "726f18617dbcf0d98203be8bb1b4bba49d17b6d1778761e60d1b94f3be30f56e"
 ],
 "6383": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "6384": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "6385": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_repair_o.json",
  "b4ba088b5d90c7100afc70740fcfe56237742f537cdaef386115a5cc59fc6558"
 ],
 "6389": [
  "cl_mainline_coord_resume_20261226\\takeover\\ASK_P09_CG_DEV_ONLY_29O_r3.md",
  "b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"
 ],
 "6390": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt",
  "ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"
 ],
 "6391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_CG_real_29o.json",
  "39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
 ],
 "6392": [
  "cl_mainline_coord_resume_20261226\\takeover\\CG_DEV_PREP_AFTER_DECISION_29O.md",
  "bb1cd75d1f713700acc92fcbd15bbfad0d10fc0116d24a8a607e86f068305833"
 ],
 "6393": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CG_DEV_PREP_AFTER_DECISION_29O.txt",
  "9302fef8310a4ae587d66333a23638deec789142af3bd631c32f3b169b64171e"
 ],
 "6394": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_cg_dev_29o.json",
  "78137003f9e7839fac9ec402107b015f784383c2104f0c2cb435365c4fecf0ba"
 ],
 "6410": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py",
  "66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61"
 ],
 "6411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_o.py.in",
  "f31228c61406818d02664ed10ae77724efc9052b5b6af270cfcda0d474151e03"
 ],
 "6412": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/pack_o.py",
  "bfe9037f1777725bdfa8786680d9e976a6b060358a26ae5b3ae6218532e38076"
 ],
 "6413": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/software_o.py",
  "89febbb4aecd2c70e588ed848447a63d7f3245bff8f2976f3f3840781b379e52"
 ],
 "6414": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/private.post",
  "5599773647f2dce75a0835bd627cfbb48faf45fb71b5d999924a204e917b9bf1"
 ],
 "6415": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/install.post",
  "24fd2b823db097b083400c0e27d21688139d7ba41a16ee01cdb6a7c45b4fc9db"
 ],
 "6416": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/software.post",
  "1c02d33f136a8a025dacf53a47bfc21086a2963e9e3869eb4fbb43579f91f3ef"
 ],
 "6417": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/records/pack.post",
  "e2cca9ba664f076d4e66d7d52c986cd19cf6b6b7043ad20d9a378697be3f7899"
 ],
 "6418": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/verify_install_o.py",
  "29ad1f22413655964d11eac9d5968f8c48999c4438c045ff1c77b46ddfac2249"
 ],
 "6419": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/private_o.py",
  "6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314"
 ],
 "6420": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/vault_o.py",
  "99b2eb59dc1257f43be844ae82c57582c35de3e43d24b91d107a6a654748a834"
 ],
 "6421": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/seal_o.py",
  "2331461550af5941d2e9652ba152498267f3aacdb16c2c739bde69d5a6b3adfd"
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

for j in [6321,6340,6370,6383,6389,6392]:pair(j)
import zlib
a=json.loads(v[6391])['original']
check("original",a["id"],"01a2c070-f2bf-7121-8d51-7e774d240698")
reply=json.loads(a['content'][0]['text'].splitlines()[1])[0]
check("approval",reply["answer"],"同意按此范围，核齐后逐颗执行")
check("app",pins['6389'][0].replace('\\','/') in reply["question"],True)
check("entry",json.loads(v[6344])["executable"]["cg_single"],pins["6343"][1])
for i,j in ((6385,6383),(6394,6392)):
    items=json.loads(v[i])
    check("posts",len(items),2)
    for r in items:
        check("turn",len(json.loads(r["result"])["turnId"]),36)
        check("order",all(pins[str(n)][1] in r["prompt"] for n in (j,j+1)),True)
tab=Path(pins["6303"][0]).read_bytes()
payload=[]
for row in tab.decode("ascii").splitlines():
    f,n,h=row.split('\t')
    p=Path(f)
    check('confined',p.resolve()==Path.cwd()/f and '..' not in p.parts and (p.suffix=='.py' or p.name=='basis.json'),True)
    data=p.read_bytes()
    check('item',(len(data),sha(data)),(int(n),h))
    payload.append(data)
check('body',(len(payload),sum(map(len,payload))),(56,418877))
encoded=zlib.compress(tab+b'\0'+b''.join(payload),9).hex()
parts={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(v[6412]).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('HEAD','PY')}
body=(v[6410]+'\n'+v[6411]+'\nWIRE=(\n'+''.join(repr(encoded[i:i+128])+'\n' for i in range(0,len(encoded),128))+')\nraise SystemExit(main(WIRE))')
req=(parts['HEAD']+'exec '+parts['PY']+" -IBS - <<'DT29O_SOFTWARE'\n"+body+"\nDT29O_SOFTWARE\n").encode('ascii')
expect='5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b'
check('candidate',(len(req),sha(req)),(294172,expect))
check('host',req.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
check('pack', [expect in v[i] for i in (6414,6415,6417)],[True]*3)
check('pass','INSTALL VIRTUAL PASS' in v[6415],True)
check('audit','PRIVATE SOFTWARE READY P12_DT_29O_AUDIT01' in v[6414],True)
check('receipt',"(56, 65, 418877, 'SOFTWARE_READ_BACK')" in v[6415],True)
for i in (6414,6415,6416,6417):
    check('exited '+str(i),'exit observed=0 expected=0' in v[i],True)
check('wrapper',pins['3895'][1] in v[6412],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
