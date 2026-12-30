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
 "dir": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "v4": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "v7": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "cg": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json",
  "39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
 ],
 "auth": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "main": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "sig": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ],
 "sigA": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md",
  "52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258"
 ],
 "sigA_r": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
  "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
 ],
 "sigReview": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/final_review_v2/FINAL_REVIEW_MTR_V2.md",
  "74fbe3edf931722e549767401d69eeda12e1871e8ef03a5132d39fc2168cf361"
 ],
 "scope": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
  "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
 ],
 "scope_r": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
  "4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"
 ],
 "old": [
  "cl783_mtr_design_r10/SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md",
  "8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5"
 ],
 "nd": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "nd_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "dt": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/CONTROL_READY_DT_29O.md",
  "05dccc0cb5237c920d19cb45b875ee04ead8d36a1bd838d73e5f0a0827792f80"
 ],
 "dt_r": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/CLAIMS_CONTROL_READY_DT_29O.txt",
  "13eef6a8da47ae1a5765f852a87ba8a1a0d24dae5c107850cfd76fa0fa783ae8"
 ],
 "wf": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_ORIGIN2.md",
  "10058159ec3e6d35c0b8f2537734b23073d0e0df31600bd29d7fe0a46f05bb4c"
 ],
 "wf_r": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_ORIGIN2.txt",
  "91f592d9f355c0314575db5bc31ea2791dd7d430b47716b69532d1d73965b247"
 ],
 "cl": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/HANDOFF_CG_JUNCTION_O.md",
  "8d074f7e534090369da13bd4ad30952e3a3538b447c51cc1f48255b100dfe2ec"
 ],
 "cl_r": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/CLAIMS_HANDOFF_CG_JUNCTION_O.txt",
  "4da5eed5719d8e52dadfb495688acf4a35e00418b90c815584d31578de42cee0"
 ],
 "k11": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/HANDOFF_BOUND.md",
  "0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440"
 ],
 "k11_r": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/CLAIMS_HANDOFF_BOUND.txt",
  "36e3c296db5d76eb832846a07d4cb27b32eeeb8daa6efc8f448365ac2c233663"
 ],
 "mt": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/HANDOFF_DEV08_LINKS_R2.md",
  "bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"
 ],
 "mt_r": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/CLAIMS_HANDOFF_DEV08_LINKS_R2.txt",
  "a66fcfaf96ec597e09063ad93dd743bdd0eb93a2658ebe916201184bb638e071"
 ],
 "a24": [
  "cl1329_keyan11/aux_29m_a24/HANDOFF_A24_M.md",
  "e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3"
 ],
 "a24_r": [
  "cl1329_keyan11/aux_29m_a24/CLAIMS_HANDOFF_A24_M.txt",
  "01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"
 ],
 "s4": [
  "cl_supp04_paired_futures_20261229/next_n/HANDOFF_50II_29N.md",
  "7377b71193626f8708987ba003d58bfd664568ec4556f94af12b72617ac076b0"
 ],
 "s4_r": [
  "cl_supp04_paired_futures_20261229/next_n/CLAIMS_HANDOFF_50II_29N.txt",
  "0d0d8e51b2e3a3b3e8a308c84fb3243b5f373442d0a1d5841b0f23f4fa0a4404"
 ],
 "rem": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_REMAINDER.md",
  "3958595382e44fff568119ae3ae11c18632629aeb0f34232d1592b8031415993"
 ],
 "rem_r": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_REMAINDER.txt",
  "c87ad9cc0f3f4653499710c3bf7e2ea84ccefd419938b021d0016a3c7c70ceb5"
 ],
 "fix": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_FIXED_R2.md",
  "bdb40c5cc862cdf30b521a0dc4a480bcfec10191605bb00a3044319a1140f816"
 ],
 "fix_r": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_FIXED_R2.txt",
  "6ca7c5639bcc3eee39fd04f2af4b636ab89843292e97db71236d289cd2e30c63"
 ],
 "sk": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md",
  "35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a"
 ],
 "PRIMARY_STATUS_29O_r2": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29O_r2.md",
  "9273074010d89f1f23df03348f0b9db6e42a2b09eaec353b187cad23f93efcba"
 ],
 "PRIMARY_STATUS_29O_r2_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29O_r2.txt",
  "6f518ffd339556a8a38f208407ea8d25abb94e1cbba0bb71cfcfa2bb680ba174"
 ],
 "PRIMARY_CONTACT_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "PRIMARY_CONTACT_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "AUX_LOCAL_GAPS_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_LOCAL_GAPS_29P.md",
  "52056d9b50faed919bdc02ff373f277b635e7d3189100e10a3182bb684b8c164"
 ],
 "AUX_LOCAL_GAPS_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_LOCAL_GAPS_29P.txt",
  "a34f849e063f5169bd07c162f37507edf8bed98c0254d7aa3ee2991659671b27"
 ],
 "proof24": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_24.txt",
  "efb13e5a73452a72a54b4faa1f0f602d89e828c1f86786a2f02445bbd3cb51ea"
 ],
 "statusM": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29M_r4.md",
  "fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e"
 ],
 "statusM_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29M_r4.txt",
  "d4c75f8c5ec5e7e684cfaf8941fe98585cfe36505d403d760a69450d97513b8b"
 ],
 "placement": [
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/placement_n/PLACEMENT_ORDER_UPDATE.md",
  "8811b42d2cb88de9f22ed3a3ffac676f6ed97f7aa04d66f20ff0b50eab163a7c"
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
c=v['sigA']
check('C03 scope',any(x.startswith('C03 | sha | ') and x.endswith(pins['sigA'][1]) for x in v['scope'].splitlines()),True)
check('independent signature',all(k in c for k in ('2026-12-03 16:33:12','§8.6','§11 Signature A','Section 12.A',pins['sig'][1],pins['sigReview'][1])),True)
rows=[i.split('|')[1:-1] for i in c.splitlines() if i.startswith('|')][2:]
check('declaration count',len(rows),3)
check('declaration columns',[len(r) for r in rows],[4]*3)
check('populated no print',all(f.strip() and 'TO COMPLETE' not in f for r in rows for f in r),True)
check('covers',[r[0].strip() for r in rows],['AutoBot held-out N6 versus C-med','AutoBot held-out S versus N6','Wayformer nuPlan development or held-out outcomes'])
check('signature boundary','8.6 节不在本次签字内' in v['old'],True)
check('CG scope',json.loads(v['cg'])['original']['id'],'01a2c070-f2bf-7121-8d51-7e774d240698')
check('lower volume case, B', 6*77732002155-194048991232-166958366720,105384654978)
check('with overhead, B',283661889536+249302151168-194048991232-166958366720,89612898304+82343784448)
self_check()
print("ACCEPTED_CHECK",len(pins))
