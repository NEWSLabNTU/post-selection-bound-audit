from pathlib import Path
import hashlib
paths=["cl_mainline_private_20261226\\cl_dg_1227\\one_change_check.py","cl_mainline_private_20261226\\cl_dg_1227\\one_change_check.txt","cl_mainline_private_20261226\\cl_dg_1227\\menu_worlds.py","cl_mainline_private_20261226\\cl_dg_1227\\menu_worlds_direction.txt","cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md"]
receipts=["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r14_THREE_TABLES.md","cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_THEORY_AND_R13_20261228.md"]
r=Path(receipts[0]);lines=r.read_text('utf-8-sig').splitlines();lines+=Path(receipts[1]).read_text("utf-8-sig").splitlines()
for path in paths:
    p=Path(path);b=p.read_bytes(); h=hashlib.sha256(b).hexdigest()
    print("bind",p,h)
    print("rows",len(b.splitlines()))
    for l in lines:
        if '| sha |' in l and str(p) in l:
            print("SHA observed",h,"expected",l.split()[-1]);assert h==l.split()[-1]
    if p.suffix=='.md':
        for f in p.parent.glob('CLAIMS_'+p.stem+'*.txt'):
            receipt=f.read_text('utf-8-sig').splitlines()
            print(f.name,receipt[1],receipt[-1])
print("RESULT: PASS")