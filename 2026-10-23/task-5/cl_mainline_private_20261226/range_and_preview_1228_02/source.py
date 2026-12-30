from pathlib import Path
from hashlib import sha256
f=Path(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_RANGE_AND_PREVIEW_20261228.md')
h='dcfe90e9f3acbcb4d8a60cfdca0642480e5793f7e01aa62f51937da8a393b200'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
print(c,'exists',c.is_file(),'expected True')
if not c.is_file():raise SystemExit(1)
print('receipt SHA',sha256(c.read_bytes()).hexdigest())
s=c.read_text(encoding='utf-8-sig').splitlines()
print('last',s[-1],'expected RESULT: PASS')
print('receipt expected',h,'observed',[x[:300] for x in s if h in x][:2])
if s[-1]!='RESULT: PASS' or not any(h in x for x in s):raise SystemExit(1)
b=f.read_bytes()
print('SHA observed',sha256(b).hexdigest(),'expected',h)
if sha256(b).hexdigest()!=h:raise SystemExit(1)
for n,l in enumerate(b.decode('utf-8-sig').splitlines(),1):print(n,l)
print('RESULT: PASS')