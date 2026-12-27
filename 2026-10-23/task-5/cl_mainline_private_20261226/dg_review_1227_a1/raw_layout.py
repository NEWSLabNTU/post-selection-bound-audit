from pathlib import Path
import hashlib
f=Path('cl1329_keyan11/b2_1226/deliv/B2_NULL_PERSEED_TABLE_20261226.md')
print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
for i,l in enumerate(f.read_text('utf-8-sig').splitlines(),1):
 if l.startswith(('##','| 颗','| 2026100','| 三颗均值')):print(i,l)
