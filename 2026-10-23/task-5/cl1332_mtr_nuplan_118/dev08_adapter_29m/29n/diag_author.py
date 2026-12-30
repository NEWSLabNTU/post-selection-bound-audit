"""Raw diagnostic for the PC drafting helper, without executing its payload."""
from pathlib import Path
import sys,hashlib
W=Path(__file__).resolve().parent
with (W/'records/diag_author.txt').open('x',encoding='utf-8') as f:
    def show(*a):print(*a,file=f,flush=True)
    show('self observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
    show((W/'records/author_first.txt').read_text(encoding='utf8'))
    p=W.parents[2]/'cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh'
    show('raw original 3 lines',repr(p.read_bytes().splitlines(keepends=True)[:3]))
    show('self observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
