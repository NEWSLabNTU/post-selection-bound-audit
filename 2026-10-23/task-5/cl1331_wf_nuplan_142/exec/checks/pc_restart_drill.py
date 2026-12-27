"""PC. The restart drill of the PC side in walk return 07 (addendum 02, section 3). The programs on 142 and 241 are not touched.
Starts run_all.py ... walk, kills that own process in the middle of return 07, waits 20 s, starts it again.
Expected, written before the first run:
  D1 the first process was killed after the keys of s20261007 were exchanged and before its leg finished
  D2 at that moment both hosts have a permit and neither has an exit record
  D3 the second process reports `running s20261007`, then `leg finished s20261007`, then ALL DONE, and exits 0
Would fail: a second process that says `half done` or starts a new leg for 07 (`permits ready` for 07)."""
import subprocess
import sys
import time
from pathlib import Path
EXEC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump
CONF = EXEC / 'walk/walk02/pump_r3.json'
BOX = EXEC / 'records/walk02'
A, B = BOX / 'drill_first.txt', BOX / 'drill_second.txt'
CMD = [sys.executable, '-u', str(EXEC / 'prog/run_all.py'), str(CONF), 'walk']
bad = []


def row(name, ok, seen):
    print('PASS' if ok else 'FAIL', name, '|', seen, flush=True)
    if not ok:
        bad.append(name)


with A.open('xb') as f:
    p = subprocess.Popen(CMD, stdout=f, stderr=subprocess.STDOUT)
    while p.poll() is None and 's20261007 keys exchanged' not in A.read_text('utf-8', 'replace'):
        time.sleep(1)
    if p.poll() is not None:
        print(A.read_text('utf-8', 'replace'))
        raise SystemExit('the first process ended before the drill, exit %s' % p.returncode)
    time.sleep(8)
    p.kill()
    p.wait()
print(time.strftime('%F %T'), 'own process', p.pid, 'ended', flush=True)
P = pump.Pump(CONF)
s = {h: P.show(h, 't:s20261007') for h in ('241', '142')}
one = A.read_text('utf-8', 'replace')
row('D1', 'leg finished s20261007' not in one, one.strip().splitlines()[-1])
row('D2', all(v['permit'] and v['exit'] is None for v in s.values()), {h: (bool(v['permit']), v['exit']) for h, v in s.items()})
time.sleep(20)
with B.open('xb') as f:
    code = subprocess.call(CMD, stdout=f, stderr=subprocess.STDOUT)
two = B.read_text('utf-8', 'replace')
print(two)
order = [two.find(x) for x in ('running s20261007', 'leg finished s20261007', 'ALL DONE')]
row('D3', code == 0 and -1 not in order and order == sorted(order) and 's20261007 permits ready' not in two, (code, order))
print('RESULT', 'PASS' if not bad else 'FAIL ' + ' '.join(bad))
sys.exit(bool(bad))
