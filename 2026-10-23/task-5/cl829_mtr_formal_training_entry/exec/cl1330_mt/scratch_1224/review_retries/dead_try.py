"""What look41 says of a seed whose process was killed while it read the label files, after some repeated readings. On a copy of spent_02/root/admin."""
import json, shutil, sys
from pathlib import Path
M = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(M / 'first_read_final/watch')]
import look41
root = Path(__file__).resolve().parent / 'copies' / sys.argv[1]
shutil.copytree(M / 'scratch_1224/w/run41/v2/spent_02/root/admin', root / 'admin')
(root / 'orders').mkdir()
a = root / 'admin'
for p in a.glob('HOLD_*'):
    p.unlink()
p = a / 'ACCESS_20261006.jsonl'
p.write_bytes(p.read_bytes().split(b'\n')[0] + b'\n')          # killed in scan(): nothing behind the access record
p = a / 'EXIT_20261006_01.json'
x = json.loads(p.read_bytes()); x['rc'] = -9
p.write_bytes((json.dumps(x, sort_keys=True, separators=(',', ':')) + '\n').encode())
lines, code, _ = look41.look(root)
print('\n'.join(l for l in lines if '20261006' in l and 'prelabel' not in l)); print('exit', code)
