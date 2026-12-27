from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
files=[["cl_mainline_owner_20261227/OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES.md","8de2e651cba8241ae64c1069569b0bf2fb149373884e60ca018f3584cd414c48"],["cl_mainline_private_20261226/cl_dg_1227/JUDGEMENT_CODEX_MENU_SCALE_20261227.md","3b5772584271e876c9e96e381934cd275f0f4fc939d31abd3ec1fb9192827c23"],["cl_mainline_private_20261226/dg_revisit_1227_a1/MENU_SCALE_REVIEW_20261227.md","09cc5e28d4cf53d3489feb25b29de25b301194b3c6ccb8da49865715f9ea4c7f"]]
for path,ref in files:
    p=Path(path); print(path)
    if p.suffix=='.md':
        suffix='_2' if ref in (files[2][1],files[3][1]) else ''
        r=p.with_name('CLAIMS_'+p.stem+suffix+'.txt')
        print(r.name,'observed',r.is_file(),'expected True');assert r.is_file()
        txt=r.read_text(encoding='utf-8-sig').splitlines()
        print(txt[-1],'expected RESULT: PASS');assert txt[-1]=='RESULT: PASS'
        got=[s for s in txt if 'draft sha256 after fill:' in s]
        print(got,'expected',ref);assert 'draft sha256 after fill: '+ref in got
        print('receipt',sha256(r.read_bytes()).hexdigest())
    data=p.read_bytes()
    h=sha256(data).hexdigest()
    print('observed',h,'expected',ref);assert h==ref
    print('lines',len(data.decode('utf-8-sig').splitlines()))
for sk in ['research-core','research-analysis']:
    p=Path.home()/'.codex'/'skills'/sk/'SKILL.md'
    print('skill used',sk,sha256(p.read_bytes()).hexdigest())
s=Path('cl958_reviewer_tools_v6/r3/gate_all.py')
h=sha256(s.read_bytes()).hexdigest()
ref='9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'
print('gate',h,'expected',ref); assert h==ref
print('RESULT: PASS')