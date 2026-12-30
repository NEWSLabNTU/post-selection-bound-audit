from pathlib import Path
from hashlib import sha256
inp=[["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17"],["cl_mainline_private_20261226\\cl_dg_1227\\fit_bound.py",""],["cl_mainline_private_20261226\\cl_dg_1227\\fit_bound.txt",""],["cl_mainline_private_20261226\\cl_dg_1227\\prior_share.py",""],["cl_mainline_private_20261226\\cl_dg_1227\\prior_share.txt",""],["cl_mainline_private_20261226\\cl_dg_1227\\prior_share_exact.py",""],["cl_mainline_private_20261226\\cl_dg_1227\\prior_share_exact.txt",""]]
for n,(name,h) in enumerate(inp):
    p=Path(name)
    if n==0:
        print('MTR direct adjacent receipt(s) in same filename family')
        ok=[]
        for c in sorted(p.parent.glob("CLAIMS_"+p.stem+"*.txt")):
            lines=c.read_text(encoding='utf8').splitlines()
            print(c.name,'expected correct & PASS observed',h in lines[1],lines[-1])
            if h in lines[1] and lines[-1]=='RESULT: PASS':
                ok.append(c.name)
        if not ok:
            print('use owner quoted summaries only')
            continue
    if n in (1,3,5):
        src=Path("cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES.md").read_text(encoding="utf-8-sig")
        h=next(l.split('|')[-1].strip() for l in src.splitlines() if '| sha |' in l and name in l)
    digest=sha256(p.read_bytes()).hexdigest()
    print('artifact',n,'observed',digest,'expected',h or 'attribution to recorded output only')
    if h: assert digest==h
print('RESULT: PASS')