from pathlib import Path
import hashlib
p=Path(__file__).resolve()
b=p.parents[2]/'cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md'
for f in [b,*sorted(b.parent.glob('CLAIMS_'+b.stem+'*.txt'))]:
    x=f.read_bytes()
    print(f.name,hashlib.sha256(x).hexdigest())
    if f!=b:print(x.decode('utf-8-sig').splitlines()[:2],x.decode('utf-8-sig').splitlines()[-1])