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
  "1957": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A04_WF_REUSE_CHECK_28H.md",
    "939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18"
  ],
  "1958": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt",
    "14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a"
  ],
  "2600": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\HANDOFF_DENSE_PORT_28H.md",
    "ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a"
  ],
  "2601": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\CLAIMS_HANDOFF_DENSE_PORT_28H.txt",
    "58a6e21a5dc4816bf19663c90dcf3d1030de793d67910b95c647ff0eeed1eefd"
  ],
  "2602": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\dense_port.py",
    "431a1a621e7541a58da622f54a3e8ce0511584a14f58fb31dff63ab9aed36b18"
  ],
  "2603": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\check_dense.py",
    "1b0082c347c2b332629082afd0669bf4f19b56c1d2dc6e25e083f26a66778258"
  ],
  "2604": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\verify_port.py",
    "95171c9dd317a9e627aa53b2bdd5e4c605ff1fcd79aa313b7175f373fbb551e0"
  ],
  "2605": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\manual_dense.json",
    "c908ccc561f06c9fd417114d393494701e1625647c8c940f34c5c62510c92204"
  ],
  "2606": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\port.plan",
    "55ab324bfb5f17789b3037c8c6e7aade4fa9f2a03e9be06cf1aa713f0743765f"
  ],
  "2607": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\records\\adapt.pre",
    "6332325e17925caa9f0d8a9723f5898b10f2af89396f89f24296c45f098509f2"
  ],
  "2608": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\records\\adapt.post",
    "cd3b98361d29a436e77890a0aa851a8018c0acd5728d4a657fc8ecce8f0776aa"
  ],
  "2609": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\records\\audit.pre",
    "7e6cda6e035dd29252edb3984d9972e604d0b092496766313f2ec3dc36442349"
  ],
  "2610": [
    "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\range_a04_28h\\records\\audit.post",
    "4f2baca081d0d999ae538d5972a3c00a8ddd6e0343def53354d6cc5395ab9e58"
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


for i in (1091,1093,1957,2600): pair(i)
expected = json.loads(v[2605])
check('DenseTNT test count',len(expected),33)
check('DenseTNT accepted cases',[k for k,val in expected.items() if val=='ready'],['ready','missing-large'])
for case, label in expected.items():
    check('DenseTNT '+case,v[2608].splitlines().count(f'{case} observed= {label} expected= {label}'),1)
for i in (2602,2604,2605,2606):
    name=Path(pins[str(i)][0]).name
    h=pins[str(i)][1]
    for k,phase in [(2607,'pre'),(2608,'post')]:
        check(name+' '+phase,v[k].splitlines().count(f'{phase} {name} observed={h} expected={h}'),1)
for marker in ['no-fill observed= (None, 1.0, 0.0) expected= (None, 1.0, 0.0)','three-states observed= (None, 62, ()) expected= (None, 62, ())','unvisited observed= 0 expected= 0','DENSE_ADAPTER_COMPLETE','exit observed=0 expected=0']:
    check('adapter receipt '+marker[:14],v[2608].splitlines().count(marker),1)
for marker in ['findings observed= [] expected=[]','exit observed=0 expected=0']:
    check('audit receipt '+marker[:8],v[2610].splitlines().count(marker),1)
check('post',sha(script.read_bytes()),sys.argv[1])
