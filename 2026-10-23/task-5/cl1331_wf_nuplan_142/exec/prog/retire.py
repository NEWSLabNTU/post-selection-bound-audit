"""Move the records of one failed transfer into <root>/failed_NN. Moves only, never deletes.

usage: python -I -B <root>/service/retire.py PHASE REASON...
PHASE is a transfer phase. A failed forward is never retired here: that one stops the job.
"""
import os
import sys
import time

import_dir = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, import_dir)
import cards
from cards import AUTH, EX, HOST, ROOT, SEEDS, need, new


def names(phase):
    out = ['%s.%s.json' % (phase, s) for s in ('access', 'stop', 'done', 'ack', 'transport')]
    out.append('authority/%s.json' % phase)
    out += ['service/ex/' + p.name for p in sorted(EX.glob(phase + '.*'))]
    if HOST == '142' and phase == 'receive_history':
        out += ['cache', 'project.intent', 'project.ack', 'project.stop', 'common_windows.json', 'SPEED_WINDOWS.json',
                'B10_ORDERS.json', 'inputs.json', 'project142.json']
    if HOST == '241' and phase in ['receive_' + s for s in SEEDS]:
        s = phase[8:]
        out += [s, s + '.intent', s + '.ack', s + '.stop', s + '.controls.json', s + '.access.json', s + '.done.json',
                'authority/%s.json' % s]
    return out


def main(phase, reason):
    os.umask(0o077)
    allowed = {'241': ['send_history'] + ['receive_' + s for s in SEEDS],
               '142': ['receive_history'] + ['send_' + s for s in SEEDS]}[HOST]
    need(phase in allowed and reason.strip(), 'only a transfer phase, with a reason')
    n = 1
    while (ROOT / ('failed_%02d' % n)).exists():
        n += 1
    box = ROOT / ('failed_%02d' % n)
    box.mkdir(mode=0o700)
    moved = []
    for name in names(phase):
        src = ROOT / name
        if os.path.lexists(src):
            dst = box / name
            dst.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            os.rename(src, dst)
            moved.append(name)
    new(box / 'WHY.json', dict(phase=phase, host=HOST, reason=reason, moved=moved, at=time.strftime('%F %T')))
    print('RETIRED %s -> %s, %d entries' % (phase, box.name, len(moved)))


if __name__ == '__main__':
    main(sys.argv[1], ' '.join(sys.argv[2:]))
