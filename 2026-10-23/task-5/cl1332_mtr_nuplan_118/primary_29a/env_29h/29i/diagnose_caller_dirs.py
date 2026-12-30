from pathlib import Path
import hashlib, sys
p=Path(__file__).resolve()
w=p.parent
incoming=w/'records/first_caller_dirs.txt'
with (w/'records/diagnose_caller_dirs.txt').open('x',encoding='utf-8') as out:
    print(incoming.read_text(encoding='utf-8'),file=out)
    print('raw suffix',repr(incoming.read_text(encoding='utf-8').splitlines()[1][-22:]),file=out)
    print('accept_dirs.txt exists', (w/'records/accept_dirs.txt').exists(),file=out)
    print('caller source sha',hashlib.sha256(incoming.read_bytes()).hexdigest(),file=out)
    print('diagnostic self sha',hashlib.sha256(p.read_bytes()).hexdigest(),file=out)
    print('prior digest',sys.argv[1],file=out)
