from pathlib import Path
from hashlib import sha256
import sys, re
here=Path(__file__).resolve().parent
items={
 "7": [
  "cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md",
  "41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"
 ],
 "16": [
  "cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "36": [
  "cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md",
  "b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"
 ],
 "60": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md",
  "42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"
 ],
 "88": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md",
  "4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"
 ],
 "232": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\admit_contact.py",
  "47e6f8f7a395a21eecc4a1fc309a8c81e7057caac3b99594cd3a3d2695422967"
 ],
 "233": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\records\\intake_contact.txt",
  "cb3ec93e0476aab9ed28f91c2c47a572a65a8528f3a5a3cdbc47abacb1692137"
 ],
 "234": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ]
}
def verify(name,path,expected):
    raw=path.read_bytes()
    digest=sha256(raw).hexdigest()
    print(name,'observed=',digest,'expected=',expected)
    if digest!=expected:raise SystemExit(1)
    return raw.decode('utf-8-sig')
verify('script',Path(__file__),sys.argv[1])
for k,(p,h) in items.items():
    src=verify(k,Path(p),h)
    if k=='234':
        for ln,row in enumerate(src.splitlines(),1):
            if items['235'][0] in row and items['235'][1] in row:
                print('listed ordinary assembly source L',ln)
    if k=='235':
        for ln,row in enumerate(src.splitlines(),1):
            if len(row)<220 and re.search('python|umask|ulimit|nvidia|^cd |^([A-Z_]+|root)=|taskset|whoami|newslab|mkdir|hostname|^export ',row,re.I):
                print(ln,re.sub('[0-9a-fA-F]{64}', '<version>',row))
verify('script',Path(__file__),sys.argv[1])
