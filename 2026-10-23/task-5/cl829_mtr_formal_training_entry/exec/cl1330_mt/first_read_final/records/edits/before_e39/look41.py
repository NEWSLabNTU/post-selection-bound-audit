"""The watch of the first read. Reads the folder admin/ of the run and the list of processes, nothing else: no record, no ledger, no label. It writes nothing.
Usage, on the host of the run: <python> -B -s look41.py <root of the run> [<seconds to stay and look again every 5>]
Exit 0   nothing to do: a step is running, or everything that was started has ended well
     3   the program waits for a person (HOLD without an order)
     4   a step ended with another code than 0
     5   a step has no EXIT, its process is not there and its seed is not handed over
     7   a seed is handed over, but not all of the four points hold that let the next one start
     8   a seed is open and the disk of the run is nearly full: less than 5 GB before F_product is sealed, less than 1 GB after it (a question can
         then be asked without its HOLD on the disk)
Of several the first in the order 3, 8, 7, 5, 4 is given; all are printed. Every exit but 0 is an event and is reported at once; so is an exit that is not in this list, which means that the look itself failed.
With seconds given it comes back at once when one of these happens, when F_product of a seed is sealed, when a step ends, or when the time is over."""
import json
import os
import shutil
import sys
import time
from hashlib import sha256
from pathlib import Path

WHO = dict(stage='this session, at once, only once at the same place', finish='this session, at once', check='this session, at once, once; then the owner',
           accept='ONLY THE OWNER', end='ONLY THE OWNER')
SEEDS = ('20261006', '20261007', '20261008')
PARENT_S = 15


def read(p):
    b = p.read_bytes()
    return json.loads(b), sha256(b).hexdigest()


def refused(hold):
    """A label file had other bytes than the bindings say, or changed while it was read."""
    f = hold.get('fault') or {}
    return f.get('category') in ('file_digest', 'file_changed') and any(w[0] == 'labels41.py' for w in f.get('where', []))


def rows(p):
    """The whole lines of a journal; the last one may still be on its way."""
    out = []
    for x in p.read_bytes().split(b'\n')[:-1] if p.exists() else ():
        try:
            out.append(json.loads(x))
        except ValueError:                               # torn by a full disk; the program passes over it as well
            pass
    return out


def waiting(a, s, alive):
    """Can an order to a question of this seed still be read: its last start has no EXIT, is no closing, and its process is there."""
    p = max(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))
    argv = tuple(read(p)[0]['argv'])
    return not (a / p.name.replace('START', 'EXIT')).exists() and argv[-1] != 'close' and (alive is None or argv in alive)


def over(a, start):
    """Without an EXIT: has the step left what it leaves only at its end."""
    step = start.stem[6:-3]
    if step == 'joint':
        return any(p.stat().st_mtime >= start.stat().st_mtime for p in a.glob('JOINT_step_*.json'))
    return (a / ('%s.json' % step.replace('prelabel', 'PRELABEL') if step.startswith('prelabel') else 'HANDED_%s.json' % step)).exists()


def processes():
    if not Path('/proc/self/cmdline').exists():
        return None
    out = set()
    for p in Path('/proc').glob('[0-9]*/cmdline'):
        try:
            out.add(tuple(p.read_bytes().decode('utf-8', 'replace').split('\0')[:-1]))
        except OSError:
            pass
    return out


def answered(root, hold, h, pin):
    try:
        x, _ = read(root / 'orders' / hold.name.replace('HOLD', 'ORDER'))
        return x['seed'] == h['seed'] and x['hold'] == pin and x['action'] in h['allowed'] and bool(x['by'])
    except (OSError, ValueError, KeyError, TypeError):
        return False


def look(root):
    """(what to print, exit code, what is reached so far)"""
    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
    read(a / 'RELEASE.json')                             # not the folder of a run: this look fails, it does not say that all is well
    for p in sorted(a.glob('START_*.json'), key=lambda p: (read(p)[0]['at'], p.name)):
        name, x = p.stem[6:], read(p)[0]
        out = a / ('EXIT_%s.json' % name)
        if out.exists():
            e = read(out)[0]
            lines.append('step %s ended %s rc %s after %s s, peak %s MB' % (name, e['at'], e['rc'], e['seconds'], e['peak_mb']))
            reached.append(name)
            later = a / ('EXIT_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))
            codes += [4] * (e['rc'] != 0 and not later.with_name(later.name.replace('EXIT', 'START')).exists())
        else:
            there = None if alive is None else tuple(x['argv']) in alive
            lines.append('step %s started %s, no EXIT; its process: %s' % (name, x['at'], {None: 'not asked here', True: 'there', False: 'NOT THERE'}[there]))
            codes += [5] * (there is False and not out.exists() and not over(a, p))
    for s in SEEDS:
        opened = rows(a / ('ACCESS_%s.jsonl' % s))
        if not opened:
            continue
        sealed = [x['arm'] for x in rows(a / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']
        safe = any(x.split('_')[:2] == ['F', 'product'] for x in sealed)
        lines.append('seed %s: label opened %s; sealed: %s%s' % (s, opened[0].get('at', 'time not in the record'), ', '.join(sealed) or 'nothing', '' if safe else '   <- WATCH WITHOUT A BREAK until F_product is sealed'))
        lines.append('seed %s: %s; asked for again %s times' % (s, opened[-1].get('state', 'label files not read to the end so far'), opened[-1].get('read_again', 0)))      # each time is noted at once
        reached += ['F_product_' + s] * safe
        free = shutil.disk_usage(root).free / 1e9
        codes += [8] * ((free < 1 or not safe and free < 5) and not (a / ('HANDED_%s.json' % s)).exists())
        checks = sorted(a.glob('CHECK_%s_*.json' % s))
        if checks:
            said = read(checks[-1])[0]['out'].splitlines() or ['nothing', 'nothing']
            lines.append('seed %s: %s says first "%s", last "%s"' % (s, checks[-1].name, said[0], said[-1]))
        if (a / ('HANDED_%s.json' % s)).exists():
            h, last = read(a / ('HANDED_%s.json' % s))[0], (sorted(a.glob('EXIT_%s_*.json' % s)) or [None])[-1]
            points = {'EXIT rc 0': bool(last) and read(last)[0]['rc'] == 0, 'gate passed': bool(checks) and said[0].endswith('gate passed'), 'F ACCEPTED, C accepted': bool(checks) and said[-1] == 'F ACCEPTED, C accepted',
                      'HANDED acceptance 0, judged none, open empty': h['acceptance'] == 0 and h['judged'] == 'none' and h['open'] == []}
            if last is None:
                argv = [tuple(read(p)[0]['argv']) for p in a.glob('START_%s_*.json' % s)]
                if alive is None or any(x in alive for x in argv) or time.time() - (a / ('HANDED_%s.json' % s)).stat().st_mtime < 60:
                    continue                             # handed over a moment ago, the parent has not written EXIT yet
                lines.append('seed %s: no EXIT, because the parent died while the seed went on; HANDED closed "%s". The owner says whether that stands for it' % (s, h['closed']))
            lines.append('seed %s: %s -> %s' % (s, '; '.join('%s %s' % (k, 'yes' if v else 'NO') for k, v in points.items()), 'the next seed may start' if all(points.values()) else 'STOP, REPORT TO THE OWNER, start nothing'))
            codes += [7] * (not all(points.values()))
    for p in sorted(a.glob('HOLD_*.json')):
        h, pin = read(p)
        if not answered(root, p, h, pin) and waiting(a, h['seed'], alive) and not (a / ('HANDED_%s.json' % h['seed'])).exists():
            lines += ['HOLD %s sha256 %s' % (p.name, pin), '  why %s, fault %s, open %s' % (h['state'], json.dumps(h.get('fault', 'none')), h.get('open', 'not said'))] + ['  %s: %s' % (k, h[k]) for k in ('differs', 'counts') if h.get(k)]
            lines += ['  %s: %s' % (w, 'ONLY THE OWNER, the digest of a label file was refused' if w == 'stage' and refused(h) else WHO[w]) for w in h['allowed']]
            codes.append(3)
    lines.append('free at the run %.0f GB' % (shutil.disk_usage(root).free / 1e9))
    return lines, next((x for x in (3, 8, 7, 5, 4) if x in codes), 0), reached


def main(root, stay=0):
    root, t0 = Path(root), time.time()
    lines, code, reached = look(root)
    if code == 5:                                        # the parent may be about to write EXIT
        time.sleep(PARENT_S)
        lines, code, reached = look(root)
    while not code and time.time() - t0 < float(stay):
        time.sleep(5)
        lines, code, now = look(root)
        if code == 5:
            time.sleep(PARENT_S)
            lines, code, now = look(root)
        if now != reached:
            break
    print(time.strftime('%F %T'))
    print('\n'.join(lines))
    print('EVENT, exit %d: report at once' % code if code else 'nothing to do')
    return code


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:3]))
