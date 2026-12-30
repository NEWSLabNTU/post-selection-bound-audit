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
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "3015": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_B3_STATIC_28H.md",
    "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
  ],
  "3016": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_B3_STATIC_28H.txt",
    "b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef"
  ],
  "3018": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\check_seven_sources_28h.txt",
    "eac2b4b502de3d1cb1b5792e4ee4e089191f8faf41dacf36a3995d026db13d3c"
  ],
  "3030": [
    "cl1329_keyan11\\aux_b3_map_28h\\HANDOFF_B3_STATIC_H.md",
    "ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f"
  ],
  "3031": [
    "cl1329_keyan11\\aux_b3_map_28h\\CLAIMS_HANDOFF_B3_STATIC_H.txt",
    "26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f"
  ],
  "3032": [
    "cl1329_keyan11\\aux_b3_map_28h\\records\\zero_b3.txt",
    "8169d001709540af7376c24b1184eefac39d3b4925837d51517c8d11adf3f0b3"
  ],
  "3033": [
    "cl1329_keyan11\\aux_b3_map_28h\\records\\map_b3.txt",
    "0edd3ce045c53545d63db3ef7d606d2da224b094945fab6a25c827a6f25db50d"
  ],
  "3034": [
    "cl1329_keyan11\\aux_b3_map_28h\\records\\definitions_b3.txt",
    "a8d1db0df38873240bfdee08fd9498e457354601ad7ade0fb11daf2de40774c7"
  ],
  "3035": [
    "cl1329_keyan11\\aux_b3_map_28h\\records\\audit_b3.txt",
    "794ae2201ba427b7f0d693f2781c1c5f591fd290c25de6a958326722811a045b"
  ],
  "3036": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/last_role_b3_28h.json",
    "9729f120bde9d06b7dcbd6601809f62a7a8727d6099b1119d719dcdae7415082"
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


pair(3015);pair(3030)
ack=json.loads(v[3036])
check('same thread',ack['thread'],ack['dispatch']['threadId'])
check('same turn',ack['turn'],ack['dispatch']['turnId'])
check('ack','已接' in ack['ack']['text'],True)
check('complete',ack['status'],'completed')
check('receipt pair from owner',all(pins[str(i)][1] in ack['delivery']['text'] for i in [3030,3031]),True)
check('seven',re.findall(r'^\|(A\d\d) ',v[3030],re.M),['A09','A10','A11','A24','A25','A26','A27'])
for i in (3032,3033,3034,3035):check(str(i)+' return',v[i].strip().splitlines()[-1],'exit observed 0 expected 0')
t=ast.parse(v[730])
L=v[730].splitlines()
for row,branch,model,token in ((1007,1005,'DenseTNT',"p[k + '-H']"),(1202,1200,'DenseTNT','I4_MINUSH'),(1038,1034,'AutoBot','ab_'),(1241,1238,'AutoBot','I4_ABSPLIT'),(1233,1232,'AutoBot','corr=strong')):
    ctx=[a for a in ast.walk(t) if isinstance(a,ast.If) and a.lineno==branch and a.body[0].lineno<=row<=a.body[-1].end_lineno]
    check('branch L'+str(branch),[ast.unparse(a.test) for a in ctx],["m == "+repr(model)])
    check('source L'+str(row),token in L[row-1],True)
a={n.targets[0].id:ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('PARAM_ARMS','TEN','MODELS')}
check('parameter arms excluded from TEN',sorted(set(a['PARAM_ARMS'])-set(a['TEN'])),['Sdonor|F0','S|F0'])
check('old common size',len(a['MODELS']),4)
check('old common all', 'for m in MODELS' in L[881],True)
check('tercile ties',('x > c1' in L[727] and 'x > c2' in L[727]), True)
check('post',sha(script.read_bytes()),sys.argv[1])
