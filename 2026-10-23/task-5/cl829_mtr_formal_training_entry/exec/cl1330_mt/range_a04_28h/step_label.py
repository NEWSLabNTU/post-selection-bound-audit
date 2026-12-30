from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys

me=Path(__file__).resolve()
root=me.parents[4]
items=[
  [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_MTR_PLAN_LABEL_28H.txt",
    "fab908fb38757ae8339fe959340ea57f171a634dd48931271a25dce9c48c8a74"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_MTR_PLAN_LABEL_28H.md",
    "c9c459b1b23317efc17f4adb8925492186223bd572203b132084c0703fd8a8ac"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_PLAN_MTR_ROUTE_28H.txt",
    "520ca93ac4f6d938cae53dbff84c7781e79de03f9b3b877b9b73695d4022c76a"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\PLAN_MTR_ROUTE_28H.md",
    "69f177f0318ded2f24c065b81af36f33da8ae9955d39c85fc213aae9fda0cdb1"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\records\\plan_gate_h.txt",
    "b7ac1e32929247f7e1d247b26b9df4f99211f9f73fa2f0f38d53f8ef99afc5b6"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\receipt_h.py",
    "613b8c402d8d8ee1136cf4a6e45e22c870d17c4002eeb4944fc0592c08c89505"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\check_projection_h.py",
    "fb297a9a75547f571eed2c6d69ea146b4b3028acd17eedaa30b3bed21e84f6e7"
  ],
  [
    "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ]
]
def check(label,value,expect):
    print(label,'observed=',value,'expected=',expect,flush=True)
    if value!=expect:raise SystemExit(1)

print(datetime.now().astimezone().isoformat())
check('self before',sha256(me.read_bytes()).hexdigest(),sys.argv[1])
for i,(path,h) in enumerate(items):
    p=root/path
    check(p.name+' present',p.is_file(),True)
    raw=p.read_bytes()
    check(p.name,sha256(raw).hexdigest(),h)
    lines=raw.decode('utf-8-sig').splitlines()
    if i in (0,2,4):
        check('receipt tail',lines[-1],'RESULT: REFUSE' if i==4 else 'RESULT: PASS')
        check('binding',[s for s in lines if s.startswith('draft sha256 after fill:')],
              ['draft sha256 after fill: '+items[i+1][1]])
    if i==4:
        check('original refusal count',lines[-3],'flags: 1')
        check('original refusal reason',lines[-2],'line 13: expectation without claim tag: |性质|路径与 SHA-256|正例与独立预期|单改反例及须识别的结果|根据|')
    if i==5:
        check('old header',lines[12],'|性质|路径与 SHA-256|正例与独立预期|单改反例及须识别的结果|根据|')
    if i==6:
        print('prior gate last line',lines[-1])
check('self after',sha256(me.read_bytes()).hexdigest(),sys.argv[1])
print('step0 label PASS')
