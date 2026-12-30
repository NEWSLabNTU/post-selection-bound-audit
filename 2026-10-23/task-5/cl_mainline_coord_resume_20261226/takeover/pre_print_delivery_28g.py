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
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "795": [
    "cl1329_keyan11\\four_tables_28f\\extensions.py",
    "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
  ],
  "855": [
    "cl1329_keyan11\\four_tables_28g\\additions_g.py",
    "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
  ],
  "863": [
    "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
  ],
  "888": [
    "cl1329_keyan11/four_tables_28g/job_g_wf.py",
    "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
  ],
  "1001": [
    "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
    "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
  ],
  "1009": [
    "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
    "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
  ],
  "1010": [
    "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
    "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
  ],
  "1020": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
    "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
  ],
  "1021": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
    "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
  ],
  "1022": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_print_28g.json",
    "87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b"
  ],
  "1025": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRINT_28G_PC_r2.md",
    "adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b"
  ],
  "1026": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRINT_28G_PC_r2.txt",
    "8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac"
  ],
  "1027": [
    "cl_mainline_coord_resume_20261226\\takeover\\Prepare-PrivatePrint28G.ps1",
    "108b29e9bebbb96425c851707f7336e329bb76280cfb655e281ba57807e163bd"
  ],
  "1028": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\protect_print28g.txt",
    "1945c17ca922a4ff3f50fcdb285b82c30c3d48f3b7e543d9b3b40d00e5ca930b"
  ],
  "1029": [
    "cl_mainline_coord_resume_20261226\\takeover\\private_print28g_01\\ssh_log.py",
    "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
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


owner=json.loads(v[1022])
check('owner.msg',owner['user']['id'],'01a2bbaf-279b-7493-aa85-2f7fc7e457ac')
check('direct order',owner['user']['content'][0]['text'],"准科研（11）在 241 原岗，把 28G 已存的 overall.json 与 additional.json 原样打印一次，只交本人和主线总表（二）。\n不重算，不另开输入；逐窗、身份、审计日志与受限指纹仍不带回。\nadditional.json 中，每层两端不到 5 个窗的，只印窗数，不印均值和区间，并注明隐去几处。\n先报表三、表四的缺项字段，再给数。")
pair(1009)
pair(1020)
pair(1025)
r=json.loads(v[1001])
check('previous business',[r[x] for x in ('host','order','n','rc','overall','additional')],['10.4.42.241','W28G-01',12762,0,'IN_DOMAIN_READBACK','STORED'])
check('creator',all(x in v[888] for x in ["ROOT='/home/thsxw/cl1329_b2_01/item28g01'","store.save('overall',payload)","store.save('additional',more.extra(","stat.S_IMODE(a.st_mode)==0o600 and f.read()==b"]),True)
check('canonical representation',"json.dumps(data,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')" in v[759],True)
check('stat fields',all(k in v[759] for k in ('point=float(x[0])','if good.all() else None','invalid_draws=missed')),True)
check('contrasts',all(k in v[795] for k in ("CONTROLS=('S-CG(F0)','S-N6')","'descriptive_only':interpretation(ten,three)","if gaps:return dict(missing='positive-weight-strata'","by_model=",'equal={a:t.stat(')),True)
check('endpoint fields',all(x in v[855] for x in ("'low_n':int(lo.sum())","'high_n':int(hi.sum())","'high_minus_low':column(delta)","if w==10:row.update(low=column(left),high=column(right))","[('ten',dec,10),('physical',physical,3)]")),True)
check('copy exact',pins["1029"][1],pins["863"][1])
check('protected receipt',all(x+' observed=True expected=True' in v[1028] for x in ('root protected','root owner','root current','wrapper current','wrapper owner')),True)
check('new copy exclusive',sorted(a.name for a in Path(pins['1029'][0]).parent.iterdir()),['ssh_log.py'])
check('post',sha(script.read_bytes()),sys.argv[1])
