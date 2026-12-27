"""Review only: chain48.answer against a hold with only 'finish' allowed, and pre06_53.go on a folder that was begun."""
import json, sys, subprocess
from pathlib import Path
here = Path(__file__).resolve().parent
kit = here.parent / 'kit'
sys.path[:0] = [str(kit / 'rehearsal'), str(kit / 'code')]
import chain48, pre06_53
from store41 import wire
root = here / 'root1'
(root / 'admin').mkdir(parents=True); (root / 'orders').mkdir()
(root / 'admin/HOLD_20261006_01.json').write_bytes(wire(dict(seed=20261006, state='receipt_not_written', allowed=['finish'], fault=dict(kind='OSError', where=[]))))
p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(7)'])
print(chain48.answer(root, p), [json.loads(x.read_bytes())['action'] for x in (root / 'orders').glob('ORDER*')])
again = here / 'again'
(again / 'planted').mkdir(parents=True)
(again / 'MADE.json').write_text(json.dumps(dict(planted=dict(release='x', sha256='y'))))
(again / 'planted/parent_prelabel.txt').write_text('old')
try:
    pre06_53.go(again, 'planted')
except Exception as e:
    print(type(e).__name__, e)
