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
 "4": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 "2300": [
  "cl1328_wf_origin\\range_a04_28h\\HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 "3113": [
  "cl_mainline_coord_resume_20261226\\takeover\\READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md",
  "84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4"
 ],
 "3115": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A23_PARENT_28I.md",
  "fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059"
 ],
 "3200": [
  "cl_mainline_coord_resume_20261226\\takeover\\accept_first28i.py",
  "615dfa02b2897aaf2dd59a22ab77c3b2e30394776902bc8eb90d05f5dec3d3aa"
 ],
 "3201": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_first28i.txt",
  "6aea5b1eab2f68b68ef51bef508d4e91591732eb37af61686071c2d4cf0036fc"
 ],
 "3210": [
  "cl1329_keyan11/aux_28i_key/HANDOFF_A25_KEY.md",
  "6cc334e629fe78bba3af072205c9c581f7cc5546563de567d010f87966a8c497"
 ],
 "3211": [
  "cl1329_keyan11/aux_28i_key/CLAIMS_HANDOFF_A25_KEY.txt",
  "3138afcdf4a3afb9466f6ac9be27c9742486c87d087e80b82a158445c366340a"
 ],
 "3212": [
  "cl1329_keyan11\\aux_28i_key\\records\\verify_key.txt",
  "b95e56c6006de290a1f8f645f13adfca8eea161a48baccc6b944eacbf6e03b98"
 ],
 "3213": [
  "cl1329_keyan11\\aux_28i_key\\aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "3214": [
  "cl1329_keyan11\\aux_28i_key\\records\\key_only.diff",
  "ae7e73138497c8539a50fb8091636dac9edc7453bd01f9706ae9dcc4c2caa869"
 ],
 "3220": [
  "cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md",
  "737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9"
 ],
 "3221": [
  "cl1332_mtr_nuplan_118/aux_28i/CLAIMS_HANDOFF_NM_28I.txt",
  "ff3f8be598529b3c78aca1df4f6e9ccd1f3efa13ed45cc29e2da9fd8afe1630e"
 ],
 "3222": [
  "cl1332_mtr_nuplan_118\\aux_28i\\records\\accept_i.txt",
  "dabfd5633fe072695fee6df976a0ca4b04499aa7cdf9f146d89c9681964c4d16"
 ],
 "3223": [
  "cl1332_mtr_nuplan_118\\aux_28i\\records\\roles_i.tsv",
  "79f8d683e0137080e5286e724f21127f0b828f302d3294f506dac09c9d21b0df"
 ],
 "3230": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i_recheck/HANDOFF_MTR_A17_A18_28I_R2.md",
  "946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0"
 ],
 "3231": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/aux_28i_recheck/CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt",
  "4f35611d9665f9212b237e2aaa5b967c1eae15e1412bd6bd8a3ac1374e6d7652"
 ],
 "3232": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\judge_r.txt",
  "120cc87b30f1930a3650f6f01f3101cccbe28dfca8cb463a5cb2801ae12052bd"
 ],
 "3233": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\legacy_r.txt",
  "6eb805901f73e409d3b081221421d8e6809e332a5a0f2bde4ab6ae21319a83e1"
 ],
 "3234": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md",
  "65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0"
 ],
 "3235": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_STOP_MTR_WOMD_28I.txt",
  "795bbec29118e85a2fee845d7557a6082eb828b87358a79dd6ad8685f11da3f7"
 ],
 "3240": [
  "cl1328_wf_origin/aux_28i_boundary/HANDOFF_W05_INDEPENDENT_28I.md",
  "4e6ec8ee4b9241bf56112e80adfb7397c6f2f6fe284c8b6e181768e6d433b19f"
 ],
 "3241": [
  "cl1328_wf_origin/aux_28i_boundary/CLAIMS_HANDOFF_W05_INDEPENDENT_28I.txt",
  "6a3e3061cd921e967bab4d2ea102b3a6a2c1b9c469260baef91daf86dcd11a5c"
 ],
 "3242": [
  "cl1328_wf_origin\\aux_28i_boundary\\records\\checked.txt",
  "d23f8d1bbd93e1b93292d62d0beca5fc82cd1ebe3bcb4b399670ce4737163ca4"
 ],
 "3243": [
  "cl1328_wf_origin\\aux_28i_boundary\\records\\reference.txt",
  "45c9ea9f3a7c3f7b03b4f41c66b6ea9c2a7a4d561cb4bbe7bb649b8a9c6b862e"
 ],
 "3260": [
  "cl1328_wf_origin/aux_28i_parent/HANDOFF_A23_PARENT_28I.md",
  "280d5f13a51f79f28b6e451ae4925f16f60854c3f49f4b69faa4d6967adc2af3"
 ],
 "3261": [
  "cl1328_wf_origin/aux_28i_parent/CLAIMS_HANDOFF_A23_PARENT_28I.txt",
  "2b580c6248f7e7fa4de1fa3eac4bcbc27bab7186b0838591e168002725ff4d82"
 ],
 "3262": [
  "cl1328_wf_origin\\aux_28i_parent\\parent28i.py",
  "f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3"
 ],
 "3263": [
  "cl1328_wf_origin\\aux_28i_parent\\records\\checked.txt",
  "aaf43b0d471d3e63987fe9a761e6039615a87d858b7cfe6bfac2c8939608b17e"
 ],
 "3264": [
  "cl1328_wf_origin\\aux_28i_parent\\PUBLIC_SOURCES.json",
  "db63f73fe5ba152d0108557b7d11c6cca2d95865ac330da0ea46b54d960b5f19"
 ],
 "3265": [
  "cl1328_wf_origin\\aux_28i_parent\\records\\audit.txt",
  "c9fce2feaf436f8c1b52eb751f48e292199df9c9b3743898f9cb63809e7191f6"
 ],
 "3266": [
  "cl1328_wf_origin\\custody_probe39\\handles39.py",
  "83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a"
 ],
 "3267": [
  "cl1328_wf_origin\\custody_pc41\\supervisor41_final.py",
  "990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703"
 ],
 "3268": [
  "cl1328_wf_origin\\custody_pc41\\parent41_final.py",
  "57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070"
 ],
 "3269": [
  "cl1328_wf_origin\\aux_parent_direct28\\custody28.py",
  "affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c"
 ],
 "3270": [
  "cl1328_wf_origin\\aux_parent_direct28\\direct28_final.py",
  "2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273"
 ],
 "3280": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/final_roles_28i.json",
  "789f84f8579b6c8a12d96ea8b19bf97daf25edd23c0b1ff27c18dde1267faf9d"
 ],
 "3281": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_28i.json",
  "b7ceb0e6ee93c2d44fec74ff2c491ce4b55bf9a78ed72878af41e8c0efb76d8c"
 ],
 "3282": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/followon_28i.json",
  "71f9a5459452bca31ee1ffefcb12c43dbeb1eab0030af3754d14c57ac97f3950"
 ],
 "3300": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_51_OWNERS_28I.html",
  "68e090368e586dd8a27763f276cd0ca23699c5cd91836c90d15abbc5a52635df"
 ],
 "3320": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/decision_28i.json",
  "dfd8241285f51d40fa4be810de799dc1a12ca555b1b55a89752e0a5f7de74315"
 ],
 "3321": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28i_q3.txt",
  "777eda860d281b9c705f454a67a2ae19b9fd710b5a8bc9f2504e3b6a30993497"
 ],
 "3322": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28i_q1.txt",
  "dc724b5cae83fce47fc3eee772f50357611356d2236a6c74429e284a7fd6f1b1"
 ],
 "3323": [
  "cl1329_keyan11\\REPORT_TOTAL_KEYAN11_20261221.md",
  "90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529"
 ],
 "3324": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W15_REVIEW_28I.md",
  "dc3e498a16b13d036d094b4242c5270069a9462e7ac13e6431f317019c5a5a6d"
 ],
 "3325": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W15_REVIEW_28I.txt",
  "4b50d0a4ce6b20e0a836966d4afe8e515fbdf0b3952fafdc0dca100eb285e543"
 ],
 "3326": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W05_TWO_BATCHES_28I.md",
  "ed98a2c4af4376426f2a418e1a47847a93f1f01056f7bcf20b4967100a08b84f"
 ],
 "3327": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W05_TWO_BATCHES_28I.txt",
  "dd2c8bcad154d7cd0a1efe2678e11d7632c57304332984a4866b34f469edad57"
 ],
 "3328": [
  "cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md",
  "73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"
 ],
 "3329": [
  "cl275_noise_controls_v0_2\\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
  "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79"
 ],
 "3330": [
  "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I.md",
  "b2f2de15a03b5ac6e07fe531f256e5c75d5674bfa5400c2994528bfa1fdf7baa"
 ],
 "3331": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I.txt",
  "40b8635b4ddcbac76822fad20c3b49557f3b1bf6198b9227fa6454b80084c96a"
 ],
 "3332": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I.md",
  "171c9d9e07a09e4e46a07c255748f4997b717e8fd89931f5ffed3d5913558585"
 ],
 "3333": [
  "cl1329_keyan11/w15_review_28i/CLAIMS_W15_REVIEW_28I.txt",
  "8fec77f4fdcb1c4257199171f9d10f573c86e91b297a99daad95be372596da16"
 ],
 "3334": [
  "cl1329_keyan11/w15_review_28i/records/gate_15.txt",
  "8eb0fff95c72baabe8d0c3e4fa34faa85c274e95ab584d9807d483f1873f14e2"
 ],
 "3335": [
  "cl958_reviewer_tools_v6/r3/gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "3336": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3337": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3338": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W15_VALUE_KIND_28I.md",
  "4ff399c1207e39664149a6d792714d487baa95bea4c21959cc1229ae6fbeebd0"
 ],
 "3339": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W15_VALUE_KIND_28I.txt",
  "ca9abd31bbcf313df0b1207ebbfa9179c6b3e99b5b241a832e3db74976b65838"
 ],
 "3340": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/display_28i_e.json",
  "e3c21ead69d79e3414c68ae187b2db99465ab732f9a4ef20f9b5f94626533f86"
 ],
 "3341": [
  "cl1328_wf_origin/w05_plan_28i/HANDOFF_W05_TWO_BATCHES_28I.md",
  "6404ef66d8e9b4f1acf2608a3f3c224a9916af8c056aa7f6ff3c222ead34cdb1"
 ],
 "3342": [
  "cl1328_wf_origin/w05_plan_28i/CLAIMS_HANDOFF_W05_TWO_BATCHES_28I.txt",
  "8c8b745109a7df2e0771bd3ee7036adee3990d9cc312e15702a39e36623e7230"
 ],
 "3343": [
  "cl1018_womd_noise_after_main_reads\\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md",
  "5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4"
 ],
 "3344": [
  "cl1304_keyan10_execution\\wayformer\\RECEIPT_WOMD_CL1304.md",
  "3e29ab2039fed9aacca9c1d9db233be1e13d66c6cb34d9f6d381852a3fe7ab2d"
 ],
 "3345": [
  "cl1304_keyan10_execution\\wayformer\\SIGN_WF_TRAIN_CL1304_r2.md",
  "10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32"
 ],
 "3346": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W05_TABLE_CITATIONS_28I.md",
  "e21883e26431efdb015ec4d92b043d19c8f63f14c58baf3b2a5f4464249a3bfa"
 ],
 "3347": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W05_TABLE_CITATIONS_28I.txt",
  "941bbf7f087d432d0005babf99dcedf3f22322c4c237f2fa7764100ef1f40bb8"
 ],
 "3348": [
  "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r2.md",
  "9912c3a96c4ffaa9834caa04aebb5eecbca13ae11142c71ae857ecd5b6fa4466"
 ],
 "3350": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/version_refusal_28i.txt",
  "05ee59ccbd31c68ab05089a4819f7afd8c65d51739c433c88a3984abd14ce581"
 ],
 "3351": [
  "cl836_reviewer_superseded_check/superseded_check.py",
  "b107e9352078368b14716c85c9c39c29202017454b4c89c6394abda1032690ec"
 ],
 "3352": [
  "cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "3353": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "3354": [
  "cl1328_wf_origin/w05_plan_28i/HANDOFF_W05_TWO_BATCHES_28I_r2.md",
  "d8dbb9b009ab09643fc92fd420b663a6b48d877fa95c007b4ac584694674fa15"
 ],
 "3355": [
  "cl1328_wf_origin/w05_plan_28i/CLAIMS_HANDOFF_W05_TWO_BATCHES_28I_r2.txt",
  "5f36d009cdcf4a129f88bfdef28064233a120c529b8418900069b13ac54bd4f2"
 ],
 "3356": [
  "cl_mainline_coord_resume_20261226\\takeover\\W05_W06_W07_TWO_BATCH_METHOD_28I.md",
  "f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5"
 ],
 "3357": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W05_W06_W07_TWO_BATCH_METHOD_28I.txt",
  "5bfd9d623304d2b70d2443780cc5572ce3f412dccd0842f9570c14caf1048a4b"
 ],
 "3358": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I_r2.md",
  "90408b4bfd791567d7c0375b1af64eb5ce79a4f1e64b53b5a420af323e88affe"
 ],
 "3359": [
  "cl1329_keyan11/w15_review_28i/CLAIMS_W15_REVIEW_28I_r2.txt",
  "f6ee8fee8afe43e881fec19765a41dc92f7b58ee09340a8b5e53968fe59d0cb9"
 ],
 "3360": [
  "cl_mainline_coord_resume_20261226\\takeover\\REVIEW_W15_NDP_28I.html",
  "c723394aaa5e7e8cde55b1c9177da4a5bfe515baa807bb5779f28d4434712c63"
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

for j in [3210,3220,3230,3234,3240,3260,3324,3326,3330,3338,3346,3352,3354,3356,3358]:pair(j)

from collections import Counter
source=json.loads(v[4].split('<script id="source" type="application/json">')[1].split('</script>',1)[0])
orig=[r for r in source['rows'] if r[0][0]!='P' and r[4]!='已收']
rows=json.loads(v[3300].split('<script id="manifest" type="application/json">')[1].split('</script>',1)[0])
check("r11 continuation",[r['id'] for r in rows],[r[0] for r in orig])
check("all prior statuses",[r['prev'] for r in rows],[r[4] for r in orig])
check("unique",len(set(r['id'] for r in rows)),51)
check("groups",dict(Counter(r['id'][0] for r in rows)),{'W':19,'N':10,'A':22})
check("branch status",dict(Counter(r['tag'] for r in rows)),{'入口':2,'补证':20,'前序':20,'硬停':6,'暂缓':3})
check("HTML ids",re.findall(r'<tr id="([WAN]\d+)"',v[3300]),[r[0] for r in orig])
for r in rows:
    check(r['id']+' accountable',bool(r['owners'] and all(r['owners']) and r['status'] and r['evidence'] and r['next'] and r['now']),True)
for key in (3300,3360):
    for link in sorted(set(re.findall(r'href="([^"]+)"',v[key]))):
        target=(Path(pins[str(key)][0]).parent/link).resolve()
        check(str(key)+' link '+link,Path.cwd() in target.parents and target.is_file(),True)
check('first round',v[3201].strip().splitlines()[-1],'ACCEPTED_CHECK 66')
orders=json.loads(v[3281])+json.loads(v[3282])['additional']
check('original sessions',len({x['threadId'] for x in orders}),12)
check('scope notice',all(o['d'] for o in orders),True)
check('routes complete',len({o['k'] for o in orders}),len(orders))
for k,r in json.loads(v[3280]).items():
    check('returned '+k,any(x['k']==k and all(x[tag]==r[tag]==r['sent'][tag] for tag in ('turnId','threadId')) for x in orders),True)
    check('response '+k,bool(r['admin'].strip()) and r['status']=='completed',True)
for i,j in ((3210,3212),(3220,3222),(3230,3232),(3230,3233),(3240,3242),(3358,3323)):
    check('evidence '+str(j),pins[str(j)][1] in v[i],True)
for i in (3213,):ast.parse(v[i])
check('A25',len(re.findall('^case ',v[3212],re.M)),25)
check('A25 exit',v[3212].strip().splitlines()[-1],'exit observed 0 expected 0')
check('N10',v[3222].strip().splitlines()[-2:],['total 81 non-accepting 74 PC-only no execution authority','RESULT: PASS'])
check('MT initial comparison',re.findall(r'compared leaves (\d+) differences (\d+)',v[3233]),[('244','6'),('144','6'),('225','3')])
check('MT independent',v[3232].strip().splitlines()[-1],'PASS R2 synthetic only, 8 properties 3 positives 13 negatives')
check('WF independent',v[3242].strip().splitlines()[-1],'RESULT: PASS')
a=json.loads(v[3320])
for j,k in [(3,3321),(1,3322)]:
    parts=a['content'][0]['text'].split('\n\n')
    check('unaltered decision '+str(j),v[k].strip()==a['id']+'\n'+parts[0]+'\n\n'+parts[j],True)
check('W15 initial',v[3333].strip().splitlines()[-1],'RESULT: REFUSE')
check('W15 rejections',v[3333].count("UNKNOWN KIND 'value'"),4)
vals=lambda t:re.findall('^C182[0-3] .*',v[t],re.M)
check('same 4 literal claims',len(vals(3332))==4 and vals(3332)==vals(3358),True)
check('four validated',len(re.findall(r'^C182[0-3] VALUE ',v[3359],re.M)),4)
md=[s for s in v[3358].split('### 核对记录')[0].strip().splitlines() if s and not re.match(r'^# |^Tier 1|^Action:|^Kind:',s)]
normal=[re.sub(r'(\[C\d+\])+','',s.removeprefix('## ').replace('**','')).replace(" 。","。").strip() for s in md]
page=[re.sub('<[^>]+>','',s) for s in re.findall(r'<(?:p|h2)(?: [^>]+)?>(.*?)</(?:p|h2)>',v[3360])]
check('W15 paragraphs',len(page),10)
check('W15 faithful text',normal==page,True)
check('WF initial',v[3342].strip().splitlines()[-1],'RESULT: REFUSE')
before=v[3341].splitlines()
after=v[3354].splitlines()
check('WF doc length',len(after),len(before))
check('WF three rows',[j+1 for j in range(len(after)) if before[j]!=after[j]],[16,41,43])
for j in [16,41,43]:check("WF references "+str(j),re.sub(r' (\[C\d+\])+(?=\|$)','',after[j-1])==before[j-1],True)
new=v[3356].splitlines()
check('note corrections',[i+1 for i in range(63) if new[i]!=after[i]],[27,29,31])
for j,b,c in [[27,"**W05、W06 搜索。**","**N1、N1b 搜索（W06 小幅，W07 曲线）。**"],[29,"**W07 重测。**","**N2 重测（W06 第一批两幅）。**"],[31,"R(ε)=d′_B/h′，H̄′/H̄=h′/h 只列点。","R(ε)=d′_B/h′，两幅均报点值与第 4 节的名义配对带。H̄′/H̄=h′/h 只列点。"]]:
    check('label only '+str(j),after[j-1].replace(b,c)==new[j-1],True)
check('archive reason',"REFUSE C3330" in v[3350],True)
check('final scope','主读不重开' in v[3352] and '只作曲线展示' in v[3352],True)

public=json.loads(v[3264])
pathhash=lambda i:[pins[str(i)][0].replace('\\','/'),pins[str(i)][1]]
check('A23 six sources',public['code'],[pathhash(i) for i in [3262,3266,3267,3268,3269,3270]])
check('A23 dispatch',public['dispatch'],pathhash(3115))
check('not a permit',public['never_issue_here'],True)
for i,fields in [(3262,dict(_DIRECT=3270,_SUPPORT=3269,_PARENT=3268,_SUPERVISOR=3267,_HANDLES=3266,_DIRECTIVE=3115)),(3267,dict(NT=3266)),(3270,dict(SUPPORT=3269,SUPERVISOR=3267,PARENT=3268,ORDER=3113))]:
    const={s.targets[0].id:s.value.value for s in ast.parse(v[i]).body if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name) and isinstance(s.value,ast.Constant)}
    for name,k in fields.items():check(str(i)+' '+name,const[name],pins[str(k)][1])
check('parent negative',v[3263].count("expected 'refused' observed 'refused' MATCH"),16)
check('parent result',v[3263].strip().splitlines()[-1],"RESULT: PASS")

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
