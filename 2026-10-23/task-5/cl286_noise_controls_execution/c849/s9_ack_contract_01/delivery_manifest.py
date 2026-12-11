"""Render source/output inventory and preserve the report-only revision diff."""
from pathlib import Path
import difflib,hashlib,json
R=Path(__file__).resolve().parent
a=R/'REPORT_CL849_S9_OFFLINE_ACK_CONTRACT.md'
b=R/'REPORT_CL849_S9_OFFLINE_ACK_CONTRACT_r2.md'
diff=''.join(difflib.unified_diff(a.read_text(encoding='utf8').splitlines(True),b.read_text(encoding='utf8').splitlines(True),fromfile=a.name,tofile=b.name))
with (R/'S9_REPORT_TO_r2.diff').open('x',encoding='utf8') as f:f.write(diff)
rows=[]
for p in sorted(R.rglob('*')):
    if p.is_file() and p.name!='DELIVERY_SHA256SUMS.json':
        raw=p.read_bytes()
        rows.append(dict(path=p.relative_to(R).as_posix(),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
with (R/'DELIVERY_SHA256SUMS.json').open('x',encoding='utf8') as f:json.dump(rows,f,indent=2)
print(json.dumps([r for r in rows if r['path'] in (b.name,'LOCAL_CONTINUATION_S9.json','REPORT_CL849_S8_GUARD_PASS_F4_ACK_STOP_r3.md')],indent=2))
print('DELIVERY_SHA256SUMS.json',hashlib.sha256((R/'DELIVERY_SHA256SUMS.json').read_bytes()).hexdigest())
