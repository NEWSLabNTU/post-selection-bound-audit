"""PC. Starts the rest of the walk on 142: forwards 07 and 08 in walk_02 with line 30000.
Refuses when the walk root already has records of 07 or 08, or a walk chain is alive. The formal root is not touched."""
import sys
from pathlib import Path
EXEC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump
P = pump.Pump(EXEC / 'walk/walk02/pump_r3.json')
R = P.c['root']['142']
assert R.endswith('/wf1206_walk_02') and P.c['root']['241'].endswith('/wf_nuplan_7b_walk_02')
out = P.until('142', "echo ALIVE $(tmux ls 2>/dev/null | grep -c walk02_chain); echo USED $(ls -d %s/s2026100[78]* %s/authority/s2026100[78]* 2>/dev/null | wc -l); echo LOOKED\n" % (R, R), 'before', 'LOOKED')
print(out)
assert 'ALIVE 0' in out.splitlines() and 'USED 0' in out.splitlines(), 'not a clean start'
P.deploy('142')
P.deploy('241')
print(P.tmux('142', 'chain', 'phase142.py chain'))
