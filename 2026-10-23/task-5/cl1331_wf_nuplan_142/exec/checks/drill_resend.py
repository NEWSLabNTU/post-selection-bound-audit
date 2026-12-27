"""PC. Drill on a spent walk root: interrupt the history leg in mid-transfer, retire both ends, send again.
usage: python drill_resend.py PUMP.json
Expected: 1st leg exits 2 / 2 with a stop on both hosts; every record is moved, none deleted;
2nd leg exits 0 / 0."""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

P = pump.Pump(sys.argv[1])
R, PY = P.c['root'], P.c['python']
NAME = {'241': 'send_history', '142': 'receive_history'}


def retire(why):
    with ThreadPoolExecutor(2) as pool:
        for h, out in zip(NAME, pool.map(lambda h: P.sh(h, '%s -I -B %s/service/retire.py %s %s 2>&1\nls -d %s/failed_*\n' % (
                PY[h], R[h], NAME[h], why, R[h]), 'retire'), NAME)):
            print(h, ' '.join(x for x in out.splitlines() if 'RETIRED' in x or 'failed_' in x or 'Error' in x), flush=True)


retire('drill, make room')
cut = ("for i in $(seq 600); do\n  n=$(ls -d /home/thsxw/labdrive_home/CL1331_WF_%s_*/from241/0000/000012.00.ok 2>/dev/null | wc -l)\n"
       "  if [ \"$n\" -gt %%d ]; then touch %s/service/ex/receive_history.cancel; echo CUT at $(date +%%%%T); exit 0; fi\n  sleep 0.1\ndone\necho NEVER\n"
       % (P.c['drive_label'] if 'drive_label' in P.c else P.c['tag'], R['142']))
seen = P.sh('142', 'ls -d /home/thsxw/labdrive_home/CL1331_WF_%s_*/from241/0000/000012.00.ok 2>/dev/null | wc -l\n' % P.c['tag'], 'count')
base = int([x for x in seen.splitlines() if x.strip().isdigit()][0])
with ThreadPoolExecutor(2) as pool:
    c = pool.submit(P.sh, '142', cut % base, 'cut', 80)
    first = P.leg('project', 0.5)
    print([x for x in c.result().splitlines() if x.startswith(('CUT', 'NEVER'))], flush=True)
s = {h: P.show(h, 't:project') for h in NAME}
print('first leg ok:', first, {h: dict(exit=v['exit']['exit'], stop=bool(v['stop']), done=bool(v['done']), frames=v['drive']['tx']['frames'] if v['drive'] else None) for h, v in s.items()}, flush=True)
time.sleep(2)
retire('drill, interrupted on purpose')
print('second leg ok:', P.leg('project', 0.5))
