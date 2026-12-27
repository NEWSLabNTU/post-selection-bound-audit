"""The joint step: a process of its own after the three seeds. It opens the states the seeds handed over and their sealed derived
records, never a journal, the acted flags or a label. combined(), beside(), paired(), then the eight private members through
mtr_sink40.finish(), which is told which seeds were offered C (all three), then check_extra42.py. It reads nothing that is spent, so
after a failure a person may start it again: each start writes a new folder joint/aNN, and nothing is overwritten.
Exit 0 accepted (check_extra42: 0, 2 or 3), 1 refused by the acceptance, 10 stopped before that.
Usage (by parent41.py): joint41.py <release> <sha256>"""
import subprocess
import sys
import time
from pathlib import Path

import common41 as c
import mtr_parent29
import mtr_sink40 as sink
import paper29
import staged_r11 as staged
from fit29 import dual
from store41 import Aggregate, fresh, need, read_json, wire


def run(rel):
    t0, r = time.time(), c.Run(rel)
    states = {s: read_json(r.path('HANDED', s)) for s in c.SEEDS}
    need(all(x['release'] == rel.sha and x['seed'] == s and (x['acceptance'] in (0, 3) or x['judged'] != 'none') for s, x in states.items()), 'handed_state')
    src = c.reader(rel, 'joint')
    src.roster()
    draws = c.registered(len(src.ids))

    def reader(folders):
        def read(arm):
            p, = [Path(f) / arm for f in folders if (Path(f) / arm).exists()]
            return p.read_bytes()
        return read
    parts = {s: staged.restore(x['handed'], reader(x['folders']), src.index) for s, x in states.items()}
    result = staged.combined(parts, src.ids, draws, src.index)
    staged.beside(result, parts, src.ids)
    tables = staged.paired(result, parts, draws)
    k = 1 + sum(1 for _ in r.joint.iterdir())
    folder = fresh(r.joint, 'a%02d' % k)
    out = Aggregate(folder)
    rc, note, pins = sink.finish(result, dual.COLUMNS, paper29, mtr_parent29, out, out, time.time_ns, offered=c.SEEDS, paired=tables)
    lost = {} if result.supplement_fault is None else dict(supplement=c.fault(result.supplement_fault))      # the main table is there; what of the supplement is blank the acceptance names
    c.say(step='joint', state='written', status=rc, note=note, attempt=k, **lost)
    p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra42.py'), str(folder)] + [
        a for s in c.SEEDS for a in (str(r.path('HANDED', s)), ','.join(states[s]['folders']))], capture_output=True)
    c.whole(r.path('JOINT', 'step', k), wire(dict(lost, release=rel.sha, folder=str(folder), status=rc, note=note, pins=pins, acceptance=p.returncode,
                                              disclosures=rel.doc['disclosures'], order_control=rel.doc['order_control'],
                                              out=p.stdout.decode('utf-8', 'replace'), err=p.stderr.decode('utf-8', 'replace')[-4000:],
                                              seconds=round(time.time() - t0), peak_mb=c.peak_mb())))
    c.say(step='joint', state='acceptance', rc=p.returncode, seconds=round(time.time() - t0), peak_mb=c.peak_mb())
    return 0 if p.returncode in (0, 2, 3) else 1


if __name__ == '__main__':
    try:
        rc = run(c.release(sys.argv[1], sys.argv[2]))
    except Exception as e:
        c.say(step='joint', state='stopped', **c.fault(e))
        rc = 10
    sys.exit(rc)
