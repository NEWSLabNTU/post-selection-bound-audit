from pathlib import Path
P=Path(__file__).resolve().parent.parent/'r2'
for f,sections in [('reduced_h.py',((41,50),)),('verify_h.py',((55,77),(100,121))),('records/verify_resume_h.txt',((51,80),))]:
    for i,s in enumerate((P/f).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(lo<=i<=hi for lo,hi in sections):print(f,i,s)
