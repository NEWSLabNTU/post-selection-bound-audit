from pathlib import Path
import re,difflib
D=Path(__file__).resolve().parent
src=D.parent/'REPORT_CL849_S2_STOP.md'
old=src.read_text(encoding='utf-8')
new=old.replace('observed `stopped`, expected `completed`.','observed `stopped`, expected `completed`. [C02][C03]',1)
new=new.replace('and completed regression runner receipts.','and completed regression runner receipts. [C01][C02][C03][C04][C05][C06][C07][C09][C10]',1)
new=re.sub(r'^Written: .+$','Written: {{NOW}}',new,flags=re.M)
with (D/'REPORT_CL849_S2_STOP_r2.md').open('x',encoding='utf-8') as f:f.write(new)
with (D/'STOP_REPORT_CITATION.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original','citation-only-r2')))
