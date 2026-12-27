"""The watch of the first read. Reads admin/ and orders/ of the run, the journal of the seals on the spare disk, the free space and the list of processes, nothing
else: no record, no ledger, no label. It writes nothing. It must not lie in the folder of the program: one more file there and every later start is refused.
Usage, on the host of the run: <python> -B -s look41.py <root of the run> [<seconds to stay and look again every 5> [all] [<seed> ...]]
  all     the parent was started with 'all': it is an event when no step runs, no parent is there and the joint step is not done
  <seed>  the owner has ruled on the four points of this seed; that they do not all hold is still printed and is no event any more
Exit 0   nothing to do: a step is running, or everything that was started has ended well
     3   the program waits for a person (HOLD without an order)
     4   a step ended with another code than 0
     5   a step has no EXIT, its process is not there and its seed is not handed over
     6   only with 'all': the chain has stopped between two steps; what the parent said stands where it was started
     7   a seed is handed over, but not all of the four points hold that let the next one start
     8   a seed is open and the disk of the run is nearly full: less than 5 GB before F_product is sealed, less than 1 GB after it (a question can
         then be asked without its HOLD on the disk)
Of several the first in the order 3, 8, 5, 4, 7, 6 is given; all are printed. Every exit but 0 is an event and is reported at once; so is an exit that is not in this list, which means that the look itself failed.
F_gain and F_pick refuse nothing, F_decision only when it is absent. That one of the three is absent or not to be used, or that F_gain or F_pick came out otherwise, has no log line or was damaged (as far as the acceptance or a closing saw it), is printed for each seed;
it is no event and does not keep the next seed from starting, but it is told to the owner; a F_decision that was sealed and is gone makes a closing wait for his word. Only names are printed: why it is so may say something about the labels. A F_decision that is
there and wrong refuses F like any other record.
With seconds given it comes back at once when one of these happens, when F_product of a seed is sealed, when a step ends, or when the time is over."""
import json
import os
import re
import shutil
import sys
import time
from hashlib import sha256
from pathlib import Path

WHO = dict(stage='this session, at once, only once at the same place', finish='this session, at once', check='this session, at once, once; then the owner',
           accept='ONLY THE OWNER', end='ONLY THE OWNER')
SEEDS = ('20261006', '20261007', '20261008')
PARENT_S, ROOM = 15, 5e9
ORDER = (3, 8, 5, 4, 7, 6)
LOOSE = ('F_decision', 'F_gain', 'F_pick')                # as in staged_r11: no stage and no person waits for them
BESIDE = {'HELD %s%s' % x: '%s is %s' % y for a in LOOSE for x, y in ((('', a + ': absent'), (a, 'absent')), (('NOT TO BE USED, ', a + ': '), (a, 'NOT TO BE USED')))}
SAID = ('state', 'category', 'rc', 'supplement', 'open', 'changed', 'unlogged', 'passed_over', 'differs', 'hold', 'order')      # of a step's own words: states and names, no reading


def words(p):
    """The last two lines a step printed, as far as they are states, names and digests."""
    return [json.dumps({k: x[k] for k in SAID if k in x}, ensure_ascii=False) for x in rows(p)[-2:]]


def journal(a, s):
    """What is sealed, on both disks; each disk carries its own journal."""
    d, out = read(a / 'RELEASE.json')[0], [x['arm'] for x in rows(a / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']
    if d['spare_root'] != 'none':
        try:
            out += [x['arm'] for x in rows(Path(d['spare_root']) / d['run'] / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']
        except OSError:
            pass                                         # said below, with the free space
    return out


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


def running(a, start, alive):
    return not (a / start.name.replace('START', 'EXIT')).exists() and (alive is None or tuple(read(start)[0]['argv']) in alive)


def joined(p):
    """A joint step that counts for the parent: its acceptance came to an end and refused nothing."""
    return read(p)[0].get('acceptance') in (0, 2, 3)


def waiting(a, s, alive):
    """Can an order to a question of this seed still be read: one of its starts has no EXIT, is no closing, and its process is there."""
    return any(running(a, p, alive) and read(p)[0]['argv'][-1] != 'close' for p in a.glob('START_%s_*.json' % s))


def over(a, start):
    """Without an EXIT: has the step left what it leaves only at its end."""
    step = start.stem[6:-3]
    if step == 'joint':
        return any(p.stat().st_mtime >= start.stat().st_mtime and joined(p) for p in a.glob('JOINT_step_*.json'))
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


def look(root, every=False, ruled=()):
    """(what to print, all codes in their order, what is reached so far)"""
    a, lines, codes, reached, alive, runs = root / 'admin', [], [], [], processes(), False
    doc, pin = read(a / 'RELEASE.json')                  # not the folder of a run: this look fails, it does not say that all is well
    parent = None if alive is None else any(pin in x and any(Path(e).name == 'parent41.py' for e in x) for x in alive)
    for p in sorted(a.glob('START_*.json'), key=lambda p: (read(p)[0]['at'], p.name)):
        name, x = p.stem[6:], read(p)[0]
        out = a / ('EXIT_%s.json' % name)
        if out.exists():
            e = read(out)[0]
            lines.append('step %s ended %s rc %s after %s s, peak %s MB' % (name, e['at'], e['rc'], e['seconds'], e['peak_mb']))
            reached.append(name)
            if e['rc'] != 0 and not (a / ('START_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))).exists():
                lines += ['  it said ' + w for w in words(a / (name + '.out'))]
                codes += [4] * (not (a / ('HANDED_%s.json' % name[:-3])).exists())       # handed over: the four points speak of it
        else:
            there = None if alive is None else tuple(x['argv']) in alive
            lines.append('step %s started %s, no EXIT; its process: %s' % (name, x['at'], {None: 'not asked here', True: 'there', False: 'NOT THERE'}[there]))
            runs = runs or there is not False
            if there is False:
                lines += ['  it said ' + w for w in words(a / (name + '.out'))]
            later = (a / ('START_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))).exists()
            codes += [5] * (there is False and not later and not out.exists() and not over(a, p))
    for s in SEEDS:
        starts = sorted(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))
        if not starts:
            continue
        gone = not any(running(a, p, alive) for p in starts)
        if not (a / ('ACCESS_%s.jsonl' % s)).exists():
            lines.append('seed %s: no label opened%s' % (s, ', nothing is spent; the owner says whether it is started again' if gone else ' so far   <- WATCH WITHOUT A BREAK from now on until F_product is sealed'))
            continue
        opened, sealed = rows(a / ('ACCESS_%s.jsonl' % s)) or [{}], journal(a, s)      # there without a whole line: opened as well
        safe = any(x.split('_')[:2] == ['F', 'product'] for x in sealed)
        lines.append('seed %s: label opened %s; sealed: %s%s' % (s, opened[0].get('at', 'time not in the record'), ', '.join(sealed) or 'nothing', '' if safe else '   <- WATCH WITHOUT A BREAK until F_product is sealed'))
        lines.append('seed %s: %s; asked for again %s times' % (s, opened[-1].get('state', 'label files not read to the end so far'), opened[-1].get('read_again', 0)))      # each time is noted at once
        reached += ['F_product_' + s] * safe
        for x in [x for p in starts for x in rows(a / (p.stem[6:] + '.out')) if x.get('state') == 'labels scanned']:
            lines.append('seed %s: windows whose later times are off the grid of 0.1 s by more than 50 ms: %s of %s' % (s, x.get('future_off_the_grid', 'not said'), x.get('windows', 'not said')))
        if gone and not (a / ('HANDED_%s.json' % s)).exists():
            lines.append('seed %s: its process is gone without a hand-over; F_product %s. Give the line of the parent for this seed: it opens no label again, it closes the seed or refuses with attempt_consumed or nothing_to_close (spent)'
                         % (s, 'is sealed, so it is not spent' if safe else 'is not in the journal, so it is probably spent'))
        free = shutil.disk_usage(root).free / 1e9
        codes += [8] * ((free < 1 or not safe and free < 5) and not (a / ('HANDED_%s.json' % s)).exists())
        checks = sorted(a.glob('CHECK_%s_*.json' % s))
        if checks:
            said = read(checks[-1])[0]['out'].splitlines() or ['nothing', 'nothing']
            lines.append('seed %s: %s says first "%s", last "%s"' % (s, checks[-1].name, said[0], said[-1]))
            for x, y in BESIDE.items():
                if any(w.startswith(x) for w in said):
                    once = x.endswith('absent') and any(re.fullmatch(y.split()[0] + r'(_\d+)?', w) for w in sealed)
                    asks = once and y.startswith('F_decision') and not (a / ('HANDED_%s.json' % s)).exists()
                    lines.append('seed %s: %s%s   <- TELL THE OWNER, %s' % (s, y, ', but it was sealed once: look for it in the other folders of this seed, on the spare disk too' if once else '',
                                                                           'a closing would wait for his word' if asks else 'no reason to stop'))
        if (a / ('HANDED_%s.json' % s)).exists():
            h, last = read(a / ('HANDED_%s.json' % s))[0], a / starts[-1].name.replace('START', 'EXIT')
            last = last if last.exists() else None
            spoiled = {re.sub(r'_\d+$', '', y) for y in h.get('changed', [])}        # what the files say now may then not be what they said when they were sealed
            lines += ['seed %s: %s %s   <- TELL THE OWNER, no reason to stop' % (s, y, 'is not the same in two stages, as the files are now' if k == 'differs' and re.sub(r'_\d+$', '', y) in spoiled else w)
                      for k, w in (('differs', 'came out otherwise in the stage given again'), ('changed', 'was damaged or is gone since it was sealed'), ('unlogged', 'has no line in the log of the sealed records'))
                      for y in h.get(k, []) if re.fullmatch(r'F_(gain|pick)(_\d+)?', y)]
            points = {'EXIT rc 0': bool(last) and read(last)[0]['rc'] == 0, 'gate passed': bool(checks) and said[0].endswith('gate passed'), 'F ACCEPTED, C accepted': bool(checks) and said[-1] == 'F ACCEPTED, C accepted',
                      'HANDED acceptance 0, judged none, open empty': h['acceptance'] == 0 and h['judged'] == 'none' and h['open'] == []}
            if last is None:
                argv = [tuple(read(p)[0]['argv']) for p in a.glob('START_%s_*.json' % s)]
                if alive is None or any(x in alive for x in argv) or time.time() - (a / ('HANDED_%s.json' % s)).stat().st_mtime < 60:
                    continue                             # handed over a moment ago, the parent has not written EXIT yet
                lines.append('seed %s: no EXIT, because the parent died while the seed went on; HANDED closed "%s". The owner says whether that stands for it' % (s, h['closed']))
            lines.append('seed %s: %s -> %s' % (s, '; '.join('%s %s' % (k, 'yes' if v else 'NO') for k, v in points.items()), 'the next seed may start' if all(points.values()) else 'THE OWNER HAS RULED ON IT' if s in ruled else 'STOP, REPORT TO THE OWNER, start nothing; what runs goes on, keep watching it'))
            codes += [7] * (not all(points.values()) and s not in ruled)
    for p in sorted(a.glob('HOLD_*.json')):
        h, pin = read(p)
        if not answered(root, p, h, pin) and waiting(a, h['seed'], alive) and not (a / ('HANDED_%s.json' % h['seed'])).exists():
            lines += ['HOLD %s sha256 %s' % (p.name, pin), '  why %s, fault %s, open %s' % (h['state'], json.dumps(h.get('fault', 'none')), h.get('open', 'not said'))] + ['  %s: %s' % (k, h[k]) for k in ('differs', 'counts', 'windows', 'unrecorded') if h.get(k)]
            lines += ['  accept hands over what lies in: %s' % ', '.join(Path(f).name for f in h.get('folders', []))] * ('accept' in h['allowed'])       # with more than two stages 'given again' alone does not say which
            if shutil.disk_usage(root).free < ROOM:
                lines.append('  LESS THAN 5 GB FREE: ANSWER NOTHING, REPORT')
            lines += ['  %s: %s' % (w, 'ONLY THE OWNER, the digest of a label file was refused' if w == 'stage' and refused(h) else WHO[w]) for w in h['allowed']]
            codes.append(3)
    for p in sorted(a.glob('JOINT_step_*.json')):
        lines.append('joint step: %s, acceptance %s%s' % (p.name, read(p)[0].get('acceptance'), '' if joined(p) else '   <- NOT DONE: REPORT; it reads no label, nothing is spent'))
    joint = any(joined(p) for p in a.glob('JOINT_step_*.json'))
    if not runs:
        lines.append('no step is running%s' % ('' if joint else '; the joint step is not done'))
        codes += [6] * (every and parent is False and not joint)
    lines.append('the parent: %s' % {None: 'not asked here', True: 'there', False: 'not there'}[parent])
    spare = None if doc['spare_root'] == 'none' else Path(doc['spare_root'])
    try:
        room = '' if spare is None else ', on the spare disk %.0f GB' % (shutil.disk_usage(spare).free / 1e9)
    except OSError as e:
        room = ', THE SPARE DISK DOES NOT ANSWER (%s): what is sealed there is not in this list; REPORT' % type(e).__name__
    lines.append('free at the run %.0f GB%s' % (shutil.disk_usage(root).free / 1e9, room))
    return lines, [x for x in ORDER if x in codes], reached


def main(root, stay=0, *more):
    root, t0, ask = Path(root), time.time(), ('all' in more, tuple(x for x in more if x != 'all'))
    if not set(ask[1]) <= set(SEEDS):
        raise SystemExit('neither all nor a seed: %s' % (more,))

    def twice():
        x = look(root, *ask)
        if {5, 6} & set(x[1]):                           # the parent may be about to write EXIT
            time.sleep(PARENT_S)
            x = look(root, *ask)
        return x
    lines, codes, reached = twice()
    while not codes and time.time() - t0 < float(stay):
        time.sleep(5)
        lines, codes, now = twice()
        if now != reached:
            break
    code = codes[0] if codes else 0
    print(time.strftime('%F %T'))
    print('\n'.join(lines))
    print('EVENT, exit %d%s: report at once' % (code, ', also %s' % ', '.join(map(str, codes[1:])) if codes[1:] else '') if code else 'nothing to do')
    return code


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
