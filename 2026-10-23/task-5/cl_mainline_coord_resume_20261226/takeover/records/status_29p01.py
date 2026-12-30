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
 "auth": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "main": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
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
 "MTR_NUPLAN_EXISTING_A_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
  "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
 ],
 "MTR_NUPLAN_EXISTING_A_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
  "f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"
 ],
 "P12_OWNER_BRIDGES_29P_ok": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "P12_OWNER_BRIDGES_29P_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  "b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38"
 ],
 "ASK_P09_CG_DEV_ONLY_29O_r3": [
  "cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md",
  "b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"
 ],
 "ASK_P09_CG_DEV_ONLY_29O_r3_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt",
  "ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"
 ],
 "DISPATCH_A24_29M": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "DISPATCH_A24_29M_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "P06_CURRENT_BASE_AND_P12_MEASURE_29O": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "P06_CURRENT_BASE_AND_P12_MEASURE_29O_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ],
 "s4p": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/HANDOFF_SKEW_29P.md",
  "1ac06b33e60caa6924a665c96e3a5924c06528bee03ba213f6e13ed506c1a2b8"
 ],
 "s4p_r": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/CLAIMS_HANDOFF_SKEW_29P.txt",
  "e545a819ff87ace5a50a67c58bc90b582b26166f4bfea96a6cdba551419642de"
 ],
 "k11p": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/HANDOFF_P.md",
  "35c3ba7633f03666add5d7914e476570b5b3d9c5f9df0e3acdfb7e255d79574e"
 ],
 "k11p_r": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_HANDOFF_P.txt",
  "e91060a749da5c0b4e447584743b41e762edf649e780a9d92803eb80b838be9f"
 ],
 "npr": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/HANDOFF_ND_29P_r2.md",
  "6bc63ee065d4f099ac522ab651d87dc5407ff62bcd21ac8f2b5c243ddd5c1c8e"
 ],
 "npr_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/CLAIMS_HANDOFF_ND_29P_r2.txt",
  "be0e07d38dca64a51a88a786a4df87ae060060dccaee49c9d136beefe1690e73"
 ],
 "d2": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/HANDOFF_DT_JUNCTION_29O.md",
  "9d5aa5a028fbcedf2f7a1f1c7d4658450aa3cd0a26f34ea8efd360939f2504cb"
 ],
 "d2_r": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/CLAIMS_HANDOFF_DT_JUNCTION_29O.txt",
  "0247cd18236c9146fc55da576f7a5bee3afb65143b0be96d944489f65b86544a"
 ],
 "abp": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/HANDOFF_AB_A24_29P.md",
  "c97d6ceb6aba15702cbea565fe441a77447fa72f60cc3225dd804a48e03c1b5c"
 ],
 "abp_r": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/CLAIMS_HANDOFF_AB_A24_29P.txt",
  "f9f1cee6b265fcf58720e730c1740f643e4ad76a7bacd969dc1397f84a68a19f"
 ],
 "abinp": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/INPUTS_AB_A24_29P.tsv",
  "d3481cd6b25121f26d6d86e2e2c94a7ef6f300afa9c3d77f2ea85ecd0ad0eb4d"
 ],
 "clp": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/STOP_CL812_CONTACT_29P.md",
  "17261accbf6bdd21e995c5aba4c33c2dd6832b5cb2e6949c85df45d78c36e455"
 ],
 "clp_r": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/CLAIMS_STOP_CL812_CONTACT_29P.txt",
  "f3af53a64b4be639b2a7cea2c7b420a146bb329474939a7dbfbd5923e1dc85a7"
 ],
 "cltest": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/verify29p.py",
  "fb04606aa078bdafa89cd9d8cfd7ac6709ae791a2ca89c60a8453f6a69c99668"
 ],
 "clplan": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/PLAN_29P.txt",
  "da060bba9f0d6a1f1d13a5e572334c50fa27c820f8f7e32c0cf6c97760c4c338"
 ],
 "clsoft": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/local29p.py",
  "c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6"
 ],
 "sigA": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md",
  "52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258"
 ],
 "sigA_r": [
  "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
  "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
 ],
 "scope": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
  "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
 ],
 "scope_r": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
  "4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"
 ],
 "proof24": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_24.txt",
  "efb13e5a73452a72a54b4faa1f0f602d89e828c1f86786a2f02445bbd3cb51ea"
 ],
 "portsout": [
  "cl_mainline_coord_resume_20261226/takeover/records/ports_29p01.txt",
  "17dd95b0f34a1d614580e2c0d18ff52b55210274e2d91226bf3748793cae352d"
 ],
 "pdesk": [
  "cl_mainline_coord_resume_20261226/takeover/records/ROSTER_29P_01.tsv",
  "b8583e1b16c27c4177645e42cf8138d1415e6ecc433d72095f2ee2e46c05303e"
 ],
 "ep": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/PLAN_INCREMENT_118.md",
  "14268980e3450f4a990e2eb547be46b9f62ccd9c99a1ffb789205f543d42aacd"
 ],
 "ep_r": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_PLAN_INCREMENT_118.txt",
  "cac20e851ca408a750c7090bc2935f929d308bdc8c45a18af09f2ec319796704"
 ],
 "cp": [
  "cl_mainline_coord_resume_20261226/takeover/records/contact_p01.txt",
  "2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"
 ],
 "statusM": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29M_r4.md",
  "fb994603e3e911a436180c41ae14961eed08ecfa5bfcb4c74a088a36c4c6c68e"
 ],
 "statusM_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_STATUS_29M_r4.txt",
  "d4c75f8c5ec5e7e684cfaf8941fe98585cfe36505d403d760a69450d97513b8b"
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
rows=[s.split('\t') for s in v['pdesk'].splitlines()[2:]]
check('roles',len(set(x[2] for x in rows)),11)
check('acknowledged',all(len(x)==9 and x[-1]=='true' and x[3]==x[4] for x in rows),True)
check('finished desks', sorted(x[0] for x in rows if x[5]=='completed'), ['reg','s4'])
check('active desks',sum(x[5]=='inProgress' for x in rows),9)
for k in ('cltest','clsoft'):check('CL812 first frozen '+k,pins[k][1] in v['clplan'],True)
for txt in ['37081.921376546','36704.635206141','11.4955','12.8127','22898.7','22891.53','ACCEPTED_CHECK 271']:
    check('job evidence '+txt,txt in v['proof24'],True)
for key in ('d2','abp','npr','k11p','s4p','clp'):print(key, 'bound signed report only: read separately for scope and limitations')

self_check()
print("ACCEPTED_CHECK",len(pins))
