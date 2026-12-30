from pathlib import Path
from hashlib import sha256
import sys
print('Local text review, Python',sys.version.split()[0])
for path,pin in [["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_CODEX_FIXED_BUDGET_READING_20261228.md","c754b4978a3106cc6e0471551abd2fdde5c8c866705339c5924d1d75fef6c813"],["cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md","219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_FIXED_BUDGET_READING_20261228.md","40dda5bb1b02544f54ed1f4b9bec16b9836156dac6cd0e370bbc2bb965452b90"]]:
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
for path,pin in [["cl1329_keyan11\\four_tables_28f\\table2.py","347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"],["cl1329_keyan11\\four_tables_28g\\cells_g.py","e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\records\\prior_excerpt.txt","e13bb743c96dbfb141970fef62204b89a7350744076ba900a62604b9e3779b8b"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\records\\audit.txt","bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\figure.py","8043f9785c74b6a5dfea41bffa67c208c66a3ddbe617cfc992bff835cb22d2fb"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_budget_by_group.png","8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e"],["cl_mainline_private_20261226\\fixed_search_reassessment_1228_08\\WOMD_budget_by_group.pdf","159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de"]]:
    h=sha256(Path(path).read_bytes()).hexdigest()
    print('File',path,'observed',h,'expected',pin)
    if h!=pin:raise SystemExit(4)
print('Inputs OK')