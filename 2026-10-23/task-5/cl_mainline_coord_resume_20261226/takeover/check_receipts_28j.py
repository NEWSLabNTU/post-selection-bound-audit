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
 "3300": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_51_OWNERS_28I.html",
  "68e090368e586dd8a27763f276cd0ca23699c5cd91836c90d15abbc5a52635df"
 ],
 "3400": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_and_pre_28j.json",
  "6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"
 ],
 "3401": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "3402": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "3403": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/first_28j.json",
  "37865a7a4285858a5f991f0eb8e9f97b45bcb4a7970d503c0f40b97d55e9d73f"
 ],
 "3405": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_28J_ORIGIN.md",
  "bd3bf742be9a0d1a6b72a4ce0130608000a8d776d6a6339a3b1e5d74074e6de5"
 ],
 "3406": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_28J_ORIGIN.txt",
  "a2baac831306cf8e4e8e1678abad7d277bd089230f37d27bcb0402bd56510112"
 ],
 "3407": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/cache_note_28j.txt",
  "bc55e9e8a6b0cfb4100f437e53e2a4f32fcdda4debaff8d1f1e9c81e8790282c"
 ],
 "3410": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/source_28j.json",
  "946122a8ca3215ae859f2a809a21cfc3c79bef6bb1c6f812d8f65955690ef37e"
 ],
 "3420": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j/HANDOFF_NDP_28J.md",
  "244efe8f3919edb7c024d2a35f008d31b9b01ee74deb7d9ed1c1b8fe7d9861c4"
 ],
 "3421": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j/CLAIMS_HANDOFF_NDP_28J.txt",
  "3d8c041d296e20488d62c1c28a84b477c64647828c4fbce43f69f951c141a208"
 ],
 "3430": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NDP_OCCUPANCY_28J.md",
  "5f2e90ff24ee6351503a75ebc952631bd455db24b9f810de97bf6499947f0327"
 ],
 "3431": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NDP_OCCUPANCY_28J.txt",
  "0dd4b77a8e6b3244aba769928ed7f0cacbb752f9ea1aa9cd442da549a6e485a7"
 ],
 "3432": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_28j.json",
  "c3dd53a92997691788e0dc99cdfe9f0fcd6d3c2fb207114919afc27d2279696e"
 ],
 "3433": [
  "cl_mainline_coord_resume_20261226\\takeover\\check_first_28j.py",
  "ce9a84024151dbef9517f064aa1765ccfb69761a9f680b6bc34ed4bb48e0c02e"
 ],
 "3434": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_first_28j.txt",
  "41b267e1a02658708699b45275e4940a5400a92bd8beca680587e159290d4655"
 ],
 "3440": [
  "cl1331_wf_nuplan_142/aux_nw_28j/HANDOFF_NW_28J.md",
  "624a67d4b1e2d460889c6b77c2dba91d2bfdf184da667490dc4ba77394e370fc"
 ],
 "3441": [
  "cl1331_wf_nuplan_142/aux_nw_28j/CLAIMS_HANDOFF_NW_28J.txt",
  "c9d551248ccd47516a781b5c7fb57f17652384c1dd4dd7b247b89adb5f079cda"
 ],
 "3442": [
  "cl1331_wf_nuplan_142\\aux_nw_28j\\join_28j.py",
  "9254b5c90abf976fd56f3f24be878a869046eeb36d9d6ed2b1339d5399efc0e1"
 ],
 "3443": [
  "cl1331_wf_nuplan_142\\aux_nw_28j\\noise_axes_28j.py",
  "41f04d93f4bf393dc4f3b7bfaacce57166540adf534c196844084daab7f96209"
 ],
 "3444": [
  "cl1331_wf_nuplan_142\\aux_nw_28j\\records\\verify_28j.txt",
  "8a4373122cef3db21d159c0b2a45de4c4e3e1f84a231198edafef1dc5d4ee9f8"
 ],
 "3450": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_mt_28j/HANDOFF_MTR_WOMD_28J.md",
  "5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46"
 ],
 "3451": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_mt_28j/CLAIMS_HANDOFF_MTR_WOMD_28J.txt",
  "c5df0f1484b50d2a0e99bf7896eb390a15a13d66c1576284a142c452fd2898ca"
 ],
 "3452": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\a18_j.py",
  "a1d60572020ecd4c3a5c60e56321d0997c716e95e97758a0ed76a15cd720b008"
 ],
 "3453": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\check_a18_j.txt",
  "194c902c0f13178f4b33846eb2de07a0e7f0cf25557d4c917b80172fc1991d66"
 ],
 "3454": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\lineage_j.txt",
  "0ca9a24f361494a6b5dc7d44106a6b79da113c4197427a14dbb8e0a8a314b67e"
 ],
 "3460": [
  "cl1329_keyan11/aux_nd_28j/HANDOFF_AUX_J.md",
  "e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f"
 ],
 "3461": [
  "cl1329_keyan11/aux_nd_28j/CLAIMS_HANDOFF_AUX_J.txt",
  "3b75710c68dfb4638399eb5953ee19fea52725a2b6336638166e8a88d181b52f"
 ],
 "3462": [
  "cl1329_keyan11\\aux_nd_28j\\cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "3463": [
  "cl1329_keyan11\\aux_nd_28j\\menu_j.py",
  "17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"
 ],
 "3464": [
  "cl1329_keyan11\\aux_nd_28j\\reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3465": [
  "cl1329_keyan11\\aux_nd_28j\\records\\A24_j.txt",
  "778395337e7747e267116dbcdde054c668f951039a17c15b3da11c9251f72b65"
 ],
 "3466": [
  "cl1329_keyan11\\aux_nd_28j\\records\\A25_j.txt",
  "a09cc5989ab8541887213e1acacdd7f4f4e69e834fc05daa681baa7245fd865b"
 ],
 "3467": [
  "cl1329_keyan11\\aux_nd_28j\\records\\A26_j.txt",
  "2203a8dd532817ff600d2df6f3869e258b12f1acded50f16de89d9dfd4a11a41"
 ],
 "3468": [
  "cl1329_keyan11\\aux_nd_28j\\records\\A27_j.txt",
  "082a96e9a28db7a0ab596580ebb3b11c9ddf7c25f7faa3e03d9db954df73ce3a"
 ],
 "3470": [
  "cl1328_wf_origin/aux_wf_28j/HANDOFF_WF_28J.md",
  "63b5d0ba41fadf8da1acf8d9a4f08e29a9fe191e55396d5a7f05f9dfcb417361"
 ],
 "3471": [
  "cl1328_wf_origin/aux_wf_28j/CLAIMS_HANDOFF_WF_28J.txt",
  "082ee867f0fa83200cb7f4e77eabb51d970013bd64955ba8077b6d71feef598b"
 ],
 "3472": [
  "cl1328_wf_origin\\aux_wf_28j\\noise28j.py",
  "65a34c6afe5867dd05ea26c42e683ea6e610956dce14bb09e60b8e1e77e95b12"
 ],
 "3473": [
  "cl1328_wf_origin\\aux_wf_28j\\paired28j.py",
  "6fcb9ef434617be2d3b9d790d38e50d154f74b5304de98d1bacccb3d04eee612"
 ],
 "3474": [
  "cl1328_wf_origin\\aux_wf_28j\\records\\checked.txt",
  "8890e4fb47702bf1269655303b96968332e500b9c38978a56d7c8745e2497785"
 ],
 "3475": [
  "cl1328_wf_origin\\aux_wf_28j\\records\\outer.txt",
  "af97eef6ff9dd1341e33c12dede9a10ec2b931ec40431821cb9f37062bdce1b4"
 ],
 "3476": [
  "cl1328_wf_origin\\aux_wf_28j\\records\\trace.txt",
  "e71be80c16cb5ef68dd9ca7c731978ede8e0ec293f08d6b8864ac9f86e497c6e"
 ],
 "3480": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_28J_SOURCE_LINKS.md",
  "680a12da9fe94d0d62f6bde08b1cbe6370fa477863a528ecd15bf54dd78384b0"
 ],
 "3481": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_28J_SOURCE_LINKS.txt",
  "cddf84842bce95f4c8f45807cff3e3f38f0d0d4ea1eb96b48389ea395a428922"
 ],
 "3484": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j\\records\\accept_j.txt",
  "d83a6c4c378f6fc755dc432efa102ee357c339b373cbcf191b0b23746fd13953"
 ],
 "3485": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j\\nm10_j.py",
  "c6c5e9241e87eb6f111e2ed37498dc85459e42809eec62645ff8283b32df7249"
 ],
 "3486": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j\\PLAN_NM10_28J.md",
  "b310eb374be969c0fd1ad198d38a6d0d8d4b9bffee7d10b062377126b2c71116"
 ],
 "3487": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j\\CLAIMS_PLAN_NM10_28J.txt",
  "66659b2bc5077b9656db9ff87ee3538e88676857042c91f108ca167545d5b0b1"
 ],
 "3488": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j\\accept_j.py",
  "3493f8e2e6af9f1279635702ae68a34d716c51c0d9e45580404201cbe9702682"
 ],
 "3490": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_N10_READBACK_CLASS_28J.md",
  "2f88e1212091f575e03c661ced99cd93eb17c3a47fbffd118908bffab3786789"
 ],
 "3491": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_N10_READBACK_CLASS_28J.txt",
  "3902074ac892f5674d11480b51232d0a6aee5d0a5a4b31afeab9e3e81b6e9365"
 ],
 "3492": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/source_links_28j.json",
  "914ec328aa5debc96996385b3ca4150f373b28901a6f9dce2e5e1cc9fe277aa5"
 ],
 "3493": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\post_checkpoint_executor\\DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md",
  "883e0fd2bc42f69150699f81d73669cdca3c9c997b7f0c7277219515e2c71080"
 ],
 "3494": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md",
  "b2ecc9026801fa31dab6b26f683447b47085ad769303094a3e8e0579054d2423"
 ],
 "3495": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\post_checkpoint_executor\\REVIEW_WOMD_AB_R5.md",
  "a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6"
 ],
 "3500": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j_occupancy/HANDOFF_OCCUPANCY_28J.md",
  "ed5f8ca0ccaab1dc42aa14976269160e62a99286b3ccee0ec3123efa91b9b9f1"
 ],
 "3501": [
  "cl_mainline_coord_resume_20261226/takeover/aux_np_28j_occupancy/CLAIMS_HANDOFF_OCCUPANCY_28J.txt",
  "751e3d5a2bc501492a6f8b8ca873bbcb79b68ec6f789582c237da3b11de2b786"
 ],
 "3502": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j_occupancy\\bridge_occupancy.py",
  "7c6ec73bfbdfaee2df6d4bb78b6eaa49af2304c476afd85bd22b9364aa51dfe8"
 ],
 "3503": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j_occupancy\\records\\boundary.txt",
  "b70f2ce8707d80ef2e8748d8c0a1c4b50b92ba192d3fc7b1cba5f91533635ba3"
 ],
 "3504": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j_occupancy\\records\\occupancy.diff",
  "ee419e7d4f8956fd68e216ce5cda964825842f3f16f6122d24e8b382a55b1b45"
 ],
 "3505": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_np_28j_occupancy\\records\\run.txt",
  "a845544ffa63a870bdc2c79350605babea259191de3797a2e97c26ff128ca4f6"
 ],
 "3510": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/HANDOFF_DENSE_28J.md",
  "4db004e501a9a97c92c07a9cfda21bdd2cc35972f47d12ae4d1c6561c03df050"
 ],
 "3511": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/CLAIMS_HANDOFF_DENSE_28J.txt",
  "931d65afbc531de2152c2abd4218c3a016d0de390355a68472401bb7ecad3ab0"
 ],
 "3512": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28j\\records\\w13.post",
  "c3a7cd789f47ec40973d511d23adbc07768d1d45ca3c1d879f38933ec23e71ff"
 ],
 "3513": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28j\\records\\w11.post",
  "eb615b50d2217e5d28940befad1fc04828a6caee262b1610881689812f9218c4"
 ],
 "3514": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28j\\records\\ports.post",
  "ffb107b0b2ca0d4a1926741d9ef1bbf343acaaef643dfa9595c9e33533f0636f"
 ],
 "3515": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28j\\ports_j.py",
  "c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f"
 ],
 "3516": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md",
  "d6f334a286b180d2d0b50cc809ea6928dca0919c50b6a72a03c45df7daea71cf"
 ],
 "3517": [
  "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt",
  "50e971e27807193ad5fcbb0e87bc9def516df3b8906970b293958a02901ade5d"
 ],
 "3518": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/HANDOFF_NM10_PARENT_28J.md",
  "b1a36d8b2cc73c1f60f3aa51d02ae2f9ffccff5e394830c99d7b84d186d18556"
 ],
 "3519": [
  "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_HANDOFF_NM10_PARENT_28J.txt",
  "b07888f7cab3a47c277d474ac72aa49267d2936ebcf260b925e2994e3fbcd05c"
 ],
 "3520": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\records\\accept_parent.txt",
  "57eb3ce1af187c8f176ffd5972c7147d9b92b732bc8182f26f6a38ea7018f45e"
 ],
 "3521": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\accept_parent.py",
  "75e1c9007bcf47f523694a45d1e37051b335d059b567003e420edcc8cc1062cc"
 ],
 "3522": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/final_28j.json",
  "14947f51dff8e14a8e197c8aa94529c6efb36e6991807339461b2bc04422b9f3"
 ],
 "3523": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_28j_more.json",
  "87120db87e1af3cc214c6a5bd6171dc53da1589dbef6a4006c727432ad97b1ac"
 ],
 "3524": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\nm10_parent.py",
  "f0cf5bb84d96e3e8475d1a4e34a4698f8a0531b07d9f1ccc7348ee58673fcebb"
 ],
 "3525": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\records\\diff_parent.txt",
  "8603bc910bc9ef1768e1845b1ad190080ffb3af51afa4ed931a2104672994493"
 ],
 "3526": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\PLAN_NM10_PARENT_28J.md",
  "3069713ea9cd14709405bc1976e0f86a50a7ebce033d308c2ffffee07ba913b4"
 ],
 "3527": [
  "cl1332_mtr_nuplan_118\\aux_nm_28j_parent\\CLAIMS_PLAN_NM10_PARENT_28J.txt",
  "bfaaadf6894913ba9b42e02cc1a3f79879b26610a71a90a65e4bbe2559f761e7"
 ],
 "3530": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_40_DEPENDENCIES_28J.html",
  "c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c"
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

for j in [3401,3405,3420,3430,3440,3450,3460,3470,3480,3486,3490,3500,3510,3516,3518,3526]:pair(j)
import collections
issued={**json.loads(v[3432]),**json.loads(v[3523])}
check('commands to roles',len(issued),17)
check('individual roles',len({a['result']['threadId'] for a in issued.values()}),13)
check('turns',len({a['result']['turnId'] for a in issued.values()}),14)
check('D',all("**D 检索范围。**" in a["prompt"] for a in issued.values()),True)
returns={**json.loads(v[3410]),**json.loads(v[3492]),**json.loads(v[3522])}
check('returns',len(returns),13)
for k,z in returns.items():
    check('response '+k,[z['threadId'],z['turnId'],z['status']],[issued[k]['result']['threadId'],issued[k]['result']['turnId'],'completed'])
    check('order '+k,0<z['startedAt']<=z['completedAt'],True)
    check('response correspondence '+k,z['sent'],issued[k]['result'])
check('new NDP scope',issued['npj2']['result']['turnId']!=issued['npj']['result']['turnId'],True)
for a,b in [('npj2','npj3'),('ndj','ndj2'),('nmj','nmj2')]:
    check('continued same assignment '+b,issued[a]['result'],issued[b]['result'])
def rows(i):
    data=json.loads(re.search(r'<script id="manifest"[^>]*>(.*?)</script>',v[i],re.S)[1])
    check('unique rows '+str(i),len({r['id'] for r in data}),len(data))
    return {r['id']:r for r in data}
old=rows(3300)
now=rows(3530)
check('20+20',len(now),40)
for typ in ['补证','前序']:
    req=sorted(k for k,x in old.items() if x['tag']==typ)
    check('source '+typ,len(req),20)
    check('same ids '+typ,sorted(k for k,x in now.items() if x['was']==typ),req)
check('state counts',dict(collections.Counter(x['tag'] for x in now.values())),{'追证':19,'可拆分':16,'停止追件':1,'按令后置':4})
check('policy holds',sorted(k for k,x in now.items() if not x['tasks']),['N16','W21','W23','W24','W25'])
for k,r in now.items():
    check('label '+k,[r['name'],r['model']],[old[k]['name'],old[k]['model']])
    check('tasks '+k,all(t in returns for t in r['tasks']) and bool(r['owners'] and r['now'] and r['next'] and r['evidence']),True)
base=Path(pins['3530'][0]).parent
check('links missing',sorted(link for link in set(re.findall(r'href="([^"]+)"',v[3530])) if not (base/link).is_file()),[])
check('no missing values','undefined' in v[3530],False)
check('n04-06',v[3444].strip().splitlines()[-1],'PASS checks 46 single-fault rejections 21')
check('n04-06 rejects',len(re.findall('^reject/',v[3444],re.M)),21)
check('a18 by fold',len(re.findall(r'^J1\.\d\.\d observed=',v[3453],re.M)),15)
for s in ['J2.full signed wire observed= True expected= True','single-field rejections observed= 17 expected= 17','A18 J END PASS']:
    check(s,s in v[3453].splitlines(),True)
check('design vs issuance',[s.split(' expected=')[0] for s in v[3454].splitlines() if s.startswith('DESIGN-CROSSWALK b02_')],["DESIGN-CROSSWALK b02_45301.part observed= ['A', 'B', 'none', 'AB']","DESIGN-CROSSWALK b02_45302.part observed= []","DESIGN-CROSSWALK b02_9602.part observed= []"])
for k,(pos,neg) in enumerate([(1,5),(4,5),(5,4),(4,4)],24):
    lines=v[k-24+3465].strip().splitlines()
    check('a'+str(k),[sum(s.startswith(t) for s in lines) for t in ['PASS ','REJECT ']]+[('A%d RESULT: PASS'%k) in lines,lines[-1]],[pos,neg,True,'exit observed 0 expected 0'])
lines=v[3474].strip().splitlines()
check('wf',[sum(s.endswith(' MATCH') for s in lines),sum(s.startswith('reject ') for s in lines),lines[-1]],[80,20,'RESULT: PASS'])
check('NDP count corrected','0 <= n <= 31 and (not L or n == 31)' in v[3502],True)
check('NDP observations',[int(s.split(' ')[0]) for s in v[3503].strip().splitlines()[:-1]],list(range(1,67)))
check('NDP end',v[3503].strip().splitlines()[-1],'FINISHED occupancy-only observations 66')
check('CL250',('All 5,858 unique windows preserve the SDC, raw20 anchor, ordered baseline and outside slice.' in v[3495].splitlines()[9]),True)
check('N10 initial',v[3484].splitlines()[32],"P5 wrong readback parent observed 'READBACK_EXIT' expected 'READBACK_ARGS'")
def value_match(a,b):
    if a==b:return True
    if a.startswith('{') and b.startswith('{'):
        return json.dumps(ast.literal_eval(a),sort_keys=True)==json.dumps(ast.literal_eval(b),sort_keys=True)
    return False
for i,e,s in [(3512,32,"W13 handoff checks ended"),(3513,44,"W11 handoff checks ended"),(3514,11,"PC original layout adapters done")]:
    z=v[i].strip().splitlines()
    check('dense '+str(i),[z.index(s),z[e+1]],[e,'exit observed=0 expected=0'])
    check('dense observations '+str(i),all(value_match(*row.split(' observed=',1)[1].split(' expected=',1)) for row in z[:e]),True)
check('N10 new classification',v[3520].splitlines()[32],"P5 wrong readback parent observed 'READBACK_ARGS' expected 'READBACK_ARGS'")
check('N10 assertions intact',v[3521].splitlines()[15:238]==v[3488].splitlines()[15:238],True)
expected=v[3485].replace("require(needs == [job.task] and done.get('pass')","require(needs == [job.task], 'READBACK_ARGS')\n        require(done.get('pass')")
check('N10 only split the parent check',expected==v[3524],True)
check('N10 cases','coverage observed [17, 23] expected [17, 23]' in v[3520].splitlines(),True)
check('N10 no permission and failed',[('PENDING_NOISE_PERMIT' in v[3520].splitlines()[44]),('STOP_ZERO' in v[3520].splitlines()[45])],[True,True])
check('N10 report references previous exact bytes',all(pins[str(i)][1] in v[3518] for i in [3516,3517]),True)
for i in (3521,3524,3526,3527):
    check('N10 pins '+str(i),v[3520].count(pins[str(i)][1])>=2,True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
