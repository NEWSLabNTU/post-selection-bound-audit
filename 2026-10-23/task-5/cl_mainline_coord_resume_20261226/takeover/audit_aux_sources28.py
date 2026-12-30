from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"61":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\PENDING_J01.sh","b20d5c19212efd829848833de90dfac772c51b45fdc2743b42dca890d1539c80"],"91":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_J01_owner_candidate_am28.txt","b2234fb09474f83edce118a6b22db70c080dd77b7f8ed6b899b6ccf9420f8b2f"],"102":["cl_mainline_coord_resume_20261226\\takeover\\WF241_SUMMARY_PC_PRIVATE_AUDIT_AM28.md","768e645d943c48e99599b0847fdd1c2a71270770bb28b60800f8e7faf4a2192f"],"108":["cl_mainline_coord_resume_20261226\\takeover\\RUN_J01_118_OWNER_N14_AM28_r5.md","9b83f34c3984a776f808404dbe13fd303bedb9ef129ade11d0cd2944c428df4a"],"109":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RUN_J01_118_OWNER_N14_AM28_r5.txt","674de0cb55a45c60a7debef837c4be29f65584f2f2140f291680cdd49d38ab5d"],"115":["cl_mainline_q6_seed_review_20261220\\REVIEW_r2.md","d262f99e7c6405d8b1a03294e5fc547f9f8de8869b38e7de09f9e1d18d9bda00"],"117":["cl_mainline_coord_resume_20261226\\takeover\\DENSE241_PRIVATE_B_ONCE_AM28.md","19326d55d008585111c6226981d1309f07ec2436b79f59d32cc2a833d9c15a1f"],"118":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE241_PRIVATE_B_ONCE_AM28.txt","fd2b4ce29b5de47e12d8e46de5f986372b7d34d18bc3c54498a624c5bbe1dc1a"],"144":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_J01.txt","c4d7e406f79ff19fc2734bf4d8f175489256fdcaa274e37d27262f8e37433768"],"145":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\records\\receive_J01.txt","9b059afee2da27e4d0ceaaf45a91edd3cbe0ae110a090fb14d7e9e3e005c5392"],"153":["cl1330_keyan10\\records\\q6_receipt_closed.txt","26cbbd50d50e8c97540a779449992bbd831005719ee162a1c479d56deb2f9901"],"161":["cl1328_wf_origin\\custody_pc40\\HANDOFF_WF241_PC40_AM28.md","1ce2016dee7ffc25bf6fbffe4f8d33732ebaf7d9782a2c32a4ff4935cca6728a"],"162":["cl1328_wf_origin\\custody_pc40\\CLAIMS_HANDOFF_WF241_PC40_AM28.txt","3be127dcddfcfb604ea759dbfcf4d4e081091ee759417d3730d0940965f53e82"],"163":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\records\\HANDOFF_ISSUE_J01_R5.md","56ea3405f58afa6a6bb70eb7dccd791bdcea30e73fc6cc2054207961193135b1"],"164":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_j01_owner_pc28\\records\\CLAIMS_HANDOFF_ISSUE_J01_R5.txt","c31f629dcf152b2130ed75f31bbb0968c0a5721190178ef078df3afb84e746f4"],"165":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_WF241_CUSTODY_PC41_AM28.md","c19e2d8614b68016a928aa4b2251f9d2c016cba8671f71370c19320b96694945"],"166":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_WF241_CUSTODY_PC41_AM28.txt","5efa8b75885b2b1495d26bc5b6f2bf34ae53a0f37503d671d98cdd2c7d0b79c2"],"173":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md","1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba"],"174":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt","511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c"],"175":["cl_mainline_coord_resume_20261226\\takeover\\records/dense_am28_final.json","893ea78cb839b44adbe2ffe2a41f5ca735dce00ecc2ac62019f6292119f4a361"],"176":["cl131_post_seed2_tools\\phase_b\\ssh_log\\10200_10.4.42.241\\meta.json","fc0dee0acf505b69990f74ec5f8c0700b61b53decaa4a87d7164d5f498125691"],"181":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],"182":["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt","67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19"],"183":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],"184":["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt","e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60"],"188":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_r16_decisions_28.json","bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d"],"189":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],"190":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],"199":["cl_mainline_coord_resume_20261226\\takeover\\records/aux_dispatch28.json","404877b7dc681e0f051a0926c33cca331dbf1de1bf518cbe3e93016a6bf27376"],"2085":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\meta.json","0f445b37703c3b7bb00f1eddc18588206d9d5012154c13e294e843f82618c14f"],"2086":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\stdout.txt","edb312b79c5a672a93d54f183d8fc876ad4926d5ccd5b17219fa5d731cd075e7"],"2152":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\records\\receipt_check.txt","8c3d15465a97d7c903d9aec7e1e1ce63a6370ea77a307ae75ca9dbd863c3c7a8"],"2218":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_dense_status_vram_27.txt","c54c32472df2285926012d2c9d28a06695e965aeae731cb95c957f0da65bd3ab"]}
def read(k):
    p,h=pins[str(k)]
    b=Path(p).read_bytes()
    check("C"+str(k),sha(b),h)
    return b.decode("utf-8-sig").replace("\r\n","\n")
v={int(k):read(k) for k in pins}

for i in (108,117,161,163,165,173,181,183,189):
    b=v[i+1].strip().splitlines()
    check('PASS '+str(i),[b[1],b[-2],b[-1]],['draft sha256 after fill: '+pins[str(i)][1],'flags: 0','RESULT: PASS'])
for a,bs in [(109,[61,91]),(162,[102]),(164,[108,109,144,145]),(166,[161]),(184,[181]),(190,[181,182,183,184,188])]:
    for i in bs:check('binding '+str((a,i)),pins[str(i)][1] in v[a],True)
x=v[144].splitlines()
check('J01 script',x[2],'SCRIPT_SHA256 '+pins['61'][1])
check('J01 raw',x[13],'SSH_EXIT 0')
seg=[r.split(' ',1) for r in x[5:11]]
check('J01 frames',[s[0] for s in seg],['RESOURCES','PLAN','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
a,b,c,d,e,f=[json.loads(r) for _,r in seg]
check('scope',[i['stage'] for i in (b,c,d,e,f)],['J01']*5)
check('chronology',all(i['when']<=j['when'] for i,j in zip((a,b,c,d,e),(b,c,d,e,f))),True)
check('cpu',[a['gpu1_mib'],b['workers'],b['required'],b['owed']],[None,0,[0,2147483648,40000000000,500000000000],[0]*4])
check('available',all(i>=j for i,j in zip([0,a['host_B'],*a['free_B']],b['required'])),True)
check('end',[d['rc'],e['rc'],e['state'],f['rc']],[0,0,'checked',0])
check('N1 to N4',json.dumps(e['rules'],sort_keys=True),json.dumps({'N'+str(i):True for i in range(1,5)},sort_keys=True))
check('only this admission',v[145].strip().endswith('D01/B01/P01 retained. No release.'),True)
for k,n in [(176,10200),(2085,12751)]:
    m=json.loads(v[k])
    check('receipt',[m['n'],m['rc'],m['stderr_sha256']],[n,0,sha(b'')])
    if k==176:check('Q6 review C04',m['stdout_sha256'],[r for r in v[115].splitlines() if r.startswith('C04 | sha | ')][0].split(' | ')[3])
    else:check('WF stdout',m['stdout_sha256'],pins['2086'][1])
check('Q6 close C07',pins['153'][1] in v[115],True)
check('Q6 finished','complete.json' in v[153],True)
r=v[2086].strip().splitlines()
check('prior HOLD',[len(r),v[2152].strip().splitlines()[-1]],[40,'lines observed 40 expected 41'])
for seed in (20261006,20261007,20261008):
    names=['zero_gates','N1_a0','N1b_a0','N2_a0','N2_a1']+[z+'_a'+str(i) for i in (1,2,3) for z in ('N1','N1b')]
    idx=int(seed==20261006)
    check('WF '+str(seed),[j for j in r if j.startswith('WF '+str(seed)+' ')],['WF %s %s %s PRESENT'%(seed,i+idx,l) for i,l in enumerate(names)])
    check('zero',r.count('ZERO_ROWS %s %s PRESENT'%(seed,idx)),1)
check('custody only',v[2218].strip().endswith('RESULT: PASS'),True)
t=json.loads(v[175])
check('duty',[t['thread'],t['turn']],['01a2747b-aabd-7103-94aa-b78314d8e14e','01a2ba72-c93e-78b0-a7af-e55894fc0fc0'])
check('ACK at origin',re.findall(r'\| (0\d) \| 核符 \|',t['report']),['06','07','08'])
check('no issue',all(term in t['report'] for term in ('DENSE241_ACK28_01','本机与站端均退出 0','原额度已使用一次，无重发','仅限历史确认')),True)
o=json.loads(v[188])
check('owner',o['messages'][0]['id'],'01a2ba78-e79b-7d71-935f-8ac4aca17331')
check('signed', [s['answer'] for s in json.loads(o['messages'][0]['content'][0]['text'].splitlines()[1])],['同意签这两件，只定方法和读法','同意，签后代转并安排本机全合成演练'])
z=json.loads(v[199])
check('four roles',len({z[w]['threadId'] for w in ('AW','AN','AM','AD')}),4)
check('same role',[z['PC41']['threadId'],z['R16']['threadId']],[z['AW']['threadId'],z['AN']['threadId']])
check('post',sha(script.read_bytes()),sys.argv[1])
print('Administrative scope only. No station action.')
