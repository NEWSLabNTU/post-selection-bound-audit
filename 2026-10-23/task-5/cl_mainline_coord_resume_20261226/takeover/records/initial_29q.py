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
 "auth": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "main": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "pr": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29P.md",
  "2f80a38422f9d26d1a178d98ea15f43bbde6118138d0c431b4af82ea960c3bd7"
 ],
 "pr_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29P.txt",
  "059740a93a5c26d6b82aa9380d0f5271f1b7e78f4c583289d99e283086ba84df"
 ],
 "v4": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "v7": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "dir": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "dtq": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/HANDOFF_DT_PORT_29P.md",
  "df418aa55ae014cf6698e5940495888b66cb03bea182831eba834cd307cba152"
 ],
 "dtq_r": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/CLAIMS_HANDOFF_DT_PORT_29P.txt",
  "7ad100b27e17adc2c59f062b30f265ededc19261983482e4e85ba5fdc70a8ead"
 ],
 "kpq": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLACEMENT_29P.md",
  "48049b3b5b3060841a88f98fc88a474b31da77df03a309617cbeb5f99eb1ec89"
 ],
 "kpq_r": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/CLAIMS_PLACEMENT_29P.txt",
  "9eff910fa975c442da178549155ea569f60742e1dfce277d836b3943683aff8a"
 ],
 "mtp": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "mtp_r": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/CLAIMS_HANDOFF_29P.txt",
  "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
 ],
 "clg": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/HANDOFF_GROUP_SOURCE_29P.md",
  "dfd7aae8cea3ff12f16c590ebecde48e66a84ffe7ca5fe50d861fa492004a001"
 ],
 "clg_r": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/CLAIMS_HANDOFF_GROUP_SOURCE_29P.txt",
  "18fe390ab8f2131551dbc35626fd68b4ea2c951ee0a1ded9cbb70af9defdab31"
 ],
 "ept": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md",
  "29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68"
 ],
 "ept_r": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt",
  "24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd"
 ],
 "wf24": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/HANDOFF_WF_A24_29P.md",
  "8763bfa11dcdb90f77cd5fa9c222a15196948e0f73118f28e01a57c3c3e8386f"
 ],
 "wf24_r": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/CLAIMS_HANDOFF_WF_A24_29P.txt",
  "40faa54c2a599a55bc64d19a730423a64fe671ea0408e1737cc9c552b27a7e6c"
 ],
 "ab24": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/HANDOFF_AB_A24_ISSUE_29P_r2.md",
  "2d2a63a733c1ee89ff4a7fd91cf957a8a242476440ba4e6f850d4ab098bbd0a6"
 ],
 "ab24_r": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/CLAIMS_HANDOFF_AB_A24_ISSUE_29P_r2.txt",
  "1b0326c836864e87941e5e383da563962e2da5b90551347a41ddb0e087f4d1ef"
 ],
 "a24n": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/step_p/HANDOFF_A24_NDP_29P.md",
  "2de7036c24fd8e2d29e98b046015a67b87162db01f6b529b6b584d4725f1f4aa"
 ],
 "a24n_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/step_p/CLAIMS_HANDOFF_A24_NDP_29P.txt",
  "ed383359a29ea8778bee277bbfdac1d568aad79f6b9343ba816bd142cd515d2e"
 ],
 "wfholder": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/HANDOFF_HOLDER_29P.md",
  "614a24afbd8a5d1f8bd57045df17dbc594dec295870cd8f4bb6ffb7753edcbd6"
 ],
 "wfholder_r": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/CLAIMS_HANDOFF_HOLDER_29P.txt",
  "725affd17e242a1eaaf95d947bf423efebd3ab02c40c0c4dcc87f35d8ba3684e"
 ],
 "epl": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md",
  "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
 ],
 "epl_r": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt",
  "cc63cf8262ea5ffb9b7000aebb5b15d347ba01f69df7e1981c9237950c643614"
 ],
 "npr": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "npr_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P_r2.txt",
  "be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73"
 ],
 "k11p": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/HANDOFF_P.md",
  "35c3ba7633f03666add5d7914e476570b5b3d9c5f9df0e3acdfb7e255d79574e"
 ],
 "k11p_r": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_HANDOFF_P.txt",
  "e91060a749da5c0b4e447584743b41e762edf649e780a9d92803eb80b838be9f"
 ],
 "P12_BUDGET_29N": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "P12_BUDGET_29N_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "P12_OWNER_BRIDGES_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "P12_OWNER_BRIDGES_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  "b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38"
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
 "PRIMARY_HANDOFF_BOUNDARIES_29O": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "PRIMARY_HANDOFF_BOUNDARIES_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "ASK_P09_CG_DEV_ONLY_29O_r3": [
  "cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md",
  "b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"
 ],
 "ASK_P09_CG_DEV_ONLY_29O_r3_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt",
  "ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"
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
for k in ('kpq','dtq','mtp','clg','ept','wf24','ab24','a24n'):print('received',k,pins[k][1])
self_check()
print("ACCEPTED_CHECK",len(pins))
