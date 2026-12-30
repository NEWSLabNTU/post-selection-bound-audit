from pathlib import Path
from hashlib import sha256
import sys,json,re
def sha(x):return sha256(x).hexdigest()
def check(key,value,ref):
    print(key,'observed',value,'expected',ref,flush=True)
    if type(value)!=type(ref) or value!=ref:raise SystemExit(1)
def self_check():check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
self_check()
pins={
 "pr": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29P.md",
  "2f80a38422f9d26d1a178d98ea15f43bbde6118138d0c431b4af82ea960c3bd7"
 ],
 "pr_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29P.txt",
  "059740a93a5c26d6b82aa9380d0f5271f1b7e78f4c583289d99e283086ba84df"
 ],
 "cld": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/STOP_CL812_DIAG_29P.md",
  "4bd65dca1e0716ebf5cb37ef9610cbf3b02f531724540ad380bb379d139f37fc"
 ],
 "cld_r": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/CLAIMS_STOP_CL812_DIAG_29P.txt",
  "a76605d3bc176cc61ac8383dae24091804fd8e1bf280c662e7de49af134393a2"
 ],
 "epl": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
  "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
 ],
 "epl_r": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt",
  "cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614"
 ],
 "mtref": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/CLAIMS_PLAN_29P.txt",
  "00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"
 ],
 "mtplan": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/PLAN_29P.md",
  "7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee"
 ],
 "cla": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "clnow": [
  "cl131_post_seed2_tools/tools/cl131/cache_build.py",
  "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3"
 ],
 "a24n": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/step_p/HANDOFF_A24_NDP_29P.md",
  "2de7036c24fd8e2d29e98b046015a67b87162db01f6b529b6b584d4725f1f4aa"
 ],
 "a24n_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/step_p/CLAIMS_HANDOFF_A24_NDP_29P.txt",
  "ed383359a29ea8778bee277bbfdac1d568aad79f6b9343ba816bd142cd515d2e"
 ],
 "PRIMARY_CONTACT_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "PRIMARY_CONTACT_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "P12_OWNER_BRIDGES_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "P12_OWNER_BRIDGES_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  "b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check(k,sha(data),h)
    v[k]=data.decode('utf-8-sig').replace('\r\n','\n')
    if k.endswith('_r'):
        lines=v[k].strip().splitlines()
        check('filled '+k,lines[1],'draft sha256 after fill: '+pins[k[:-2]][1])
        check('pass '+k,lines[-1],'RESULT: PASS')
# Evidence of a preserved refusal. Not an acceptance of the rejected version.
staged=pins['mtplan'][1]
check('plan as submitted',v['mtref'].splitlines()[1],'draft sha256 after fill: '+staged)
check('first refusal preserved',v['mtref'].strip().splitlines()[-1],'RESULT: REFUSE')
expected=[x.split()[0] for x in v['cla'].splitlines() if x.endswith('  ./tools/cl131/cache_build.py')]
check('A as published',expected,['fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2'])
check('A compared at refusal','expected '+expected[0]+' | observed '+pins['clnow'][1]+' | NO MATCH' in v['mtref'],True)
print('STATUS=C410_UNRESOLVED',pins['clnow'][1],expected[0])
for s in ['ipc.Client','PipeClient','FileNotFoundError']:check('diagnosis '+s,s in v['cld'],True)
self_check()
print("ACCEPTED_CHECK",len(pins))
