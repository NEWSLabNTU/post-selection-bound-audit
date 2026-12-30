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
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "6130": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md",
  "44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5"
 ],
 "6131": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt",
  "4e308f3dc508453b5b369f842a7b7c758f670fa5cf11038c16edf122a26def6d"
 ],
 "6132": [
  "cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md",
  "7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
 ],
 "6133": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229_3.txt",
  "81934f938c483d6ebe93370fbd10e6089da39be46728b1b3bf5af44f26496cf5"
 ],
 "6136": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/signed_heldout_29n.json",
  "30f1d64fdc49ebc26f069d52fff8b696c4ff44b597236743c2daf1d65eb3de8a"
 ],
 "6148": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "6149": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "6180": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/fitcore.py",
  "90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"
 ],
 "6181": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py",
  "15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"
 ],
 "6182": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/inputs.py",
  "9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"
 ],
 "6184": [
  "wayformer_posttraining_ports/policy31/cl1206_7b/fit241/plan.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6197": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "6223": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29N_r2.md",
  "149855fc4b37995d85723691d037f13c3617ce9b6df3ed52a6f4e581256f063e"
 ],
 "6224": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29N_r2.txt",
  "3948947dc92b1a18e089778ee7ac1f59e0778044a31100bf4d088b318ac6afca"
 ],
 "6240": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\HANDOFF_JOIN_N.md",
  "36a2378b80d07584f5f69717955cc85baa8d4eecd579c73b9dd8c7f928a84e3b"
 ],
 "6241": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\CLAIMS_HANDOFF_JOIN_N.txt",
  "962f64347bc37925df265ee157df6eb13862cf1a2f65736b25fb10f117e3a133"
 ],
 "6242": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\join_n.py",
  "c48b290a19bc0e79c6868edbafa8e32a538d6ecdd9bc272e2debad6b2461a09b"
 ],
 "6243": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\core_n.py",
  "539f32bcbbda92c96c60caa059e0db01c4206ca3a17b9e673c2d351d795469ba"
 ],
 "6244": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\HANDOFF_WF_CG_DEV_29N.md",
  "4517b2331b94b92eeae3d13c7bbf6b0c8210749d0f94048c8281af456306a897"
 ],
 "6245": [
  "cl1331_wf_nuplan_142\\primary_29a\\host_29h\\edge_29h\\29i\\29n\\ready_n\\next_n\\CLAIMS_HANDOFF_WF_CG_DEV_29N.txt",
  "4630df4ad35ec7815301ba1f71376a069b357eb4cf8813f90230753b2d70e40d"
 ],
 "6246": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\STOP_ENGINE.md",
  "8e495445ed03a96598c53bbe997347104198efe5d7bc1451714dbc8d5097e53c"
 ],
 "6247": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\CLAIMS_STOP_ENGINE.txt",
  "552ad224869fa58fc610d79b7aba49eaf3bd81088e94f66d89473a83a8845b80"
 ],
 "6248": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "6249": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6251": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29n_cg_direction.json",
  "be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12"
 ],
 "6252": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "6253": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "6254": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_29o.json",
  "19cabfd43b4ba2f503bdc9a112f2eae27a173c485b624d33fa92d3f1d9150323"
 ],
 "6255": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/HANDOFF_NEXT_08.md",
  "43c9d9f9682f332546b794ed279d738a8264b1bfea793a53625b0e30186a93c4"
 ],
 "6256": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/CLAIMS_HANDOFF_NEXT_08.txt",
  "64192ac485dac40823f18884a5fa4d73e9ddb192f73922f6d6bbc76b393c7f32"
 ],
 "6257": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_08_N.md",
  "0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"
 ],
 "6258": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_08_N.txt",
  "a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732"
 ],
 "6259": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/HANDOFF_P09_CONTROL_ADAPTER.md",
  "e489708d97b5b5fe30f99d596b7f1f1de7862fc6f86f1e4b66cb29ab0b3d4501"
 ],
 "6260": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/CLAIMS_HANDOFF_P09_CONTROL_ADAPTER.txt",
  "dbf2e4cbd55ca88eef3d4a499cc4467ed0999ee6f35a228eff31906b46d40d1b"
 ],
 "6261": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/PORTS.txt",
  "dfcc78d30cc9f5647aeb68ddf80222511294ed51a5a6cd3723fc751e43790fbe"
 ],
 "6270": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_scope_29K_17.py",
  "6558d67800f4c198728302e21433f0b4109938d7755702e870d3789528b50592"
 ],
 "6271": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_17.txt",
  "75dc75f09fd5570525726c34ec76eab0ed3f608887dc82c61cd118c4ddaddf2b"
 ],
 "6272": [
  "cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "6273": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\mtr_binding.py",
  "d1cadda161afa137e3983e1ce518165851b78a266d387dc9187de0d71713326f"
 ],
 "6274": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\dev08_entry.py",
  "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"
 ],
 "6275": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\observer.diff",
  "585f3970f68e572bfe145fcb7cc7eae55213512e88c6460ed6785fc2bb2a93fb"
 ],
 "6276": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\BINDINGS_08.json",
  "00a673de5aef6d88e0a6b165556f3588329c3b5c9d35becd4b036e3f5141d7c4"
 ],
 "6277": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\VERSIONS_08.json",
  "7d928ac3b4606ae1efc44f5d0bdebc3c7078c93edb74ecd5716e2bb4ad59a34c"
 ],
 "6278": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\verify_d.txt",
  "8dd37ecd6ddeb3d0cbab47661711a590b208dfd2cfdaf9ec6d24404234ef7075"
 ],
 "6279": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\test_issuer_n.txt",
  "79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767"
 ],
 "6280": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/control_adapter/records/first.txt",
  "bd4387edeeaa8ff73bf76c4f229eb1fe7430b5bfa9e9e6d7b360330815930661"
 ],
 "6281": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6285": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\HANDOFF_JOIN_N_r2.md",
  "18c0920268835a97a38941bf5cabd6a34cc6f15644f18ee4d9daa67d6af5ad9b"
 ],
 "6286": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\CLAIMS_HANDOFF_JOIN_N_r2.txt",
  "a8dca0eee002778ce2a1801c510673d1e81ae077dd7bb1325bf343e8773d5002"
 ],
 "6287": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\PLAN_O.md",
  "e8454c0e1988e6f7b79f5735d123ee5639f8d165f4038b6c1a036a4941c38a90"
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

for j in [6130,6132,6148,6196,6223,6246,6248,6252,6255,6257,6259,6285]:pair(j)
def original(i,lnk,q):
    check('parent references '+str(i),pins[str(q)][1] in v[i],True)
for cid,d in {"6272":"fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b","6273":"d1cadda161afa137e3983e1ce518165851b78a266d387dc9187de0d71713326f","6274":"971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c","6275":"585f3970f68e572bfe145fcb7cc7eae55213512e88c6460ed6785fc2bb2a93fb","6276":"00a673de5aef6d88e0a6b165556f3588329c3b5c9d35becd4b036e3f5141d7c4","6277":"7d928ac3b4606ae1efc44f5d0bdebc3c7078c93edb74ecd5716e2bb4ad59a34c","6278":"8dd37ecd6ddeb3d0cbab47661711a590b208dfd2cfdaf9ec6d24404234ef7075","6279":"79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767","6280":"bd4387edeeaa8ff73bf76c4f229eb1fe7430b5bfa9e9e6d7b360330815930661","6281":"ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164","6282":"4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66","6283":"737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a","6284":"f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"}.items():
    check('pre-pinned '+cid,pins[cid][1],d)
r=json.loads(v[6251])
for j,(id0,answer) in enumerate([('01a2c05e-58b7-7952-9407-f419e6866728','同意代转准备，真实拟合另批'),('01a2c05e-66c0-7711-93ec-34cf1bd04b8f','同意，按此限定并代转')]):
    item=r['directReplies'][j][1]
    x=json.loads(item['content'][0]['text'].splitlines()[1])[0]
    check('original direct reply', [item['type'],item['id'],json.loads(x['questionItemId']),x['answer']],['userMessage',id0,['request_user_input_async','call_b0586ca910f3407a8cafa4332395a295',j],answer])
for role,entry in json.loads(v[6254]):
    check('order '+role, [pins[str(c)][1] in entry['prompt'] for c in [6252,6253]],[True,True])
    check('real turn '+role, bool(json.loads(entry['result'])['turnId']),True)
for k in [6240,6244]:
    check('first retained',v[k+1].strip().splitlines()[-1],'RESULT: REFUSE')
    check('first source',v[k+1].splitlines()[1].split()[-1],pins[str(k)][1])
check('08 overlay',json.loads(v[6277])['members'],{Path(pins[str(c)][0]).name:pins[str(c)][1] for c in range(6273,6277)})
check('08 versions separate',json.loads(v[6277])['production_reference'],None)
check('08 registration absent',json.loads(v[6276])['C1']['registration'],None)
check('08 retained',v[6278].splitlines()[-1],'DELTA AND SYNTHETIC OBSERVERS PASS')
for i in [6279,6280]:check('test result '+str(i),v[i].splitlines()[-1],'RESULT: PASS')
check('control rows',len([l for l in v[6280].splitlines() if ' observed ' in l and ' expected ' in l]),13)
check('ndp unissued',json.loads(v[6250])['issued'],False)
check('ndp role count',len(json.loads(v[6250])['roles']),9)
check('proposed total gets',2915*3,8745)
check('last p12',v[6271].strip().splitlines()[-1],'ACCEPTED_CHECK 215')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
