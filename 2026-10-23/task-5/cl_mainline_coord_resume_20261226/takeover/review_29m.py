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
 "5012": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5013": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_ACTIVE_29K_r2.txt",
  "28c5620cfc843fb7a9450455be872326a96675b70ab4ad2a7151ad1bcfbecccf"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5392": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/HANDOFF_P09_COMBO_29L.md",
  "c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b"
 ],
 "5393": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_COMBO_29L.txt",
  "471e5571f35e12f00f6d67ce8a6df7f7d1893247a231c8932c534d32afee4396"
 ],
 "5430": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/HANDOFF_P09_RESERVATION_29L.md",
  "899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6"
 ],
 "5431": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/CLAIMS_HANDOFF_P09_RESERVATION_29L.txt",
  "a820d76d305c40960db199ce4b6a4f6ec6b66a06b69c87de3545fa87a5ada090"
 ],
 "5455": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "5456": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "5500": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DEPLOY_READ_29L.md",
  "9d75ff08c944fdbd67174c2c4fe147c0fe34ea68c272fe74674125a59d29b0da"
 ],
 "5501": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DEPLOY_READ_29L.txt",
  "bdc61fe7d780c5c95eac0eb85e21508a174f5ed3a8fece8588b0e60ba56fd351"
 ],
 "5514": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "5515": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "5517": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_ND_29L.txt",
  "3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c"
 ],
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5526": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "5527": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "5539": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_09.txt",
  "121df5c6b8adecf42066a428153e80550ae30d1319db6982c245271ed685ac4c"
 ],
 "5545": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_deployment_29m.txt",
  "55eee9b0a39c3c67e7824dd39a9a526640354af919464eda954a898c82499634"
 ],
 "5546": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/PRE.txt",
  "75fb1469b53828db2539fa5a893854ba70bf14dabd33ab0ddc85a8827750c50a"
 ],
 "5547": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/test_placement.py",
  "fc1d586438ef68c0001792b16fd74918b88475c971a9bc9879ea09237bfcf90d"
 ],
 "5548": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/test_placement_29m.txt",
  "db733e93f35a7703e3f667ae40224d612c73b99044372bc508cf2c92a94ef9bc"
 ],
 "5551": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/diag_placement_29m.txt",
  "6d3749703bca06cfdfba3b7464716e20f299051febbf2359b88597055ddf3d44"
 ],
 "5552": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/cause_and.diff",
  "c2a070164cffc622cf49bb75bc93ccb2a905945b01c762d940c259f513685f6b"
 ],
 "5553": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/test_placement_r2.py",
  "844ac215501509dc1c4a4043ea34d056f0898c0c8d341e079bdf062a75551ab3"
 ],
 "5554": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/test_placement_29m_r2.txt",
  "a6a8a04b3ee54eecaaaa31e082aa8d56e0d706de29d9282571da64ea6c79ef11"
 ],
 "5556": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_NDP_DENSE_ADAPTERS_29M.md",
  "dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a"
 ],
 "5557": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt",
  "d88804eb81760a6c0829665c67e1bbefa63b0ae0d20d2fbf51fe8dd30c0ea3cb"
 ],
 "5560": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/join3.py",
  "2a5e1e082a8d8d2ce0b0584e3b572938d4297af0bbb97959066b2afccb6487a9"
 ],
 "5563": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/records/first.txt",
  "e68288be09e3ddb963403ab953afb4bfb17c805605af5d6e713127b63647db75"
 ],
 "5566": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m/first.unissued.json",
  "f3cf5edc168b0c3a8d58cea765a5b0105dbb5c9953253bd12dea8b8c1743c430"
 ],
 "5567": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m/final.unissued.json",
  "0911f144ec3b08a02ad89fea8a880716a0f3b35f87fc875fb2a572662f1a071e"
 ],
 "5568": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m/records/first.txt",
  "bb14e5d300b67de6aad158258da16c0ef39dcac35b6b6cec1ae44c6b16576a16"
 ],
 "5572": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m/records/accept01.txt",
  "df4d3f9459c34fa32795a215b689abb6fa5238fe8e9507fa38f6ebc8de632d76"
 ],
 "5576": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_REMAINDER.md",
  "3958595382e44fff568119ae3ae11c18632629aeb0f34232d1592b8031415993"
 ],
 "5577": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_REMAINDER.txt",
  "c87ad9cc0f3f4653499710c3bf7e2ea84ccefd419938b021d0016a3c7c70ceb5"
 ],
 "5578": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m/REPORT_CACHE_29M.md",
  "dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7"
 ],
 "5579": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m/CLAIMS_REPORT_CACHE_29M.txt",
  "734a8309c37d3736b5036716aefd1cc6f20168c51195e4cc3fe3556d77b2943b"
 ],
 "5581": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_cache_29m/records/layout01.txt",
  "caeba83b4ec078acf7a2e5eb75f3e0684045eacd8152b95583ec85fbc1995688"
 ],
 "5585": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/HANDOFF_JOIN3_r2.md",
  "c5d526550d352789aebb02a11d8ad0872990096c9e7bd953bfe3020bf3bf7de1"
 ],
 "5586": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/CLAIMS_HANDOFF_JOIN3_r2.txt",
  "039db19c35ca045ce283ace068f959cc7ca55f5a63a0ef6c8623fc08724522fc"
 ],
 "5587": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/HANDOFF_BRIDGE_r2.md",
  "c78c517e67dcb1a11a592feb24c5b5ba15616dd006d5a4bfc233d7adc9081921"
 ],
 "5588": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/CLAIMS_HANDOFF_BRIDGE_r2.txt",
  "df6d98a7b3e28f8349534beaa1f30c37a14e78d56cd85a6327ad7f9e8fc74679"
 ],
 "5591": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/records/bridge_first.txt",
  "c74bdda16c425b6cae469cb655632711b8dcaee6f52b00b725499948849f29f7"
 ],
 "5592": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/records/bridge_status.txt",
  "ad59b8669312d61e9e6cf9d7ab1e9830bd705d6e0dcf3c74fbf0a8b588a2e7a9"
 ],
 "5593": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m/HANDOFF_MTR_FIT_29M_r2.md",
  "31bc01c0a3d71969f6fd83881c215805537a96c952f2f08257c1bde1612f55a1"
 ],
 "5594": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_fit_29m/CLAIMS_HANDOFF_MTR_FIT_29M_r2.txt",
  "e224159627d4546f8bc2c566c13fcf5e40e6e7b9d8ba2b45440c1b7c7eac11bf"
 ],
 "5595": [
  "cl_supp04_paired_futures_20261229/HANDOFF_29J_B3_FIXED_R2.md",
  "bdb40c5cc862cdf30b521a0dc4a480bcfec10191605bb00a3044319a1140f816"
 ],
 "5596": [
  "cl_supp04_paired_futures_20261229/CLAIMS_HANDOFF_29J_B3_FIXED_R2.txt",
  "6ca7c5639bcc3eee39fd04f2af4b636ab89843292e97db71236d289cd2e30c63"
 ],
 "5597": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "5598": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_DEPLOY_29L.txt",
  "eb2254ebfd7ff102ca6745bebff244cc5ed71f4eba3336fcd603c51bd7f8a105"
 ],
 "5622": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "5623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "5642": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "5643": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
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

for j in [5012,5160,5392,5430,5455,5500,5514,5520,5526,5556,5576,5578,5585,5587,5593,5595,5597,5622,5642]:pair(j)
check("source",v[5525].strip().splitlines()[-1],pins['5520'][1])
check("earlier retained test parser identical",ast.dump(ast.parse(v[5547]))==ast.dump(ast.parse(v[5553])),True)
check("first discrepancy retained",v[5554].strip().splitlines()[-1],"all home observed True expected False")
for k,p in [(5566,"first_round"),(5567,"final_blind_fit")]:
    doc=json.loads(v[k])
    check("stage",[doc['stage'],doc['launch_allowed']],[p,False])
check("pc execution gates",v[5568].strip().splitlines()[-1],"PASS checks 53 planned rejections caught as Stop 27 plus two denied CLI calls. No execution rights.")
check('synthetic join',v[5563].strip().splitlines()[-1],'RESULT: PASS')
check('cache payload','raw6 observed 466392012930 expected 466392012930' in v[5572],True)
check('bridge exit',v[5592].splitlines()[0],'exit=0')
check('bridge',v[5591].strip().splitlines()[-1],'RESULT: PASS')
for tok in ['B3 direct primary keys observed 16 expected 16','B3 cached primary keys observed 16 expected 16','B3 exact score/supplement payloads observed 235 expected 235']:
    check(tok,tok in v[5591],True)
for k in [5539,5517,5545]:
    check('prior accepted '+str(k),v[k].strip().splitlines()[-1].startswith('ACCEPTED_CHECK '),True)
for token in ('AB29K01','WF29K01'):
    lines=[s for s in v[5539].splitlines() if s.startswith(token+' launched_ns')]
    print(lines[-1])
    check(token+' cpu advanced',float(lines[-1].split()[8])>float(lines[-2].split()[8]),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
