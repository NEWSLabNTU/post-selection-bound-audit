"""Literal comparison of original output and local replay. Output differences are reported, never edited."""
from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
obs=(p/'records'/'replay.txt').read_bytes()
ref=Path(r'cl_mainline_private_20261226\cl_dg_1227\debt_ledger_check.txt').read_bytes()
print('reference expected 206ab2e5e33819304d86066310b9389c04f26c983043691083b0df95619cc7e0 actual',sha256(ref).hexdigest())
print('replay actual',sha256(obs).hexdigest())
a,b=[x.decode('utf-8-sig').splitlines() for x in (ref,obs)]
print('line count observed/expected',len(b),len(a))
print('differing lines, retained verbatim including runtime and environment')
z=0
for i in range(max(len(a),len(b))):
    x=a[i] if i<len(a) else '<missing>'
    y=b[i] if i<len(b) else '<missing>'
    if x==y:z+=1
    else:print('line',i+1,'reference',x,'\nobserved',y)
print('exact matches over all printed lines',z,'/',len(a))
print('content matches excluding environment and time',sum(x==y for x,y in zip(a[1:-1],b[1:-1])),'/',len(a)-2)
print('Scope synthetic script stdout, not a gateway for any additional action.')