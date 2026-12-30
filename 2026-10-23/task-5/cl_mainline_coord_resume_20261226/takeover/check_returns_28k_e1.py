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
 "146": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\contract_r3_frozen\\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "3510": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/HANDOFF_DENSE_28J.md",
  "4db004e501a9a97c92c07a9cfda21bdd2cc35972f47d12ae4d1c6561c03df050"
 ],
 "3601": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "3604": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issue_28k.json",
  "b5a5fa9224faef4abdaf686057e36e6feb562512d39886487dd89ddc7b3ee5a1"
 ],
 "3605": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_CUSTODY_28K.md",
  "78534da7143f2d972579fa4a775969ab9fbf7ebbe93ee32f5b2d0f18f869eaaa"
 ],
 "3633": [
  "cl_mainline_coord_resume_20261226\\takeover\\AB_MINIMUM_BINDING_28K.md",
  "c2434e112d4cc35f37293d3b75fe0a47adc43ac6a258c48a29a3e8f141fa8a14"
 ],
 "3662": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/HANDOFF_DENSE_28K.md",
  "05727901186fa8dc01e1be09109c0c6a5fa26fe77eff37793673b0b08d681dcb"
 ],
 "3663": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28k/CLAIMS_HANDOFF_DENSE_28K.txt",
  "c8d0d17adcde0e2ffb12907a1d0d4d979dd051796953fdf70f583f7dd8b2b552"
 ],
 "3674": [
  "cl1332_mtr_nuplan_118/aux_nm_28k/HANDOFF_NM_28K.md",
  "8bddfe798c20333f9ac717a60a57c3254d606160f6a1df9691be776740706db0"
 ],
 "3675": [
  "cl1332_mtr_nuplan_118/aux_nm_28k/CLAIMS_HANDOFF_NM_28K.txt",
  "2a033f03a6de0938c30962df0c52ad7eedca7408c1c157efaa397a4d8d428a1b"
 ],
 "3676": [
  "cl1332_mtr_nuplan_118\\aux_nm_28k\\noise06_window.py",
  "d73c14a97dcb6d73dce1fd23f0e7c9c0ba7ad24ee699a9d296d658d637094495"
 ],
 "3677": [
  "cl1332_mtr_nuplan_118\\aux_nm_28k\\records\\accept_k.txt",
  "a21983639661e4b00c2a080ee8f5c83c5121b881a9872aeba35f01d19f52541d"
 ],
 "3681": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/later_dispatch_28k.json",
  "47e0a625d3f63b3ed95b2d8a92c7b1774b99a01b1e8e80e49ee7fb9274afd838"
 ],
 "3682": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/matrix_28k.json",
  "279be132be14bb2f80dba8be83f027b6c872f7a501f237cd528c5dcee9038aa9"
 ],
 "3684": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_release_28k.txt",
  "28379d981645d7fc27add90cbf34c6f455e27494db9505a44f9518d21d775fb6"
 ],
 "3692": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "3696": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/second_wave_28k.json",
  "c88742b46d80aef8d023d40d8c059986c11418a41a78ed2df5b6a6f1ad9c6226"
 ],
 "3705": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NDP_REUSE_28K.md",
  "0630b749482c409983ecf8bf2d1a000d57b96289eb30812990c95895a1f1d7f3"
 ],
 "3706": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NDP_REUSE_28K.txt",
  "e8023b2c4aa6e208f3fe37557437714df0c51b6e85454040782cec21c3ccbb4a"
 ],
 "3707": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "3708": [
  "cl1329_keyan11/aux_nd_28k_pass/CLAIMS_HANDOFF_ONE_PASS_K.txt",
  "3acfaca9c35ba96bd9a7776432a84f23c16944aa15e3c563c3117a904d8eee4e"
 ],
 "3713": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28k\\records\\curve.post",
  "eb932df9e2bcfad9eb9f7a653b5a10a7bebbb518eb3c81b2b4c66801d4cf87fb"
 ],
 "3714": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28k\\records\\subset.post",
  "f73c916cf5cd4d3225ea2fd9529f299068cd63b89ea38f1d20610d87cb757f89"
 ],
 "3715": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_dt_28k\\records\\retained.post",
  "1f3c35cbfbcc3451b5672eb8ff71b0c29ecf5d61a9933d40382d1c2cfcf3c357"
 ],
 "3716": [
  "cl1329_keyan11\\aux_nd_28k_pass\\one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "3717": [
  "cl1329_keyan11\\aux_nd_28k_pass\\records\\verify_pass.txt",
  "1efbd734a9eee838967156de968699bc0461af06f6fe2a4566950371fcdca2d1"
 ],
 "3719": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_N10_FORMAT_28K.md",
  "7cce5281aaa1987a0c3166c20433dd3794f1444181fdfd0ad159177e9dbcf84c"
 ],
 "3720": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_N10_FORMAT_28K.txt",
  "cd6414a4f1ee70b70b137a9492c8a7ade552ae4fb334ca6dec277bfc6dff1340"
 ],
 "3721": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/relay_28k.json",
  "65220f3eaac9c5c1162350c01ea0ec545205aa48df786bae027fca5a3219b1ff"
 ],
 "3722": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K.md",
  "a6668d45358a53231d0f8f9a9c7f23cb473696ae8a7b6be8c090a1c7e5832958"
 ],
 "3723": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_35_ASSIGNMENTS_28K.txt",
  "2a7048060aca57125dc2d626b1e4318858b5a9778eea49ff7d0d8d5041a4a140"
 ],
 "3724": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/board_28k_references.json",
  "f45130a7536929a968343189866aabf81f9ba62238e196e7d855e2eb56ac29f5"
 ],
 "3725": [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_35_ASSIGNMENTS_28K_r2.md",
  "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
 ],
 "3726": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_35_ASSIGNMENTS_28K_r2.txt",
  "07302fbf61c8b84473eedd97b9a247019418250542b8839cafae64855aa06206"
 ],
 "3727": [
  "cl1274_118_priority\\DRAFT_CL1274_DENSE_BASELINE_118.md",
  "8dd5a8770f7fc9072a54efaf88f2a73d6430893a3ff8b9467ff2a1685eaaadc3"
 ],
 "3728": [
  "cl1274_118_priority\\CLAIMS_DRAFT_CL1274_DENSE_BASELINE_118.txt",
  "f08e5dd0afa985bbe37f2fdfd6ce8398b9e6c7d6370fefb0a7d64343cb5cc9fd"
 ],
 "3730": [
  "cl275_noise_controls_v0_2\\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
  "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79"
 ],
 "3732": [
  "cl1195_approval_118_dense_subset_01m_by_sha\\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md",
  "5524d2a1b3c0e1e9d2f22e125576059f476717dc18c7c6e251b175bdad31db22"
 ],
 "3733": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_subset118\\scripts\\baseline_main118_118_subset_02.sh",
  "0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf"
 ],
 "3734": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1315_dense\\STATUS_CL1315_DENSE.md",
  "9faec031098d61aa7a16386d3c9d936d4b53b5bcb10dbbfc04f11489e9d339f5"
 ],
 "3735": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/pending_owner_28k.json",
  "1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"
 ],
 "3736": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ndp_reuse_28k/HANDOFF_NDP_REUSE_28K.md",
  "f7d65f0cab1d801d293ab83fa3912d384159446e7751672159ed542d01e409dd"
 ],
 "3737": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ndp_reuse_28k/CLAIMS_HANDOFF_NDP_REUSE_28K.txt",
  "520d2ec460ca53effc566d50d4dc0281d5be3a4b9fa470d02cc626d5533a8ce7"
 ],
 "3738": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ndp_reuse_28k\\ndp_keys.py",
  "f2533e9d54a89421e38906faecb307e862d7e83a74786fa0cb1cf8819a73016e"
 ],
 "3739": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_ndp_reuse_28k\\records\\keys.txt",
  "c75ec1cfaf8538ede921d22f51029e7bc9ceba3044c7ef8577ecb3ae9e6f0014"
 ],
 "3740": [
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/HANDOFF_NM_FORMAT_28K.md",
  "300645799bde9ccba7374c8df7978cf00b5b1588d59d19491b91d892295ffb8f"
 ],
 "3741": [
  "cl1332_mtr_nuplan_118/aux_nm_28k_format/CLAIMS_HANDOFF_NM_FORMAT_28K.txt",
  "48e8ac429095abd4fc1d65146aa238b3edff6f78cff2d794263e772748dc3438"
 ],
 "3742": [
  "cl1332_mtr_nuplan_118\\aux_nm_28k_format\\records\\trace_format.txt",
  "1917a9a7b1982efe4e1f410b9bd9cc54f60b80e243ef3fb28db9f92f66a5a080"
 ],
 "3743": [
  "cl1332_mtr_nuplan_118\\aux_nm_28k_format\\records\\keys_format.txt",
  "981c14cb85ec85ca25541a142217889f18bfcb00e1af4c6e381fb877858748b1"
 ],
 "3744": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_sources_28k.json",
  "87d6a4b867aeaa01e8b95494865a2c4aafd78388eb34612cb6ee293c9287b374"
 ],
 "3745": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/all_returns_28k.json",
  "162aba63e6a581613357749e91a356fb5fd40dfc533262afdeb459995672af76"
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

for j in [3662,3674,3705,3707,3719,3725,3727,3736,3740]:pair(j)
import collections
check('28K initial checks',v[3684].strip().endswith("ACCEPTED_CHECK 46"),True)
check('rejected first paper',v[3723].strip().endswith("RESULT: REFUSE"),True)
check('original issues',[int(x) for x in re.findall(r'(?m)^line (\d+): expectation without claim tag:',v[3723])],[22,32])
earlier=v[3722].splitlines()
later=v[3725].splitlines()
check('first unchanged digest',v[3723].splitlines()[1],'draft sha256 after fill: '+pins['3722'][1])
check('same line count',len(earlier),len(later))
check('changed lines only',[i+1 for i,(x,y) in enumerate(zip(earlier,later)) if x!=y],[4,22,32])
for c in json.loads(v[3724])['changes']:
    j=c['line']-1
    check('citation only',[earlier[j],later[j]],[c['was'],c['now']])
    clean=lambda x:re.sub(r'\s+',' ',re.sub(r'\[C\d+\]','',x))
    check('same words',clean(later[j]),clean(earlier[j]))
rows=json.loads(v[3682])
check('ID order as original in two sets',re.findall(r'(?m)^\| \*\*([A-Z]\d+)\*\*',v[3725]),[r['id'] for tag in ('追证','可拆分') for r in rows if r['tag']==tag])
check('K binding 1',all(pins[str(j)][1] in v[3662] for j in [3713,3714,3715,3734]),True)
for n,total in [(3713,16),(3714,32),(3715,20)]:
    obs=[]
    for line in v[n].splitlines():
        if not line: continue
        key,values=line.split(' observed=',1)
        val,want=values.split(' expected=')
        if val!=want:raise ValueError((n,key))
        if key!='exit' and not key.startswith(('C','post ')): obs.append(key)
    check('dense '+str(n),len(obs),total)
    check('dense first exit','exit observed=0 expected=0' in v[n],True)
check('CL1195 CL1274 same exact writer',all(pins['3733'][1] in v[j] for j in [3727,3732]),True)
check('candidate not receipt','待审，尚未写入' in v[3727].splitlines()[7],True)
check('separate statement of exit','both lanes exiting zero and all three rereads' in v[3734].splitlines()[6],True)
check('single call program',pins['3716'][1] in v[3717],True)
check('positive and refusal',[sum(l.startswith(x) for l in v[3717].splitlines()) for x in ('PASS ','REJECT ')],[8,8])
for line in v[3717].splitlines():
    if line.startswith(('PASS ','REJECT ')):
        key,z=line.split(' observed ',1)
        a,b=z.split(' expected ',1)
        check(key,a,b)
check('N10 original five controls',pins['3676'][1] in v[3677] and v[3677].strip().endswith('PASS K1-K5. Synthetic new adapter only. No production, permission, access or scientific verdict.'),True)
check('N10 N2 references',all(s in v[3730] for s in ('wrap_cl168.py','CL152','T1_B1')),True)
check('one 6-topic request',re.findall(r'(?m)^(\d)／6',json.loads(v[3735])['questions']),list('123456'))

check('NDP projection',v[3739].strip().endswith('FINISHED new projection observations 36') and pins['3738'][1] in v[3736],True)
check('NDP cases',[int(k) for k in re.findall(r'(?m)^(\d+) ',v[3739])],list(range(1,37)))
check('format trace', 'Source count 14 direct ordinary PC files.' in v[3742] and 'No consumer schema assumed.' in v[3743],True)
check('same 118 program',all(pins[str(i)][1] in v[3740] for i in (3742,3743,3674,3675)),True)
q=json.loads(v[3721])
check('A21 role',q.pop('a21_return')['turn'],json.loads(v[3696])['ndpass']['result']['turnId'])
all_jobs={**json.loads(v[3604])['initial'],**json.loads(v[3681]),**json.loads(v[3696]),**q,**json.loads(v[3744])}
returns=json.loads(v[3745])
who={k:(v['result']['threadId'],v['result']['turnId']) for k,v in all_jobs.items()}
check('actual dispatch messages / distinct turns / distinct threads',[len(who),len(set(who.values())),len(set(x[0] for x in who.values()))],[22,16,13])
check('claimed returns coverage',sorted((x['threadId'],x['turnId']) for x in returns.values()),sorted(set(who.values())))
for k,m in all_jobs.items():
    i=3705 if k=='npreuse' else 3719 if k in ['nmformat','regN10'] else 3692 if k in ['ndpass','nmpass'] else 3633 if k in ['abk','ndk2'] else 3605 if k in ['reviewk','ark','revision11'] else 3601
    check('order '+k,all(s in m['prompt'] for s in [pins[str(i)][1],pins[str(i+1)][1],'**D 检索范围。**']),True)
for k,m in returns.items():
    check('returned '+k, (m['status'],m['completedAt']>=m['startedAt'],m['sent']['turnId']==m['turnId']),('completed',True,True))
check('N10 owner return 1 + 2',all(pins[str(i)][1] in returns['nmk']['admin'] for i in (3740,3741)),True)
check('NDP field bridge',pins['3736'][1] in returns['npreuse']['admin'],True)
check('one-pass file',pins['3707'][1] in returns['ndpass']['admin'],True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
