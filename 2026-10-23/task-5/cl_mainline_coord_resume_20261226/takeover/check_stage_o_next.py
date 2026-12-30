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
 "6132": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
  "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
 ],
 "6184": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "6343": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\step_o/cg_single.py",
  "7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
 ],
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6367": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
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
 "6409": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_19.txt",
  "e966d75d43d27c71f928d473515cc695f1b70fa3ce8e443b96f1a21e44923bb1"
 ],
 "6425": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/HANDOFF_NDP_PREFLIGHT_29O.md",
  "7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71"
 ],
 "6426": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/CLAIMS_HANDOFF_NDP_PREFLIGHT_29O.txt",
  "6c457652cc2601d2c5abcb25e588d3cd9da7f3f85c02c82b70ae3be3676b7909"
 ],
 "6427": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/HANDOFF_ASSEMBLE_O.md",
  "dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154"
 ],
 "6428": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/CLAIMS_HANDOFF_ASSEMBLE_O.txt",
  "b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6430": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "6431": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/records/verify.txt",
  "8038163e04fb8f1eb3bcf3e446f16b934a577e5f240ce2cf29f5de7ac4725700"
 ],
 "6432": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/control.py",
  "ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2"
 ],
 "6433": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/SOFTWARE_08.json",
  "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
 ],
 "6434": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/records/prove_o.txt",
  "e47cc33631c9c8dd41482cedae0fb014a555fe9f8651a1dda374bc6100134793"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226\\takeover\\PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6436": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PACKAGE_CONTACT_29O.txt",
  "64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88"
 ],
 "6437": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_pack_contact_29o.json",
  "b833104c776db5379d789c606ac34389a5c01ac2798e50f1efbacbf87df18435"
 ],
 "6438": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/HANDOFF_P12_O.md",
  "aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679"
 ],
 "6439": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_P12_O.txt",
  "5e90348fdfdb8132907a37187dddfc2aa5bb36a550cca8f6025d181f878bd5a0"
 ],
 "6440": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/records/accept_capacity_o.txt",
  "cfc6a1d375505d78e5496b93e1c8a5962e9be7aa15ce07140ae4f6323b024d6a"
 ],
 "6441": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/accept_capacity_o.py",
  "ec5225f226dec8772b42501223b5c4385a89ac819847bb3e0cc093d33f21b059"
 ],
 "6442": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/REASON_O.txt",
  "77c34522d2d8f60290bb0365301c3dd232137bb85659cd35492315051aca1a9e"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "6444": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\cg_ready_o/origin_ready.py",
  "a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"
 ],
 "6445": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/INTERFACE_O.txt",
  "129959834cd4c29c6d17cdf009cc378bca2e436752b466bef1963d4b8c6cb8ff"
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

for j in [6389,6392,6425,6427,6435,6438]:pair(j)
import zipfile
def artifact(i,name,pin,inventory):
    fn=Path(pins[str(i)][0]).parent/name
    check('public archive',fn.resolve()==Path.cwd()/fn,True)
    check(name,sha(fn.read_bytes()),pin)
    with zipfile.ZipFile(fn) as z:
        check('entries',(len(z.infolist()),sorted(z.namelist())),(len(inventory),sorted(inventory)))
        check('byte match '+name,all(sha(z.read(k))==h for k,h in inventory.items()),True)
    check('after '+name,sha(fn.read_bytes()),pin)
s={ 't5/'+r[2]:r[3] for line in v[6367].splitlines() if (r:=line.split('\t'))[0]=='software'}
check('NDP ordinary',len(s),55)
artifact(6425,'software.zip','5c7f00be25149fde47ace85ac0267ed803e605296e7f3a5bc6718f1684d8e36f',s)
d=json.loads(v[6433])
check('08 source',d['registration_text'],'291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d')
check('08 unset',all(d[n] is None for n in ('ROOT','REAL_H5','REAL_SHA','signature_A','permission','prior','approved_deployment')),True)
check('08 module count',len(d['members']),16)
e={k:j['sha256'] for k,j in d['members'].items()}
artifact(6427,'DEV08_SOFTWARE_PC.zip','ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116',e)
check('assembly','PC ASSEMBLY AND TWO STAGES PASS' in v[6434],True)
check('ndp verify',v[6431].strip().splitlines()[-1],'RESULT: PASS')
check('preflight 44','total observed 44 expected 44' in v[6440] and v[6440].strip().endswith('RESULT: PASS'),True)
check('request and stage',all(pins[str(z)][1] in v[6438] for z in (6366,6440,6441,6443)),True)
check('assigned',len(json.loads(v[6437])),3)
for it in json.loads(v[6437]):
    check('paired',all(pins[str(z)][1] in it["prompt"] for z in (6435,6436)),True)
    check('turn',len(json.loads(it["result"])["turnId"]),36)
check('P09 reference basis',all(pins[str(z)][1] in v[6444] for z in (6132,6184,6343,6389,6391)),True)
check('P09 interface',all(tag in v[6445] for tag in ['h5_checks=1','fetches=n','closed=True','finish(n)','actual exit','seal(receipt)']),True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
