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
  "1091": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PC_28H.md",
    "12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8"
  ],
  "1092": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PC_28H.txt",
    "186d65453aee160b752511c2b787a3ba45935c217cf03042b8292561d53b15f4"
  ],
  "1093": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  "1094": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  "1944": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/received_roles28h.json",
    "adf3bd2d179ae98895b2380dce7d0f6d9cb21f6dd7d26aa9d81fd5c840ad1303"
  ],
  "2000": [
    "cl1328_wf_origin\\aux_W05_28h\\HANDOFF_W05_28H.md",
    "1030b60a7e49afbce8d65cc49fc31adc489746085c485212942cdfe7a25b3e2d"
  ],
  "2001": [
    "cl1328_wf_origin\\aux_W05_28h\\CLAIMS_HANDOFF_W05_28H.txt",
    "39160c24789138b1ba96a56599c6cfc052d3e2e0217f70ab719e79813257fe42"
  ],
  "2014": [
    "cl1328_wf_origin\\aux_aw2_pc28\\aw2_keys.py",
    "d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"
  ],
  "2015": [
    "cl1328_wf_origin\\aux_w05_index28\\window_index.py",
    "e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"
  ],
  "2018": [
    "cl1328_wf_origin\\aux_W05_28h\\symbolic_w05.py",
    "7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e"
  ],
  "2019": [
    "cl1328_wf_origin\\aux_W05_28h\\accept28h.py",
    "18e4bdde874090e2369fd779262b729d159a441c1f580bbef84b40573dab5b92"
  ],
  "2020": [
    "cl1328_wf_origin\\aux_W05_28h\\PLAN_W05_28H.md",
    "994cb52167b8cd29da20efbdcc4afa332c5d4e42dbda4c4bb839e21dfb21dcc7"
  ],
  "2021": [
    "cl1328_wf_origin\\aux_W05_28h\\records\\accept28h.txt",
    "7f56f9b8c8cec95f27debb79c24d67ad3eba761a36284717627349d9742f3580"
  ],
  "2023": [
    "cl1328_wf_origin\\aux_W05_28h\\records\\outer.txt",
    "a5a031fecc7f4933a4d4a0454fdf9d376c613f025212cc88bee3d42a29f7fb50"
  ],
  "2025": [
    "cl1328_wf_origin\\aux_W05_28h\\records\\audit28h.txt",
    "c09374a89ae198bd22947e398d94ceaeacb2f2d4e4dd0a94f85028dec04e8c94"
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


for i in (1091,1093,2000):pair(i)
r=json.loads(v[1944])
check('roles',sorted(r),['dt','mt','nd','nm','nw','wf'])
for k,p in r.items():
    check(k+' initial response','已接' in p['items'][0]['text'],True)
    check(k+' orders',[x['dispatch'].split()[-1] for x in p['orders']],[pins[str(i)][1] for i in ([1091,1093] if k in ('wf','dt') else [1093])])
    for x in p['orders']:
        check(k+' task',x['handler'],dict(threadId=p['threadId'],turnId=p['turnId']))
lines=v[2021].splitlines()
check('exit',v[2023].splitlines()[0],'Codex W05 shell exit 0')
check('W05 output',v[2021].strip() in v[2023],True)
check('command scan',v[2025].strip().splitlines()[-1],'RESULT: PASS')
for i in (2014,2015,2018,2019,2020):
    check('linked '+str(i),pins[str(i)][1] in v[2000] and pins[str(i)][1] in v[2023],True)
check('output count',len(lines),53)
check('all pair reports',sum(s.endswith(' MATCH') for s in lines),52)
def reported(key):
    rows=[s for s in lines if s.startswith(key+' expected ')]
    check(key+' count',len(rows),1)
    return ast.literal_eval(rows[0].split(' observed ')[1].removesuffix(' MATCH'))
total=0
for c in 'ABC':
    a='paper-'+c
    routes=reported(a+' routes')
    check(a+' cartesian',list(routes),[(a,m,i,mag) for m in ('N1','N1b','N2') for i,mag in enumerate(('0.01','0.1') if m=='N2' else ('0.1','0.3','1.0','3.0'))])
    for m in ('N1','N1b','N2'):
        sizes=[2,218,1,156,3] if m=='N2' else [0,186,0,124,0]
        n=2 if m=='N2' else 4
        calls=n*sum((x+127)//128 for x in sizes)
        total+=calls
        check(a+m+' visits',reported(a+' '+m+' exact invocation stream'),(calls,True))
        check(a+m+' typed',reported(a+' '+m+' complete typed actions'),(n*sum(sizes),[]))
        check(a+m+' order',reported(a+' '+m+' window/gap/batch layout'),[])
check('total calls',reported('no extra calls'),total)
codes=['MISSING_SHARE']*3+['DUPLICATE_SHARE','SHARE_ORIGIN']+['BATCH_IDENTITY']*3+['BATCH_COVERAGE','ACTION_COVERAGE','VALUE_ORIGIN','VALUE_KEY']
check('before first call',[reported(x.split(' expected ')[0]) for x in lines[35:47]],[(c,0) for c in codes])
check('output faults',[reported(x.split(' expected ')[0]) for x in lines[47:52]],[False]*5)
check('end',lines[-1],'RESULT: PASS')
check('post',sha(script.read_bytes()),sys.argv[1])
