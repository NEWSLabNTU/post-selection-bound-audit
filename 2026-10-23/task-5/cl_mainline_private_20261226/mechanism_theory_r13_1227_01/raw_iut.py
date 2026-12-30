from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
for path,key in [(Path(r"cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r13_THREE_TABLES.md"),"两笔各自 +"),(Path(r"cl_mainline_private_20261226\cl_dg_1227\one_family_check.txt"),"Codex's case"),(root/'two_changes.py','minQ Qmin')]:
    for s in path.read_text('utf8').splitlines():
        if key in s: print(path.name,s,flush=True)
tt=np.random.default_rng(270013).binomial(100,.5,2000)
for a in (.21+(2*tt/100-1), (21+2*tt-100)/100):
    b=.42-a
    print('raw ordered positions 48 through 52',np.sort(a)[48:53],np.sort(b)[48:53],np.sort(np.minimum(a,b))[48:53])
    print('raw counts',sum(a<=0),sum(b<=0),sum(np.minimum(a,b)>0))
