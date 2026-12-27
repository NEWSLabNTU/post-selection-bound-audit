from pathlib import Path
from hashlib import sha256
from sys import version
print(version)
base=Path(__file__).resolve().parents[2]
claim,src=[["cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_ROLES_20261226_2030.txt","0b7ea5efcc006415490dc0f1c6dc57a99c7259a5841e385d1f4fb1fbd025f42d"],["cl_mainline_coord_resume_20261226/takeover/FOUR_ROLES_20261226_2030.md","5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b"]]
def compare(what,actual,expected):
    print(what,'observed',actual,'expected',expected)
    if actual!=expected:raise SystemExit(2)
for k,(name,digest) in enumerate([claim,src]):
    p=base/name
    compare(name,p.is_file(),True)
    b=p.read_bytes()
    compare('sha256',sha256(b).hexdigest(),digest)
    lines=b.decode('utf-8-sig').splitlines()
    if k==0:
        compare('receipt',lines[-1],'RESULT: PASS')
        compare('recorded document',src[1] in lines[1],True)
    else:print('lines',len(lines))
print('RESULT: PASS')