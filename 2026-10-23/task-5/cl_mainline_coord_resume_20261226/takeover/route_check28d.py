from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"173":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md","1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba"],"174":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt","511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c"],"181":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],"183":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],"185":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],"187":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],"189":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],"190":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],"199":["cl_mainline_coord_resume_20261226\\takeover\\records/aux_dispatch28.json","404877b7dc681e0f051a0926c33cca331dbf1de1bf518cbe3e93016a6bf27376"],"203":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md","9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7"],"204":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt","07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389"],"209":["cl_mainline_coord_resume_20261226\\takeover\\records/aux_nuplandev_28.json","5562c7e7e2cbe9c93b16fa361c6cc2091de366af24289682cfb9545ed9beee38"],"272":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],"273":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51"],"503":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\run28c.py","3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"],"506":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md","7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f"],"507":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_PLAN_STUDENT_28C.txt","ea91bbb1b4615aa69b03004ae313dcc169b96c6669b713be2c4a8d4bcb1eb91b"],"520":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\HANDOFF_STUDENT_28C.md","f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"],"521":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_HANDOFF_STUDENT_28C.txt","8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"],"550":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r4.html","9c211d94134b76a6a09445cd596739dc2bec52d710e46f2d5e332f4daeff3fa8"],"560":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md","a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"],"561":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_STUDENT_AND_AUX_28C.txt","dce92cbd1ce14d5d1cf8f38eef21a44ecb5a67e73b06d1ca71f3b05ef0ea67d2"],"570":["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],"571":["cl_mainline_range_table_20261224\\CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt","dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67"],"572":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_A04_diagnostic_28d.json","d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d"],"574":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"575":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"576":["cl162_policy_pipeline_code\\code\\cl162\\features_v1.py","aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"],"577":["cl1005_multi_object_autobot_dev\\CODE_FREEZE_CL1005.md","2b33a1f78120c07b5ddb2eea266357b5b045c5c26909f6b30a7723237936103f"],"578":["cl1005_multi_object_autobot_dev\\build_config.py","567edbb50baadf8315f058686dc23cc2f5cb173a80b338b10e6c7ad9ce561ccc"],"579":["cl_mainline_coord_resume_20261226\\takeover\\records/first_ack_28d.json","3728d0dc18026dc2fab553890c69b2a5cd1ed7f0f5893dbf31ac49eb92cc5653"],"580":["cl162_policy_pipeline_code\\SHA256SUMS_CL162.txt","8cbcfbb18db6c7634819e47d37f87256bd8e660d2a649ac7431986416e108f2d"],"581":["cl259_direction_prior_selection_controls\\code\\cl240_run.py","59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad"],"582":["cl1005_multi_object_autobot_dev\\code\\cl240_run.py","59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in (173,189,203,272,506,520,560,570,574): pair(i)
m=json.loads(v[572])
answers=json.loads(m['reply']['content'][0]['text'].strip().splitlines()[1])
for i,want in enumerate(("同意，含对象数分组并代转","同意，限上述诊断并代转")):
    a=answers[i]
    check('owner response '+str(i),a['answer'],want)
    check('question id '+str(i),json.loads(a['questionItemId']),['request_user_input_async',m['question']['id'],i])
    check('original question '+str(i),a['question'] in m['question']['text'],True)
    check('relay question '+str(i),a['question'] in m['relay']['prompt'],True)
    check('relay decision '+str(i),a['answer'] in m['relay']['prompt'],True)
d=json.loads(v[579]);w=json.loads(v[199]);n=json.loads(v[209])
orig=dict(nd=w['AN'],wf=w['AW'],mt=w['AM'],d=w['AD'],nw=n[0],nm=n[1])
check("roles",sorted(d['receivers']),sorted(orig))
check("six separate receipts",len({t["turnId"] for t in d["receivers"].values()}),6)
for k,t in d['receivers'].items():
    sent=json.loads(d['notifications'][k]['result'])
    check(k+' original role',t['threadId'],orig[k]['threadId'])
    check(k+' earlier turn',d['previous'][k][2],'completed')
    check(k+' assigned',t['turnId'],sent['turnId'])
    check(k+' received',bool(t['messages']),True)
    prompt=d['notifications'][k]['prompt']
    check(k+' order/receipt',all(pins[str(i)][1] in prompt for i in (574,575)),True)
    check(k+' D',next(s for s in v[1800].splitlines() if s.startswith('**D ')) in prompt,True)
def at(i,n,s):
    line=v[i].splitlines()[n-1]
    check(f'C{i} line {n} contains {s}',s in line,True)
check("CL162 manifest",pins["576"][1]+" *./code/cl162/features_v1.py" in v[580].splitlines(),True)
at(576,28,"PAST, ANCHOR, DT, K = 21, 20, 0.1, 14")
at(576,41,"distance of the last valid frame to the origin")
at(576,213,"N != K + L")
at(576,325,"['N_w']) > K")
at(576,395,"'replaceable': int(int(m['N_w']) > K)")
at(576,396,"'ego_speed_t0_mps'")
at(578,13,"'cl240_run.py'")
at(578,57,"!= sha(os.path.join(SRC, f))")
check('local CL240 code two versions',pins['581'][1],pins['582'][1])
at(581,159,"if Lw[k] >= 1")
at(581,222,"if len(side['cand_ids']) != Lw[k]")
at(185,90,'空白、只有不换对象修正够得着的信号、只有真实位移够得着的信号、两样都有')
at(187,41,'带门整段修正（纵、横两轴）、N6')
at(187,47,'按外折各自的切点')
at(187,56,'没出手记零')
at(187,58,'不拿 a 与 f 的窗训练')
at(181,72,'主读 F − V 是全部可替换窗的')
at(181,324,'不过门')
at(503,81,'(3,4000,6)')
at(503,101,'z>0.')
print("Scope: documentary references only. No inventory of live data or any approval to reuse real inputs.")
check('post',sha(script.read_bytes()),sys.argv[1])
