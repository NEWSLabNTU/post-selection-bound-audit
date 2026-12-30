from pathlib import Path
from hashlib import sha256
import sys
print('Local text review, Python',sys.version.split()[0])
for path,pin in [
 (r"cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_28G_REVIEW_20261228.md",'8a2773f0c787398559d34da663159973cdfa24f0144571ba0e331a48c2de2286'),
 (r"cl_mainline_private_20261226\four_tables_28g_review_1228_07\REVIEW_28G_20261228.md",'8a9045db92122343c70c06f13348333a6a0b00de1292ba6021c38517b1df59aa'),
 (r"cl_mainline_handover_codex_20261226\HANDOVER_TO_CODEX_MAINLINE2_20261226.md",'ca5d0fa37fe619b57411058719e4c759458e58f3bf3640d4c5f255b3a3fee352'),
 (r"cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r5.md",'219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506')
]:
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