"""PC. The gate before a transfer. usage: python mount_gate.py PUMP.json
Must pass: the real mount reads up on both hosts. Must fail: a folder that is not a mount reads down on both."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'prog'))
import pump
P = pump.Pump(sys.argv[1])
a, b = P.mounts(), P.mounts('/tmp3/thsxw_wf/wf1206_walk_mount_try')
print('real mount', a, 'expected up up')
print('not a mount', b, 'expected down down')
ok = a == {'142': 'up', '241': 'up'} and b == {'142': 'down', '241': 'down'}
print('RESULT', 'PASS' if ok else 'FAIL')
sys.exit(not ok)
