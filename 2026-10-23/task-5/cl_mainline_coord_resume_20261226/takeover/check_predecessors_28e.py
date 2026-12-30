from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"181":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],"183":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],"185":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],"187":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],"574":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md","d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"],"575":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt","5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"],"585":["cl1329_keyan11\\range_a04_28d\\method28d.txt","dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e"],"614":["cl1329_keyan11\\range_a04_28d\\HANDOFF_A04_28D.md","66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"],"615":["cl1329_keyan11\\range_a04_28d\\CLAIMS_HANDOFF_A04_28D.txt","42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"],"616":["cl1329_keyan11\\range_a04_28d\\CONDITIONAL_REGISTER_28D.md","2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819"],"617":["cl1329_keyan11\\range_a04_28d\\CLAIMS_CONDITIONAL_REGISTER_28D.txt","b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb"],"625":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_28d.json","e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8"],"650":["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],"651":["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],"658":["cl1329_keyan11\\range_a04_28d_distance\\HANDOFF_A04_DISTANCE_28D_01.md","ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"],"659":["cl1329_keyan11\\range_a04_28d_distance\\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt","3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"],"660":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_distance_28d.json","df1066a25fc91df67c41f4794465f7f1fd58578fe6db351493475cc03c908900"],"675":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md","4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"],"676":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt","d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"],"680":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_28e.json","ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12"],"681":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],"682":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],"683":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md","23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"],"684":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt","39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285"],"685":["cl_mainline_coord_resume_20261226\\takeover\\records/pc_writer_stop_28e.json","44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391"],"686":["cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_RESUME_PC_WRITER_28E.md","5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b"],"687":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt","5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in (574,614,616,658,675,681,683,686):pair(i)
d=json.loads(v[680])
u=d['owner']['items'][0]
check('origin',(d['owner']['source'],u['id']),('01a2920b-47dc-7981-b42b-9c08a501e3d5','01a2bb06-706b-7860-9b3a-54869cdbf254'))
r=json.loads(u['content'][0]['text'].splitlines()[1])
check('call',[json.loads(x['questionItemId'])[1:] for x in r],[['call_33d70f8320224a8b80b1ddb113738036',i] for i in (0,1)])
check('answers',[x['answer'] for x in r],['同意加交叉计数及细分并代转','同意，按此代转'])
for x in r:
    for k in ('question','answer'):check(k,x[k] in d['owner']['items'][1]['prompt'],True)
previous=json.loads(v[625])
check('six',sorted(previous),sorted(['nd','nm','mt','wf','nw','d']))
previous['nd']=json.loads(v[660])
for k,old in previous.items():
    check('last '+k,d['active'][k][:2],[old['turnId'],'completed'])
stop=json.loads(v[685])
check('first receipt',json.loads(stop['assigned']['result'])['turnId'],stop['reply']['turnId'])
check('local issue','SyntaxError: missing ) after argument list' in stop['shell']['ops'][0]['command'],True)
cmd=stop['shell']['ops'][0]
check('PS failure',(cmd['exitCode'],cmd['output']['truncated'],'ParserError' in cmd['output']['text']),(1,False,True))
for i in (681,682,680):
    check('first order C'+str(i),pins[str(i)][1] in stop['assigned']['prompt'],True)
for i,n,key in [(651,13,'bisect_right((.5,5.),s)'),(651,28,'speed_bins_n'),(651,75,'<=31'),(651,77,'r[1]==0'),(185,90,'四种'),(187,47,'最低三个速度层'),(187,56,'F0'),(181,70,'同一个权重'),(616,23,'分别汇总'),(616,24,'E[J−V]'),(616,25,'E[F−V]'),(683,55,'F0-29'),(683,61,'F0-29'),(683,65,'列序')]:
    check('C%d:%d %s'%(i,n,key),key in v[i].splitlines()[n-1],True)
check('post',sha(script.read_bytes()),sys.argv[1])
