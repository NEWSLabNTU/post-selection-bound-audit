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
    "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "734": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28f.json",
    "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
  ],
  "735": [
    "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
    "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
  ],
  "736": [
    "cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
    "7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"
  ],
  "737": [
    "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
    "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
  ],
  "738": [
    "cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
    "ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"
  ],
  "740": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
    "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
  ],
  "741": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
    "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
  ],
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "772": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
    "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
  ],
  "773": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
    "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
  ],
  "806": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_MORE_28F.md",
    "9bf5ba4a184e858e8ea5b6dd36ece8d45839a1e43d5a032aa2a39318baf19a5b"
  ],
  "807": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_MORE_28F.txt",
    "3329250f2286a86efc96cdbda8e7ef4615877ffad28c2a9c0961f90d8356e2d7"
  ],
  "823": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_TABLE2_AND_QUEUE_28F.md",
    "e0bc37dc0107e0b5e07de62c2f7b664dee68b505ff3c24cb6eaf7f96e026411b"
  ],
  "824": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_TABLE2_AND_QUEUE_28F.txt",
    "c6e4ca7f10360a6f1b5d7ed6379ee410565c1658fc3c3b4b3779a648ab7b0c2a"
  ],
  "830": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28g.json",
    "31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324"
  ],
  "831": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
    "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
  ],
  "832": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
    "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
  ],
  "833": [
    "cl1329_keyan11\\deep_1225\\deep_02.py",
    "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
  ],
  "834": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/ab_scope_28g.json",
    "606ac1f7f143caaf30d6d4dd58cb0573af4854871d35bc1aec6018121c66aed6"
  ],
  "835": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF_SCORED_SCHEMA_28G.md",
    "e19a6a91aec147b7bbb70c1d83e1253b03ce40ca39fd1ef9762b1dc19ccefde1"
  ],
  "836": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF_SCORED_SCHEMA_28G.txt",
    "348971bcc54d14aff2722993c34db1d3d503df0c8615b1e2e1028f747aa4f8ea"
  ],
  "837": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_MENU_KEYS_28G.md",
    "377d944fec5d0a4e4b5b87c0bbfb64263baf6b657aa89ee9b964eb1fd0824ece"
  ],
  "838": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AB_MENU_KEYS_28G.txt",
    "ee3fad0c1082cf9df0e4fd2cf50bc4a3cf5f99a14d142d29c323013196c2d920"
  ],
  "839": [
    "cl_mainline_coord_resume_20261226\\takeover\\BRIDGE_AB_OLD_SUPPORT_28G.md",
    "3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86"
  ],
  "840": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt",
    "c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474"
  ],
  "841": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/routing_28g.json",
    "0dbb2b0fdf2962483795fd04dc9c465afdcc0e6dcc2608f03308231b6fa4086b"
  ],
  "1800": [
    "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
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


for i in (735,737,740,772,806,823,831,835,837,839):pair(i)
rec=json.loads(v[830])
a=json.loads(rec['answer']['content'][0]['text'].splitlines()[1])[0]
check('sender',rec['source'],json.loads(v[734])['source'])
check('recipient',rec['relay']['threadId'],v[13].split()[1])
check('user',rec['answer']['type'],'userMessage')
check('item',json.loads(a['questionItemId']),['request_user_input_async','call_d158da649cd54e62a036edda169b78a3',0])
check('verbatim original',all(a[k] in rec['relay']['prompt'] for k in ('question','answer')),True)
check('AB excerpt',json.loads(v[834])['userMessage'],rec['answer']['id'])
from datetime import datetime,timezone,timedelta
for k,i in [('ab',837),('nd',831),('wf',835)]:
    obj=json.loads(v[841])[k]
    check(k+' recipient',obj['threadId'] in [r[0] for r in rec['prior_status']],True)
    check(k+' receipt',obj['order'],pins[str(i)][1])
    print(k,datetime.fromtimestamp(obj['start'],timezone(timedelta(hours=8))).isoformat(),obj['turnId'])
def pinline(k,n,token):
    check((k,n,token),token in v[k].splitlines()[n-1],True)
for n,s in [(882,'np.logical_and.reduce'),(1035,'other = own & ~common'),(1040,'terciles('),
    (1149,"ab.a['repl'] > 0"),(1150,'ab_own & ~common'),(1154,'np.array_equal(ab_other, ab_own & (lay3 == k))'),
    (728,'(x > c1)'),(1161,'D.draw_means'),(1205,'ratio_to_H')]:pinline(730,n,s)
check('loader pin',pins['833'][1] in v[730],True)
for k in [737,738]:
    z=[s for s in v[k].splitlines() if s.startswith('C167 ')]
    check('single cited row '+str(k),len(z),1)
    check('ter0 equals other '+str(k),bool(re.search(r'ter0=\d+ both=\d+ same_set=yes',z[0])),True)
    if k==738:check('source observed',z[0].endswith('MATCH'),True)
for i,cols in enumerate([('校准增益 B','额外前向次数','S 动作率'),('m=1','m=3','m=7','m=15','随机一个替换的均值','随机一个为正的比例'),('W4 (N6)','W2','W1 (S)')]):
    check('B E H printed fields '+str(i),any(line.startswith('| 格') and all(c in line for c in cols) for line in v[735].splitlines()),True)
check('new denominator','where=v[:,0:1]>0' in v[759] and "BASE=('E','H'" in v[759],True)
check('post',sha(script.read_bytes()),sys.argv[1])
