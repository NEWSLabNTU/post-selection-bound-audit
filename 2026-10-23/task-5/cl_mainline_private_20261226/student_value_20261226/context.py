from pathlib import Path
from hashlib import sha256
s=["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md","cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md","cl1329_keyan11/da29/r2/collect_01/fit29/cl253_core.py","cl1329_keyan11/da29/r2/collect_01/fit29/cl248_core.py","cl1329_keyan11/da29/r2/collect_01/fit29/cl245_core.py","cl1329_keyan11/da29/r2/collect_01/fit29/native.py","cl1329_keyan11/da29/r2/collect_01/fit29/features.py","cl1329_keyan11/b2_1226/b2_item4b_01.py","cl1329_keyan11/b2_1226/make_b3_tables_03.py","cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md"]
for i,name in enumerate(s,1):
    f=Path(name)
    if i in (1,2):
        rc=f.with_name('CLAIMS_'+f.stem+'.txt')
        for c in sorted(rc.parent.glob(rc.stem+'*.txt')):
            t=c.read_text(encoding='utf-8-sig').strip().splitlines()
            print('adjacent receipt',c,t[1],t[-1])
        exp=['7891d3ae','e0565715'][i-1]
        typ=[c.read_text(encoding='utf-8-sig').strip().splitlines() for c in rc.parent.glob(rc.stem+'*.txt')]
        ok=[z for z in typ if exp in z[1] and z[-1]=='RESULT: PASS']
        print('given ledger prefix',exp,'matching PASS observed',len(ok),'expected 1')
        if len(ok)!=1: raise SystemExit(1)
        h=sha256(f.read_bytes()).hexdigest()
        print('expected receipt',ok[0][1],'observed',h)
        if h not in ok[0][1]:raise SystemExit(2)
    print('reference',i,name,sha256(f.read_bytes()).hexdigest(),'L',len(f.read_text(encoding='utf-8-sig').splitlines()))
