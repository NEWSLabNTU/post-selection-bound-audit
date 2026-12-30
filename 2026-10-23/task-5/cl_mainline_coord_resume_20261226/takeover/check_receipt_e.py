from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"570":["cl_mainline_range_table_20261224\\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md","1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"],"585":["cl1329_keyan11\\range_a04_28d\\method28d.txt","dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e"],"625":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_28d.json","e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8"],"628":["cl_mainline_coord_resume_20261226\\takeover\\records/distance_question_reply_28d.json","a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799"],"660":["cl_mainline_coord_resume_20261226\\takeover\\records/completion_distance_28d.json","df1066a25fc91df67c41f4794465f7f1fd58578fe6db351493475cc03c908900"],"681":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md","bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"],"682":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt","74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"],"683":["cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md","23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358"],"686":["cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_RESUME_PC_WRITER_28E.md","5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b"],"687":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt","5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54"],"690":["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],"691":["cl1329_keyan11\\range_a04_28e\\cases_e.py","593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629"],"692":["cl1329_keyan11\\range_a04_28e\\verify_e.py","7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d"],"693":["cl1329_keyan11\\range_a04_28e\\gate_e.py","43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"],"694":["cl1329_keyan11\\range_a04_28e\\records\\writer_change_e.txt","f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb"],"695":["cl1329_keyan11\\range_a04_28e\\PLAN_A04_COUNTS_28E.md","e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea"],"696":["cl1329_keyan11\\range_a04_28e\\CLAIMS_PLAN_A04_COUNTS_28E.txt","7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb"],"697":["cl1329_keyan11\\range_a04_28e\\run_e.py","58abba93a28f12fc33166cb3dacf97e19908bbd50bbee7a63ee8677b02687f9a"],"698":["cl1329_keyan11\\range_a04_28e\\records\\run_e.txt","11dbaba0f340a20f6a538d42ef4dd68630556b80592505fe336ba0ab5c781a49"],"699":["cl_mainline_coord_resume_20261226\\takeover\\records/steps_28e.json","4e68745616484b318bfd5920829056068897a74eda97830e4d670b96a812c666"],"702":["cl1329_keyan11\\range_a04_28e\\CONDITIONAL_REGISTER_28E.md","2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"],"703":["cl1329_keyan11\\range_a04_28e\\CLAIMS_CONDITIONAL_REGISTER_28E.txt","3317776fca300010a95ddb9c623a09b99d5007520d05a6647d2f2eac87c858dd"],"704":["cl1329_keyan11\\range_a04_28e\\HANDOFF_COUNTS_28E.md","2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"],"705":["cl1329_keyan11\\range_a04_28e\\CLAIMS_HANDOFF_COUNTS_28E.txt","ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"],"706":["cl1329_keyan11\\range_a04_28e\\records\\audit_e.txt","31063a6e7864edcfd5c66a1eb32e522ce992199f3ef84eebe5f2db4a3fcf8ac1"],"707":["cl_mainline_coord_resume_20261226\\takeover\\records/received_28e.json","abb59dccf637e35321fb59c0d13ef8e43583dc6f4e15b8841c3f58734b679262"],"710":["cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r6.html","21bb498cabdcbab2879bcd206fb46799623d30378ba6a9f52229531bc37bbe37"],"712":["cl_mainline_coord_resume_20261226\\takeover\\records\\check_board_aux28_r6.txt","2c53ce195d4585f22f07f633bf0bd4eb3f467e7328b1e22641aace63e9fd04d3"],"724":["cl_mainline_coord_resume_20261226\\takeover\\records\\check_synthetic_e_e1.txt","99f72dee07b4802c3ef31b8bd1371cb1af4c1df6b93e4a45af41dabae6d5db5a"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for i in (681,686,695,702,704):pair(i)
record=json.loads(v[707])
check('delivered',(record['turnId'],record['status']),(json.loads(v[699])['info']['turnId'],'completed'))
from datetime import datetime,timezone,timedelta
print('completion',datetime.fromtimestamp(record['end'],timezone(timedelta(hours=8))).isoformat())
for i in (702,704,705):check('owner receipt '+str(i),pins[str(i)][1] in record['messages'][-1]['text'],True)
claims=[s.split(' | ') for s in v[704].splitlines() if ' | sha | ' in s]
check('handoff claims',len(claims),41)
check('claims unique',len({s[0] for s in claims}),41)
for label,kind,f,digest in claims:
    check(label+' relative',f.startswith('T5\\') and '..' not in f,True)
    check(label+' '+Path(f).name,sha(Path(f[3:]).read_bytes()),digest)
    check(label+' receipt',digest in v[705],True)
check('rule names',all(t in v[702] for t in ('F0-29','同格、同世界、同窗','三颗共享','不逐颗另造','其余七层','不能平均逐窗比或逐颗比','1−Mp/M0','M0 非正','甲非正','E[J−V]','E[F−V]','MTR 独立','仅限各格另批')),True)
ctx=sorted((s.split()[-1],s.split()[1]) for s in v[706].splitlines() if s.startswith('背景 C'))
check('context lowest',ctx[0],(pins['570'][1],'C570'))
print('context C570',*[s for s in v[570].splitlines() if '周边对象数' in s][:1])
print('incidental prior records (C585,625,628,660,683)',min((pins[str(i)][1],i) for i in (585,625,628,660,683)))
check('historical scope', '不能证明首读矩阵的宽度和列序' in v[683],True)
check('receipt boundaries','没有为此打开实物' in v[704] and '未运行乙' in v[704],True)
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS admin binding and cross-check only')
