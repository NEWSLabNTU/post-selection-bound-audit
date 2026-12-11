"""CL471 supplement 06, the added case, judged on the rerun's own worlds (expectations fixed before the run):
the training children's .out/.err land in the new log directory, outside the write domain, with no copy at the old path,
and the daemon's recorded result is what that file says, 'finished' included.

A_natural: unchanged main loop with stand-in children.   B_real_v3: the real launcher and train_entry; its line 1004 prints the line read.
usage: s06_added_case_v1.py R
"""
import glob
import json
import os
import sys

R = os.path.abspath(sys.argv[1])
EXPECT = {
    'A_natural': {'formal-s20261006-v1': 'finished', 'formal-s20261007-v1': 'interrupted',
                  'formal-s20261007-v2': 'finished', 'formal-s20261008-v1': 'finished'},
    'B_real_v3': {'formal-s20261006-v1': 'finished',
                  'formal-s20261007-v1': 'rehearsal_stopped_after_reservation',
                  'formal-s20261007-v2': 'rehearsal_stopped_after_reservation',
                  'formal-s20261008-v1': 'rehearsal_stopped_after_reservation',
                  'formal-s20261008-v2': 'rehearsal_stopped_after_reservation'},
}
bad = []
n = 0


def check(name, ok, detail=''):
    global n
    n += 1
    print('%s %s %s' % ('OK  ' if ok else 'FAIL', name, detail))
    if not ok:
        bad.append(name)


for world, want in sorted(EXPECT.items()):
    root = os.path.join(R, 'worlds', world)
    new, train = os.path.join(root, 'formal_logs'), os.path.join(root, 'train')
    real_new, real_train = os.path.realpath(new), os.path.realpath(train)
    check(world + ' log directory outside the write domain', os.path.commonpath([real_new, real_train]) not in (real_new, real_train))
    files = sorted(os.listdir(new))
    check(world + ' exactly .out and .err of each child in the new directory',
          files == sorted('%s.%s' % (r, e) for r in want for e in ('out', 'err')), files)
    old = sorted(os.path.basename(p) for e in ('out', 'err') for p in glob.glob('%s/w/logs/*.%s' % (root, e)))
    check(world + ' no .out or .err at the old path', not old, old)
    runs = json.load(open(root + '/w/daemon_state.json'))['runs']
    check(world + ' runs', sorted(runs) == sorted(want), sorted(runs))
    for rid, status in sorted(want.items()):
        rows = [l for l in open('%s/%s.out' % (new, rid), errors='replace').read().splitlines() if l.startswith('{')]
        last = json.loads(rows[-1]) if rows else {}
        info = runs.get(rid, {})
        res = info.get('result') or {}
        check('%s %s file says %s' % (world, rid, status), last.get('status') == status and last.get('exit_code') == 0)
        check('%s %s daemon read the same from it' % (world, rid),
              res.get('status') == status and res.get('exit_code') == 0
              and info.get('state') == ('finished' if status == 'finished' else 'interrupted_unused'),
              '%s %s' % (info.get('state'), res.get('status')))
        if world == 'B_real_v3':
            check('%s %s is the real entry result line' % (world, rid),
                  last.get('roots') == 20 and last.get('records') == 705832 and bool(last.get('reserved')))
print('ADDED_CASE %s checks=%d failed=%d %s' % ('FAIL' if bad else 'PASS', n, len(bad), bad))
sys.exit(1 if bad else 0)
