from pathlib import Path
import json,locale
D=Path(__file__).resolve().parent;B=D.parents[1]
rows=[]
for rev in (11,12):
    for name in ('cl286_runtime.py','cl286_truth.py'):
        p=B/('amendment04_revision'+str(rev)+'_candidate/amendment04')/name
        b=p.read_bytes();row=dict(path=str(p),bytes=len(b),default_encoding=locale.getpreferredencoding(False))
        for enc in ('gbk','utf-8'):
            try:row[enc]=dict(decoded_characters=len(b.decode(enc)),roundtrip=b.decode(enc).encode(enc)==b)
            except UnicodeDecodeError as e:row[enc]=dict(error=str(e),start=e.start,end=e.end)
        rows.append(row)
with (D/'ENCODING_DIAGNOSIS.json').open('x',encoding='utf-8') as f:json.dump(rows,f,indent=2)
print(json.dumps(rows,indent=2))
