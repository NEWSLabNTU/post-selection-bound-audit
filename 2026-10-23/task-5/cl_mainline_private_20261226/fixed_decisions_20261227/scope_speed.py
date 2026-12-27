from hashlib import sha256
from pathlib import Path
files=["cl_mainline_private_20261226/ROUTE_AND_SPEED_20261226.md","cl_mainline_coord_resume_20261226/takeover/MTR_WOMD_FALLBACK_POSTJOINT_20261226.md","cl_mainline_coord_resume_20261226/takeover/NOTE_COORD_STATIONARY_BEFORE_06_20261226.md","cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","cl_mainline_owner_20261226/OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt"]
expected=[None,None,"efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82","eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5"]
for i,(src,exp) in enumerate(zip(files,expected),1):
    f=Path(src)
    if i<=5:
        receipts=[]
        for c in sorted(f.parent.glob('CLAIMS_'+f.stem+'*.txt')):
            suffix=c.stem[len('CLAIMS_'+f.stem):]
            if suffix and not suffix.lstrip('_').isdigit(): continue
            ls=c.read_text(encoding='utf-8-sig').strip().splitlines()
            if not exp or ls[1].split()[-1]==exp: receipts.append([c.name,ls[1].split()[-1],ls[-1]])
        print('Receipt for',i,'observed',receipts,'expected matching digest and RESULT: PASS')
        candidates=[r[1] for r in receipts if r[-1]=='RESULT: PASS']
        if not candidates:raise SystemExit(1)
    else:candidates=[exp]
    actual=sha256(f.read_bytes()).hexdigest()
    print(i,f.name,'observed',actual,'expected',exp or candidates)
    if actual not in candidates or (exp and actual!=exp):raise SystemExit(2)
print('RESULT: PASS')