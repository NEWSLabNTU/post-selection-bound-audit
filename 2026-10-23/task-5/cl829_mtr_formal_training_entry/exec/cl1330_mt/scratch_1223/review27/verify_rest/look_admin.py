import json, shutil
from pathlib import Path
RUNS = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2')
def make(new):
    src = RUNS / 'C_again_08/root'
    new.mkdir()
    drop = tuple(k + s for s in ('20261007', '20261008') for k in ('START_', 'EXIT_', 'ACCESS_', 'STORE_', 'STATE_', 'HOLD_', 'CHECK_', 'HANDED_', '')) + ('START_joint', 'EXIT_joint', 'JOINT', 'EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'STATE_20261006', 'HOLD_20261006')
    shutil.copytree(src / 'admin', new / 'admin', ignore=lambda d, names: [n for n in names if n.startswith(drop)])
    (new / 'orders').mkdir()
    p, keep = new / 'admin/STORE_20261006.jsonl', []
    for x in p.read_bytes().split(b'\n'):
        if not x: continue
        keep.append(x)
        if json.loads(x)['arm'] == 'C': break
    print('last line kept:', keep[-1].decode())
    p.write_bytes(b'\n'.join(keep) + b'\n')
    return new, tuple(json.loads((new / 'admin/START_20261006_01.json').read_bytes())['argv'])
