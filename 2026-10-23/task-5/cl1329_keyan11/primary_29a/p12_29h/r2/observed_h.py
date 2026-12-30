from pathlib import Path
p=Path(__file__).resolve().parent.parent
for f,sections in [('reduced_h.py',((26,45),)),('PLAN_P12_29H.md',((15,22),)),('records/verify_h.txt',((46,57),))]:
    for i,s in enumerate((p/f).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(lo<=i<=hi for lo,hi in sections):print(f,i,s)
