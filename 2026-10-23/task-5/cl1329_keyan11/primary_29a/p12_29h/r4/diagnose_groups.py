from pathlib import Path
import sys
P=Path(__file__).resolve().parent.parent
for f,sections in [('r2/reduced_h.py',((26,56),(70,78),(155,190))),
                   ('r2/entry_h.py',((90,102),)),
                   ('r3/verify_h.py',((160,187),(193,202))),
                   ('PLAN_P12_29H.md',((17,25),)),
                   ('records/indices_h.txt',()),
                   ('r3/records/verify_index_h.txt',((80,97),))]:
    for i,s in enumerate((P/f).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(lo<=i<=hi for lo,hi in sections) or s.startswith(('2952 25 ','2952 32 ')):print(f,i,s)
sys.path.insert(0,str(P/'r2'))
import entry_h
m=entry_h.reduced_h
cell=entry_h.intake_h.project(m.read())
for i,r in enumerate(cell.records[0]):
    print(i, r.key, r.fold, r.x[:3],r.delta[:,0,:])
