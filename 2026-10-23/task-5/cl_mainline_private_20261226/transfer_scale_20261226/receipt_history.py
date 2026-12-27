from pathlib import Path
from hashlib import sha256
f=Path('cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md')
print("user supplied digest", 'f711bb574d2b102bb47cdcdf3430b850da7c5d06d8b5de0630353606306fc529')
print('target filename',f,'hash',sha256(f.read_bytes()).hexdigest())
# Only administrative receipt identities for this exact, named report
for p in sorted(f.parent.glob('CLAIMS_'+f.stem+'*.txt')):
    v=p.read_bytes()
    a=v.decode('utf-8-sig').splitlines()
    print(p.name,'SHA-256',sha256(v).hexdigest())
    for li in [a[1],a[-1]]:print(li)
b=Path('cl_mainline_private_20261226/menu_signal_20261226/TRANSFER_AND_SIGNAL_20261226.md')
print(b.name,'hash',sha256(b.read_bytes()).hexdigest(),'prior report expected', 'cb543db6b19bc885c0340547551e233ccdd6227ae09547e40e0bc15c677036cc')
q=b.with_name('CLAIMS_'+b.stem+'.txt')
print(q.name,'SHA-256',sha256(q.read_bytes()).hexdigest())
for ln in q.read_text(encoding='utf-8-sig').splitlines():
    if ln.startswith(('draft sha256','C25 ','flags:','claim C25','RESULT:')):print(ln)