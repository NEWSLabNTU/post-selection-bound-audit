"""Print only the relevant raw lines. No recomputation or acceptance."""
from pathlib import Path
for label,name in {"C714":"cl_mainline_coord_resume_20261226\\takeover\\audit_join_pc27.py","C715":"cl_mainline_coord_resume_20261226\\takeover\\records\\audit_join_pc27.txt","C709":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\check_join.py","C712":"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\check_join.txt","C216":"cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py"}.items():
    print(label,name)
    for i,l in enumerate(Path(name).read_text(encoding='utf-8-sig').splitlines(),1):
        if ((label=='C714' and l.startswith(('d=[','g=[','s=[','closed=','    near(\'fallback ')))
            or (label in ('C712','C715') and l.startswith('fallback '))
            or (label=='C709' and i in (73,74,87,220))
            or (label=='C216' and 33<=i<=46)):
            print(i,l)
