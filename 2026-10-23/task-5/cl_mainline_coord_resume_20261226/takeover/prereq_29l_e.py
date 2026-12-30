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
 "3640": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28k\\HANDOFF_NDP_28K.md",
  "3e6518aeab82c72d78bbc7c5d23ede69f234134a68f10f2250de365ca5a568b5"
 ],
 "3656": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\HANDOFF_MTR_WOMD_28K.md",
  "a4d061e777454972ae0fb9055aa647aad9419813b510dfb15dca77e046720299"
 ],
 "3662": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28k\\HANDOFF_DENSE_28K.md",
  "05727901186fa8dc01e1be09109c0c6a5fa26fe77eff37793673b0b08d681dcb"
 ],
 "3668": [
  "cl1328_wf_origin\\aux_wf_28k\\HANDOFF_WF_28K.md",
  "cd6267e3f183dc3ca71ded5e25b454c3398871814a06eb7702154bba7c0149af"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5013": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_ACTIVE_29K_r2.txt",
  "28c5620cfc843fb7a9450455be872326a96675b70ab4ad2a7151ad1bcfbecccf"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5101": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_SEPARATE_CELLS_29C.txt",
  "884d5953a5fa25b72305d58400f0291c3c33096e6f18b7e228dd5f6f7d66fc38"
 ],
 "5102": [
  "cl_mainline_coord_resume_20261226\\takeover\\W09_AUDIT_SCOPE_29B.md",
  "ff0553d56e65b605e516dd836ae6979472a26c034f02b0e31c492309fc5eb710"
 ],
 "5103": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W09_AUDIT_SCOPE_29B.txt",
  "6dbba1a5dd4609f4326ce60aea899b4f8fed2073d3e18d9bdea068ab4e310a8e"
 ],
 "5108": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28K_r2.md",
  "af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3"
 ],
 "5109": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28K_r2.txt",
  "c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3"
 ],
 "5110": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md",
  "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
 ],
 "5111": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_35_ASSIGNMENTS_28K_r2.txt",
  "07302fbf61c8b84473eedd97b9a247019418250542b8839cafae64855aa06206"
 ],
 "5112": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "5113": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5115": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/HANDOFF_29B.md",
  "6bd8547e7f7df0ad2916138d7aa23e8955895c2160f52b79ef0bf4492fe264af"
 ],
 "5116": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/admin_29b/CLAIMS_HANDOFF_29B.txt",
  "13c09b7a3b347ae0c1c85248d5ec26a5c1cef88787595af254575c9ad4e21d3c"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5118": [
  "cl1329_keyan11/aux_nd_28k_pass/CLAIMS_HANDOFF_ONE_PASS_K.txt",
  "3acfaca9c35ba96bd9a7776432a84f23c16944aa15e3c563c3117a904d8eee4e"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5120": [
  "cl1329_keyan11/aux_nd_28k/CLAIMS_HANDOFF_AUX_K.txt",
  "62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5122": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ratio_29b/records/synthetic29.txt",
  "3581e30f6f44fb8863fbddc95973194844fb4e06d9640c41221d9b4b1934f6ed"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5126": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "5127": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "5130": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 "5131": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
  "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
 ],
 "5132": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_DISTANCE_28D_01.md",
  "bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"
 ],
 "5133": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt",
  "8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"
 ],
 "5134": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md",
  "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"
 ],
 "5135": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt",
  "74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"
 ],
 "5136": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 "5137": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
  "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
 ],
 "5138": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 "5139": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 "5140": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "5141": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "5142": [
  "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 "5143": [
  "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
  "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
 ],
 "5144": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_28h/DELIVERY_MTR_WOMD_28H.md",
  "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
 ],
 "5145": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_28h/CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
  "5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"
 ],
 "5146": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/HANDOFF_DENSE_PORT_28H.md",
  "ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a"
 ],
 "5147": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/range_a04_28h/CLAIMS_HANDOFF_DENSE_PORT_28H.txt",
  "58a6e21a5dc4816bf19663c90dcf3d1030de793d67910b95c647ff0eeed1eefd"
 ],
 "5148": [
  "cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md",
  "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
 ],
 "5149": [
  "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt",
  "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
 ],
 "5150": [
  "cl1331_wf_nuplan_142/range_a04_28h/HANDOFF_NW_A04_28H.md",
  "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
 ],
 "5151": [
  "cl1331_wf_nuplan_142/range_a04_28h/CLAIMS_HANDOFF_NW_A04_28H.txt",
  "3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b"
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

for j in [5100,5102,5108,5110,5112,5115,5117,5119,5130,5132,5134,5136,5138,5140,5142,5144,5146,5148,5150,5012]:pair(j)
check('owner new','可以并行跑就并行跑' in v[5114],True)
check('owner previous',all(s in v[3800] for s in ['同意 A25、A26、A27 三项','先报，不要为此单独开流','辅助实验不占这三项的人手','同意 A24']),True)
for j,a in [(5123,3716),(5124,3652),(5125,3823),(5126,3821),(5127,3820)]:
    check('original '+str(j),any(l.startswith('C'+str(a)+' | sha | ') and l.endswith(' | '+pins[str(j)][1]) for l in v[5100].splitlines()),True)
check('ratio retained','checks 25 pass' in v[5122],True)
for j in [3640,3656,3662,3668]:
    check('original '+str(j),any(l.startswith('C'+str(j)+' | sha | ') and l.endswith(' | '+pins[str(j)][1]) for l in v[5108].splitlines()),True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
