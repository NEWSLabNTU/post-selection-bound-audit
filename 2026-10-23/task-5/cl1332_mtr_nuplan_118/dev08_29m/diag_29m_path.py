"""29M E: dump existing names and source lines only, before any fix."""
from pathlib import Path
import sys,hashlib
W=Path(__file__).resolve().parent
target=W.parent/'primary_29a/env_29h/29i/29k/records/diag_29m_path.txt'
with target.open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def me():
        h=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        log('self observed',h,'expected',sys.argv[1])
        if h!=sys.argv[1]:raise SystemExit('self')
    me()
    for item in [W,W/'records',W/'records/basis_29m.txt']:
        log('raw path',item,'exists',item.exists(),'dir',item.is_dir())
    log('raw names',str(W),[p.name for p in W.iterdir()])
    original=(W/'basis_29m.py').read_text(encoding='utf8').splitlines()
    for i in [4,5,61,62]:log(i,original[i-1])
    me()
print('29M raw path display only.')
