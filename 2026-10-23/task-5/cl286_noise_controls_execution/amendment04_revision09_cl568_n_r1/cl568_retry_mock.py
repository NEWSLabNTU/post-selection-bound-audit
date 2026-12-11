"""Local substitute: immutable counter slots, no real SSH."""
from pathlib import Path
import sys
root=Path(sys.argv[1]);codes=[int(x) for x in sys.argv[2].split(',')]
root.mkdir(exist_ok=True)
for index,code in enumerate(codes,1):
    slot=root/('attempt_%02d.txt'%index)
    if not slot.exists():
        with slot.open('x') as f:f.write(str(code))
        print('mock attempt=%d rc=%d'%(index,code),flush=True)
        print('mock stderr attempt=%d'%index,file=sys.stderr,flush=True)
        raise SystemExit(code)
raise RuntimeError('unexpected extra attempt')
