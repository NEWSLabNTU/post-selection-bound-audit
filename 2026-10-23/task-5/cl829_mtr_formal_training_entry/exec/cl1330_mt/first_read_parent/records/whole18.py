"""common41.whole(): a process that dies between the first byte and the end of the sync leaves no file under the name, and the next try works.
Usage: whole18.py <code folder> <new scratch folder>   (calls itself with 'die')"""
import os, subprocess, sys
from pathlib import Path
sys.path[:0] = [sys.argv[1]]
import common41 as c
p = Path(sys.argv[2]) / 'HANDED_1.json'
if sys.argv[3:]:
    os.fsync = lambda f: os._exit(9)
    c.whole(p, b'x' * 9)
p.parent.mkdir(mode=0o700)
rc = subprocess.run([sys.executable, '-B', *sys.argv, 'die']).returncode
seen = [rc, p.exists(), sorted(x.name for x in p.parent.iterdir())]
c.whole(p, b'whole')
seen += [p.read_bytes(), sorted(x.name for x in p.parent.iterdir())]
try:
    c.whole(p, b'again')
    seen.append('written over')
except FileExistsError:
    seen.append(p.read_bytes())
want = [9, False, ['HANDED_1.json.new_1'], b'whole', ['HANDED_1.json', 'HANDED_1.json.new_1'], b'whole']
print('ok  ' if seen == want else 'FAIL', 'observed', seen, 'expected', want)
sys.exit(seen != want)
