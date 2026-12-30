from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"272":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],"292":["cl_mainline_coord_resume_20261226\\takeover\\AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md","2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"],"505":["cl_mainline_coord_resume_20261226\\takeover\\records\\review_student_28c.txt","e6e909abc9be59e2c96a07989087b2d9577c396cfd1d39090ceb1663d88ea764"],"515":["cl_mainline_coord_resume_20261226\\takeover\\records\\review_provenance_28c.txt","1fb69a283a4e0c113cd084cb3d3a937d4d1064da6318dc71c3c8bfe5e123be4e"],"516":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\result28c.json","322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3"],"517":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\run28c.txt","69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729"],"518":["cl_mainline_coord_resume_20261226\\takeover\\records/student_precommit_order28c.json","5f5a690768efa64fd82c35abea91dcdb93670b6d295af7b8d129f62649ae0752"],"520":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"],"521":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],"522":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\audit28c.txt","7ffa818bd528932446415dc98829dc276d082b7c87a9e615f0a627f1b1cfb158"],"523":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\audit28c_e1.txt","39d7e1da4c8d68ff7692b5e8c722ab535b6d6984b1157431e9054b4cc5cffe9a"],"530":["cl1328_wf_origin\\aux_parent_direct28\\direct28_final.py","2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273"],"531":["cl1328_wf_origin\\aux_parent_direct28\\custody28.py","affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c"],"532":["cl1328_wf_origin\\aux_parent_direct28\\PLAN28.md","259ed64aeb39f13182b9ac6aabd5a7fc9b074631b4cd032bcd1a25d5639a5f8d"],"533":["cl1328_wf_origin\\aux_parent_direct28\\PRECHECK_DELTA.txt","42bec352abc5862ce22221fd0d43ceb292f0f9dd28e49c29b367a6e59ac7a333"],"534":["cl1328_wf_origin\\aux_parent_direct28\\HANDOFF_A23_DIRECT_28C.md","2bece67f6a7d257e0d12d94951cb240c779f54c65b7eff58a7d8219bac8e5f4b"],"535":["cl1328_wf_origin\\aux_parent_direct28\\CLAIMS_HANDOFF_A23_DIRECT_28C.txt","f10f8d93b0478e47f4cd7270c8b0c019eaf7d9c09159c33758f64b6483e951ee"],"536":["cl1328_wf_origin\\aux_parent_direct28\\records\\check28.txt","8bc59e57c3816f985ffac8b9529cbb4c91363087b1f8994cbe40115a87d44854"],"540":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\source_links.py","b79dc2262adcc5fae5560604907935c8c86e19ca61481e347c0ec76c90acad7b"],"541":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\source.plan","ac22478d06c892ff29fcdeba3e887215d739a16c02699d0e48ab4a4bdd90817e"],"542":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\records\\links.post","d4c06c8d9122acc3513c3302547efa8224f62414eff294eafcf611ef80bab416"],"543":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\records\\scan.post","a628aa7474e9554d73603ed09aff6b903fd65111da0492e6fb25e5db9d423ae3"],"544":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\records\\helper_E.txt","3af195e1ce28f1e218654f145dcdc0ed89a0f1f5663e5b662dd11f6c52a7f08e"],"545":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\W09_W12_HANDOFF_28C_r2.md","be7e78681d112067aa2e2d5cbcfd2e953b2ff16c95be40653c39acefd94fb06e"],"546":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\CLAIMS_W09_W12_HANDOFF_28C_r2.txt","676daca20015bed2c2790350a242d2b70828b06cdbf596accd31ea2ebf0226f3"],"549":["cl958_reviewer_tools_v6\\r3\\commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],"556":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\W09_W12_HANDOFF_28C.md","eefadc03db2b3b9296bc0e37e9c1378d1678e3654f0a8811042a54899495a810"],"557":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\records\\gate.post","642a45a52fde2b3575480b20b88ece5726af810e56307b61134f749f3438671c"],"558":["cl_mainline_coord_resume_20261226\\takeover\\records/coord_dense_clarifications28c.json","17bab631d04cb1b03c6925642ced7046c636107b2a4843c24283229d256a4386"],"559":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\code\\subset_job.sh","73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a"],"564":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\W09_W12_HANDOFF_28C_r3.md","aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca"],"565":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w09_origin28\\CLAIMS_W09_W12_HANDOFF_28C_r3.txt","25586006f5414f86766c5f615fd526c513680a296062c91f829134970f6affd3"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in [520,534,564]:pair(i)
check('delivery 520 pin',pins['272'][1] in v[520],True)
check('delivery 534 pin',pins['292'][1] in v[534],True)
check('delivery 564 pin',pins['292'][1] in v[564],True)

check("r2 refusal evidence", "claim C54 failed" in v[546] and "RESULT: REFUSE" in v[546], True)
check("r1 refusal evidence","REFUSE C47 audit.py has newer siblings: audit28.py" in v[557],True)
check("r2 old lines",all(l in v[545].splitlines() for l in v[556].splitlines() if l),True)
check("r3 scope",v[564].strip()==v[545].replace("main118|reader133","main118\\|reader133").strip(),True)
check("r3 content", "main118|reader133" in v[559].splitlines()[20],True)
check("r3 match",any(l.startswith("C54 line") and "main118|reader133" in l and l.endswith("MATCH") for l in v[565].splitlines()),True)
check("positive",json.loads(v[516])['control'],'PASS')
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS scope and issued versions')
