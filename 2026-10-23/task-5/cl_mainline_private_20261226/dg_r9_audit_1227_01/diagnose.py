from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
files=[["cl_mainline_owner_20261227/OWNER_SIGN_SUPP02_R9_1146_20261227.txt","fbf5c6ece160403d48274cbf0902ed2a1df71f76e690a443dbc40a3f8d758227"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r2_THREE_TABLES.md","8de2e651cba8241ae64c1069569b0bf2fb149373884e60ca018f3584cd414c48"],["cl_mainline_private_20261226/cl_dg_1227/JUDGEMENT_CODEX_MENU_SCALE_20261227.md","3b5772584271e876c9e96e381934cd275f0f4fc939d31abd3ec1fb9192827c23"],["cl_mainline_private_20261226/dg_revisit_1227_a1/MENU_SCALE_REVIEW_20261227.md","09cc5e28d4cf53d3489feb25b29de25b301194b3c6ccb8da49865715f9ea4c7f"]]
for path,h in files:
    p=Path(path)
    if p.suffix=='.md':
        for suffix in ['','_2']:
            r=p.with_name('CLAIMS_'+p.stem+suffix+'.txt')
            if r.is_file():
                print(r.name,sha256(r.read_bytes()).hexdigest())
                for l in r.read_text(encoding='utf-8-sig').splitlines():
                    if l.startswith(('draft sha256 after fill:','flags:','RESULT:','claim C07 failed')): print(l)
a=Path(__file__).with_name('intake.py')
b=a.with_name('intake_v2.py')
if b.exists():
    print(''.join(unified_diff(a.read_text().splitlines(True),b.read_text().splitlines(True),'intake.py','intake_v2.py')))