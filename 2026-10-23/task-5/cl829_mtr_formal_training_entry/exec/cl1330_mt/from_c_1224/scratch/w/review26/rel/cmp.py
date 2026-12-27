import json,glob,sys
from pathlib import Path
B=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2')
for p in sorted(B.glob('plain_*'))+sorted(B.glob('expires_*'))+sorted(B.glob('C_again_*')):
    x=p/'root/admin/HANDED_20261007.json'
    if x.exists():
        d=json.loads(x.read_bytes()); r=d['handed']['receipts']
        rel=json.loads((p/'root/admin/RELEASE.json').read_bytes())
        print(p.name, {k:v[:8] for k,v in r.items()}, rel['science']['cv_rule'], rel['science']['annotation_absent'], rel['code'].get('staged_r11.py','-')[:6])
