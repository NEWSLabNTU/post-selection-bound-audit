"""Runs the live scenarios in one version. Usage: work_live.py <V|W|A3> <plan file> <out file> <new world folder>"""
import json
import sys
import time
from pathlib import Path

import lib
from live import Live

version, plan, out, where = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]).resolve()
mods = lib.load(version)
rows = [json.loads(x) for x in plan.read_text().splitlines()]
rows.sort(key=lambda x: x['spare'])
t, worlds = time.time(), {}
with open(out, 'x', newline='\n') as f:
    for i, s in enumerate(rows):
        if s['spare'] not in worlds:
            worlds[s['spare']] = Live(where / ('spare' if s['spare'] else 'plain'), mods, s['spare'])
        f.write(json.dumps(dict(id=s['id'], d=worlds[s['spare']].go(s)), sort_keys=True) + '\n')
        if i % 1000 == 999:
            print(i + 1, '%.0f s' % (time.time() - t), flush=True)
print('scenarios', len(rows), 'seconds %.0f' % (time.time() - t), 'slots', {k: len(w.slots.free) for k, w in worlds.items()})
