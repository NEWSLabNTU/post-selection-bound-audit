"""Diagnostic of local checker generation only. Do not access any handoff."""
from pathlib import Path
import hashlib,sys
W=Path(__file__).resolve().parent
N={
 "C3710": "cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md",
 "C3711": "cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt",
 "C3712": "cl1332_mtr_nuplan_118/aux_nm_28j_parent/HANDOFF_NM10_PARENT_28J.md",
 "C3713": "cl1332_mtr_nuplan_118/aux_nm_28j_parent/CLAIMS_HANDOFF_NM10_PARENT_28J.txt"
}
with (W/'records/format_k.txt').open('x',encoding='utf-8') as out:
    def pin():
        h=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        print('self observed',h,'expected',sys.argv[1],file=out,flush=True)
        if h!=sys.argv[1]:raise SystemExit('self')
    pin()
    a=(W/'step0_k.py').read_text(encoding='utf-8').splitlines()
    for k,name in N.items():
        j=a.index(' "'+k+'": [')+1
        print(k,'script line',j+1,'literal',a[j].strip(),'dispatched',name,file=out)
    print('original last line',(W/'records/step0_k.txt').read_text(encoding='utf-8').splitlines()[-1],file=out)
    pin()
print('Only generated script and first diagnostic')
