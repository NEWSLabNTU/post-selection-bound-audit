"""Owner authorized two citation insertions. Preserve old manuscript and refusal. No other difference."""
from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
f=p/'REVIEW_DEBT_AND_MTR_20261227.md'
buf=f.read_bytes()
sha='b439d4cba883b414cae47398b44d8f8e2133f2dcd5678491b4e3b49251a5752e'
print('source',sha256(buf).hexdigest(),'expected',sha)
assert sha256(buf).hexdigest()==sha
rows=buf.decode('utf-8').splitlines(keepends=True)
changes={42:('仅 S 至少','仅 S 至少〔[C07][C08][C21]〕'),137:('第 101 行','第 101 行〔[C01]〕')}
for i,(a,b) in changes.items():
    print(i,'before',rows[i-1].rstrip(),'expected one',a,'count',rows[i-1].count(a))
    assert rows[i-1].count(a)==1
    rows[i-1]=rows[i-1].replace(a,b)
    print(i,'after',rows[i-1].rstrip())
new=''.join(rows).encode('utf8')
out=p/(f.stem+'_r2.md')
with out.open('xb') as h:h.write(new)
back=out.read_bytes()
for a,b in changes.values():back=back.replace(b.encode(),a.encode())
print('only annotations observed',back==buf,'expected True')
assert back==buf
print('new file',out,sha256(new).hexdigest())