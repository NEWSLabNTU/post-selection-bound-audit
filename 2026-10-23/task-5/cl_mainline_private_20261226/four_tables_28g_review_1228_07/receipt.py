from pathlib import Path
import json,re
from hashlib import sha256
docs=[["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt"],["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.txt"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt"],["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_TABLE2_AND_QUEUE_28F.md","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_TABLE2_AND_QUEUE_28F.txt"]]
for f,r in docs:
    b=Path(r).read_bytes()
    l=b.decode("utf-8-sig").splitlines()
    h=sha256(Path(f).read_bytes()).hexdigest()
    print('MD',f,h,'expects',l[1],'RESULT: PASS','observed',l[-1],sha256(b).hexdigest())
    assert h in l[1] and l[-1]=='RESULT: PASS'
for f in ['cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r9.html']:
    b=Path(f).read_bytes()
    print('Board',f,len(b),sha256(b).hexdigest())
    print('Board body preview',[(k,len(v),v[:90]) for k,v in enumerate(b.decode("utf-8-sig").splitlines(),1) if '<script' in v or 'const ' in v][:15])
for p in ('research-core','research-analysis'):
    f=Path(r'C:\Users\12254\.codex\skills')/p/'SKILL.md'
    print(p,sha256(f.read_bytes()).hexdigest())
print('RESULT: PASS')