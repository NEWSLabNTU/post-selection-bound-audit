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
  "1944": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/received_roles28h.json",
    "adf3bd2d179ae98895b2380dce7d0f6d9cb21f6dd7d26aa9d81fd5c840ad1303"
  ],
  "1957": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_WF_REUSE_CHECK_28H.md",
    "939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18"
  ],
  "1958": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt",
    "14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a"
  ],
  "2000": [
    "cl1328_wf_origin\\aux_W05_28h\\HANDOFF_W05_28H.md",
    "1030b60a7e49afbce8d65cc49fc31adc489746085c485212942cdfe7a25b3e2d"
  ],
  "2001": [
    "cl1328_wf_origin\\aux_W05_28h\\CLAIMS_HANDOFF_W05_28H.txt",
    "39160c24789138b1ba96a56599c6cfc052d3e2e0217f70ab719e79813257fe42"
  ],
  "2100": [
    "cl1329_keyan11\\range_a04_28h\\HANDOFF_ROUTE_H.md",
    "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
  ],
  "2101": [
    "cl1329_keyan11\\range_a04_28h\\CLAIMS_HANDOFF_ROUTE_H.txt",
    "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
  ],
  "2102": [
    "cl1329_keyan11\\range_a04_28h\\route_h.py",
    "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
  ],
  "2200": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\HANDOFF_NW_A04_28H.md",
    "32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837"
  ],
  "2201": [
    "cl1331_wf_nuplan_142\\range_a04_28h\\CLAIMS_HANDOFF_NW_A04_28H.txt",
    "3518990535b7b69e121418a6ffb3cfb5d52423b3870755370628ac6c3b136a1b"
  ],
  "2300": [
    "cl1328_wf_origin\\range_a04_28h\\HANDOFF_A04_WF_WOMD_28H.md",
    "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
  ],
  "2301": [
    "cl1328_wf_origin\\range_a04_28h\\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
    "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
  ],
  "2400": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\HANDOFF_W10_PORT_28H.md",
    "0a26731a18b69ba1b540d4f02200587323366dd3c012e42bf5675e84c641af4c"
  ],
  "2401": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_W10_28h\\CLAIMS_HANDOFF_W10_PORT_28H.txt",
    "a1a66254a10620f65ddd7bad2ea10a144675fa32c30d2f61b25a73a735568bd3"
  ],
  "2500": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\HANDOFF_NM_A04_28H.md",
    "657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f"
  ],
  "2501": [
    "cl1332_mtr_nuplan_118\\range_a04_28h\\CLAIMS_HANDOFF_NM_A04_28H.txt",
    "f192fd39d606b3aadb1eb6fe98d47084a9f6e61fa8b51bbe42cc7c06dc54f630"
  ],
  "2600": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\HANDOFF_DENSE_PORT_28H.md",
    "ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a"
  ],
  "2601": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\CLAIMS_HANDOFF_DENSE_PORT_28H.txt",
    "58a6e21a5dc4816bf19663c90dcf3d1030de793d67910b95c647ff0eeed1eefd"
  ],
  "2700": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
    "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
  ],
  "2701": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
    "5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"
  ],
  "2900": [
    "cl1329_keyan11\\range_a04_28h_wf\\HANDOFF_WF_ROUTE.md",
    "6da0cfc5a4aaa7de41fd824e668c93d709b66f849642024392124b483927b6ea"
  ],
  "2901": [
    "cl1329_keyan11\\range_a04_28h_wf\\CLAIMS_HANDOFF_WF_ROUTE.txt",
    "91daba92e4fe779cdcd7ab4c7cfe89beb9e9d49a604f417e101b4846f81dd3ab"
  ],
  "2902": [
    "cl1329_keyan11\\range_a04_28h_wf\\wf_route.py",
    "bd6984a4bfd0243e8d30032fd291c91f36fd2fd6f8004287946a9ea5532ee15d"
  ],
  "2903": [
    "cl1329_keyan11\\range_a04_28h_wf\\verify_wh.py",
    "b06d6f4861199aa572fb00fdbd68c1bb8b09a08065523ab3c4bb0484929148b1"
  ],
  "2904": [
    "cl1329_keyan11\\range_a04_28h_wf\\PLAN_WF_ROUTE.md",
    "7ff1eb8d25e6f4dac6fa6716c2ad4ff43efa1d0bb0692a245479000a8c91cab4"
  ],
  "2905": [
    "cl1329_keyan11\\range_a04_28h_wf\\CLAIMS_PLAN_WF_ROUTE.txt",
    "f20f3efa70820831c67cef34c63e296157de56ed499dd2b3009e00eaf4aadf80"
  ],
  "2906": [
    "cl1329_keyan11\\range_a04_28h_wf\\run_wh.py",
    "cd70edb2774cbd580c806dd9cd691ccd6dcc04cf3616d4c96a4153237c31fde2"
  ],
  "2907": [
    "cl1329_keyan11\\range_a04_28h_wf\\records\\run_wh.txt",
    "4cf95427e78dbe19a2de78fd8cc3ffabf53b2ed19639cff5042229b3e5049aa2"
  ],
  "2908": [
    "cl1329_keyan11\\range_a04_28h_wf\\records\\audit_wh.txt",
    "24504b297042c0cd1671a4170a458cb8bed437f2a89bb10aeb6df6e2b65f978f"
  ],
  "2909": [
    "cl1329_keyan11\\range_a04_28h_wf\\records\\excerpt_wh_first.txt",
    "f080dee1ca118012d4b47b8738f85073a5eb961bfdc7ce9f1ebed2b5d009e236"
  ],
  "2910": [
    "cl1329_keyan11\\range_a04_28h_wf\\records\\excerpt_wh_reason.diff",
    "9f20189d9cf78b1b911bf3c9b49debf45ccc283d718d9375121200d7b1accc48"
  ],
  "2911": [
    "cl1329_keyan11\\range_a04_28h_wf\\records\\excerpt_wh_control.txt",
    "f844285f885d0baafdc5eee98f8fdd4783b81a48145892e9640e092153126be8"
  ],
  "2912": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/closed_roles28h.json",
    "f7d940ba03c910dc6cf0ad4b6016c7172e761605afeb52629e97b1b4f40c6d14"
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


opening=json.loads(v[1944])
ending=json.loads(v[2912])
check('first wave',sorted(opening),['dt','mt','nd','nm','nw','wf'])
check('all groups',sorted(ending),['dt','mt','nd','ndWf','nm','nw','wf'])
delivery=[]
for k,case in ending.items():
    check(k+' complete',case['status'],'completed')
    check(k+' final',case['phase'],'final_answer')
    check(k+' binding',case['threadId'],opening['nd' if k=='ndWf' else k]['threadId'])
    if k=='ndWf':
        check('additional turn',case['start']>=ending['nd']['end'] and case['turnId']!=ending['nd']['turnId'],True)
    else:check(k+' turn',case['turnId'],opening[k]['turnId'])
    for row in case['receipts']:
        n=row['id'];delivery.append(n)
        pair(n)
        check(k+' delivery '+str(n),[row['digest'],row['claims']],[pins[str(n)][1],pins[str(n+1)][1]])
check('one per accepted report',sorted(delivery),list(range(2000,2800,100))+[2900])
pair(1957);pair(2904)
r=v[2907].splitlines()
for i in (2102,2902,2903,2904,2905):
    file,digest=pins[str(i)]
    check('locked before and after '+str(i),r.count(f'{Path(file).name} observed {digest} expected {digest}'),2)
cases=[s for s in r if s.startswith('individual route ')]
check('six rows and four states',len(cases),24)
for axis in ('le14','15-31','gt31','32-44','45-64','65+'):
    for state in ('all','eligible','no','unknown'):
        key=axis+'.'+state
        expected=(('count.'+key,'A32','models.Wayformer.'+key),)
        check('WF vector '+key,cases.count(f'individual route count.{key} observed {expected!r} expected {expected!r}'),1)
check('route end',r[82],'RESULT: PASS')
for s in r[38:82]:
    a,b=s.split(' observed ',1)[1].split(' expected ',1)
    check(s.split(' observed ',1)[0],a,b)
check("case exit",r.count("case exit observed 0 expected 0"),1)
check("outer exit",r[-1],"exit observed 0 expected 0")
check("scan exit",v[2908].splitlines()[-1],"exit observed 0 expected 0")
check('post',sha(script.read_bytes()),sys.argv[1])
