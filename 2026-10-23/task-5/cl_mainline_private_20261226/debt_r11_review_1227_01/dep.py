from pathlib import Path
from hashlib import sha256
import datetime
print(datetime.datetime.now().astimezone().isoformat())
for s in ["cl_mainline_private_20261226\\cl_dg_1227\\split_and_certify_check.txt","cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md","cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cl_mainline_private_20261226\\loss_split_20261226\\LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md"]:
    p=Path(s)
    h=sha256(p.read_bytes()).hexdigest()
    if p.suffix=='.md':
        a=[]
        for j in range(1,10):
            r=p.with_name("CLAIMS_"+p.stem+('' if j==1 else '_'+str(j))+'.txt')
            if r.is_file():
                out=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+h in out:a.append((str(r),sha256(r.read_bytes()).hexdigest(),out[-1]))
        print('expected matched PASS for current item; observed',a)
        if not a or a[-1][-1]!='RESULT: PASS': break
    print('dependency',s,h)
print('available document count expected 5 independent source fingerprints. Only recited records.')