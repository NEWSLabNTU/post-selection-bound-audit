"""Asks close() of one version about the planned states. Usage: work_close.py <V|W|A3> <plan file> <out file> <new world folder>"""
import json
import sys
import time
from pathlib import Path

import lib
from closing import Closing

version, plan, out, where = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]).resolve()
mods = lib.load(version)
rows = [json.loads(x) for x in plan.read_text().splitlines()]
rows.sort(key=lambda x: x['spare'] != 'none')            # two worlds: without and with a spare disk
t, worlds = time.time(), {}
with open(out, 'x', newline='\n') as f:
    for i, s in enumerate(rows):
        spare = s['spare'] != 'none'
        if spare not in worlds:
            worlds[spare] = Closing(where / ('spare' if spare else 'plain'), mods, spare)
        w = worlds[spare]
        w.M.fresh, w.store.create, w.common.say = w.M.fresh, w.slots.take, lambda _w=w, **k: _w.said.append(json.loads(json.dumps(k)))
        f.write(json.dumps(dict(id=s['id'], d=w.ask(s)), sort_keys=True) + '\n')
        if i % 5000 == 4999:
            print(i + 1, '%.0f s' % (time.time() - t), flush=True)
print('states', len(rows), 'seconds %.0f' % (time.time() - t), 'slots', {k: w.slots.n for k, w in worlds.items()})
