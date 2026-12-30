from pathlib import Path
from hashlib import sha256
import sys
print('Local text review, Python',sys.version.split()[0])
for path,pin in [(r"cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9")]:
    p=Path(path)
    r=p.with_name('CLAIMS_'+p.stem+'.txt')
    print('receipt',r, 'observed',r.is_file(), 'expected True')
    if not r.is_file():raise SystemExit(1)
    raw=r.read_bytes()
    a=raw.decode('utf-8-sig').splitlines()
    match=[x for x in a if pin in x]
    print('claim digest',sha256(raw).hexdigest(),'tail observed',a[-1],'expected RESULT: PASS','digest observed',match[:1],'expected',pin)
    if not match or a[-1]!='RESULT: PASS': raise SystemExit(2)
    h=sha256(p.read_bytes()).hexdigest()
    print('doc',p,'observed',h,'expected',pin)
    if h!=pin:raise SystemExit(3)
print('RESULT: PASS')
for path,pin in [["cl1329_keyan11\\four_tables_28f\\table2.py","347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"],["cl1329_keyan11\\four_tables_28f\\extensions.py","92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"],["cl1329_keyan11\\four_tables_28g\\cells_g.py","e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"],["cl_mainline_private_20261226\\four_tables_28g_review_1228_07\\records\\review.txt","379cc36cc40a2c5830c14568bffc132d93484779ab9f01b9505c97a0012ebb40"]]:
    h=sha256(Path(path).read_bytes()).hexdigest()
    print('DOC',path,'observed',h,'expected',pin)
    if h!=pin:raise SystemExit(4)
p=Path(r"cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt")
print('Named supporting text',p,sha256(p.read_bytes()).hexdigest(),'expected lines from received judgement')
s=p.read_text(encoding="utf-8-sig").splitlines()
for item in Path(r"cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_28G_REVIEW_20261228.md").read_text(encoding='utf-8-sig').splitlines():
    if 'menu_length_check_28g.txt |' not in item:continue
    k,_,f,n,test=item.split(' | ')
    expected=test.split('"')[1]
    observed=s[int(n)-1]
    print(k,'observed',observed,'expected substring',expected)
    if expected not in observed:raise SystemExit(5)
print("DONE")