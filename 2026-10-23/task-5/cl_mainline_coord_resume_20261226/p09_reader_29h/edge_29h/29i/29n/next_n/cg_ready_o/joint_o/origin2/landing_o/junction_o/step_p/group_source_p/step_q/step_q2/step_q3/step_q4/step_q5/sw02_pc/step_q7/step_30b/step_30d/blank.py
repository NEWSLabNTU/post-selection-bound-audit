"""Empty process. No imports from the deployment code. No issuer or service."""
from pathlib import Path
import sys
import time

slot, mode = sys.argv[1:]
end = time.monotonic()+45


def mark(name):
    with Path(slot+name[0]).open('xb') as f:
        f.write(b'.')


def wait(name):
    while time.monotonic() < end:
        if Path('off').exists() or Path(slot+'s').exists():
            mark('halt')
            raise SystemExit(9)
        if Path(name).exists():
            return
        time.sleep(.01)
    raise SystemExit(99)


if slot=='2' and mode=='early':
    raise SystemExit(0)
mark('ready')
wait(slot+'g')
mark('armed')
wait('on')
if slot=='2':
    if mode=='fail':
        raise SystemExit(23)
    if mode=='loss':
        mark('fault')
        wait('never')
    if mode=='late':
        mark('drained')
        wait(slot+'t')
        raise SystemExit(24)
mark('drained')
wait(slot+'t')
mark('bye')
