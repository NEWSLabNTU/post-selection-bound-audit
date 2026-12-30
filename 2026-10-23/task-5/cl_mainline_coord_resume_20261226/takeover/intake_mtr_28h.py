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
  "1950": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\PLAN_MTR_ROUTE_28H.md",
    "69f177f0318ded2f24c065b81af36f33da8ae9955d39c85fc213aae9fda0cdb1"
  ],
  "1951": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_PLAN_MTR_ROUTE_28H.txt",
    "520ca93ac4f6d938cae53dbff84c7781e79de03f9b3b877b9b73695d4022c76a"
  ],
  "1952": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\plan_gate_h.txt",
    "b7ac1e32929247f7e1d247b26b9df4f99211f9f73fa2f0f38d53f8ef99afc5b6"
  ],
  "1953": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\receipt_h.py",
    "613b8c402d8d8ee1136cf4a6e45e22c870d17c4002eeb4944fc0592c08c89505"
  ],
  "1954": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\check_projection_h.py",
    "fb297a9a75547f571eed2c6d69ea146b4b3028acd17eedaa30b3bed21e84f6e7"
  ],
  "1955": [
    "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_MTR_PLAN_LABEL_28H.md",
    "c9c459b1b23317efc17f4adb8925492186223bd572203b132084c0703fd8a8ac"
  ],
  "1956": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_MTR_PLAN_LABEL_28H.txt",
    "fab908fb38757ae8339fe959340ea57f171a634dd48931271a25dce9c48c8a74"
  ],
  "2700": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md",
    "debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"
  ],
  "2701": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt",
    "5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"
  ],
  "2702": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\w21_sources_28h.tsv",
    "d39500f64d4a2b252948ec89e93def77a4ff9165e5a0c01d205b128c403a416f"
  ],
  "2703": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv",
    "38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503"
  ],
  "2704": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\casebook_h.tsv",
    "36386ef1f0b597a88ed8c801638bc14e5142b168f51c66436f2f435b387dc78b"
  ],
  "2705": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py",
    "8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"
  ],
  "2706": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\example_h.py",
    "42e91bd4e4664351867eefd66ac5531048e1efbba3d7b67a8a21249da4cd0d07"
  ],
  "2707": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\check_projection_h_r2.py",
    "cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65"
  ],
  "2708": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\receipt_h_r2.py",
    "e305fc503ee9ea67bfb4368e5e677ae02d9099d627ba9a75e5ee1a6d45cb5547"
  ],
  "2709": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\verify_label_h.txt",
    "6139d16c05b427e0fce948e09caa039db7d09c4fd9c19514c42f18158c426c46"
  ],
  "2710": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\label_h.diff",
    "df19892ce4755a5089b3c0ca61e467a8ad2a5bf73b5d5483b9dae0653402db9b"
  ],
  "2711": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\PLAN_MTR_ROUTE_28H_r2.md",
    "85dbb1c461028c9ccfa2ea258162fc6b9ca7ecd7964e12408463b2afa518ae58"
  ],
  "2712": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_PLAN_MTR_ROUTE_28H_r2.txt",
    "2566ebc12cf069976921c7ad58633cfa0c19de3769410d9bce598758bf5392ca"
  ],
  "2713": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\check_projection_h.txt",
    "25b7e4af0dbe0e8db0e10c13892800bfd358d1f23acfb91b7788c71f9700728d"
  ],
  "2714": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\scan_fix_h\\scan_followup_h.txt",
    "fc2ff0c15578f140ec80edfc5752fde562de1349a256101ec52549ceb035c6ea"
  ],
  "2715": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\admin_h.txt",
    "ea093898e127d9da7998bf51e9ee9b4447b3dda686278d3c615aa203ba1934f5"
  ],
  "2716": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\scan_fix_h\\reason.txt",
    "b4174f55548f8a4848d4c3fc5f55895efca48e27f5e2eeff49a65399ef4391d2"
  ],
  "2717": [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\audit_h.txt",
    "3a03b3126a94877ddfe1ce10328c6fffafd7917e2e557ac83590388366a8889d"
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


for i in (1955,2700,2711):pair(i)
check('preserve first rejection',v[1951].strip().splitlines()[-1],'RESULT: REFUSE')
check('rejection reason','line 13: expectation without claim tag:' in v[1951],True)
check('header change',v[2711].splitlines()[12].replace(" [C38][C41]",""),v[1950].splitlines()[12])
for src,dest in [(1954,2707),(1953,2708)]:
    check('name-only '+str(src),v[dest].replace('PLAN_MTR_ROUTE_28H_r2.md','PLAN_MTR_ROUTE_28H.md')==v[src],True)
w=[x.split('\t') for x in v[2702].strip().splitlines()[1:]]
check('seeds',[x[0] for x in w],['06','07','08'])
check('W21 widths',[len(x) for x in w],[7]*3)
for row,tag in zip(w,['补量','全段','满批']):
    check('no precision substitution '+row[0],all(y in '\t'.join(row) for y in ['medium','highest','未过',tag]),True)
check('A03 keys',[x.split('\t')[0] for x in v[2703].strip().splitlines()[1:]],['本格读取接口','共用响应程序第五格成表','成表列名','适用 F 版'])
check('A03 unsigned','未证共用程序' in v[2703],True)
for i in (2704,2705,2706,2707,2711,2712):
    name=Path(pins[str(i)][0]).name
    h=pins[str(i)][1]
    for phase in ['before','after']:
        check(phase+' '+name,v[2713].splitlines().count(f"{phase} {name} observed= '{h}' expected= '{h}'"),1)
edits=[s for s in v[2713].splitlines() if re.match(r'^E\d\d observed= ',s)]
check('named edits',[s[:3] for s in edits],['E%02d'%i for i in range(1,25)])
for s in edits:
    a,b=s.split(' observed= ',1)[1].split(' expected= ',1)
    check(s[:3],a,b)
check('first execution count',v[2713].count('checks 64 base=1 single-edits=24 PASS'),1)
check('return',v[2713].splitlines().count('exit observed= 0 expected= 0'),1)
check('post',sha(script.read_bytes()),sys.argv[1])
