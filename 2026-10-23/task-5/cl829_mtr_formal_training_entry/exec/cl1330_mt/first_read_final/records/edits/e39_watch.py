"""Edit 39, after the check of the two texts (21 findings on the watch): the look comes back with 7 no more once the owner has ruled on a seed; a death is no longer hidden behind 7;
what runs without a parent, a chain that stopped between two steps, room for an answer, the spare disk, what a closing said, how a seed ended. The answering tool refuses an answer
without room, owner's words used before, and an accept on a STATE before the closing has asked for it. The program of the read (code/) is not touched."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
p = R / 'watch/look41.py'; t = p.read_text('utf-8')


def put(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:80])
    t = t.replace(a, b)


put('''"""The watch of the first read. Reads the folder admin/ of the run and the list of processes, nothing else: no record, no ledger, no label. It writes nothing.
Usage, on the host of the run: <python> -B -s look41.py <root of the run> [<seconds to stay and look again every 5>]
''', '''"""The watch of the first read. Reads admin/ and orders/ of the run, the journal of the seals on the spare disk, the free space and the list of processes, nothing
else: no record, no ledger, no label. It writes nothing. It must not lie in the folder of the program: one more file there and every later start is refused.
Usage, on the host of the run: <python> -B -s look41.py <root of the run> [<seconds to stay and look again every 5> [all] [<seed> ...]]
  all     the parent was started with 'all': it is an event when no step runs, no parent is there and the joint step is not done
  <seed>  the owner has ruled on the four points of this seed; that they do not all hold is still printed and is no event any more
''')
put('''     5   a step has no EXIT, its process is not there and its seed is not handed over
''', '''     5   a step has no EXIT, its process is not there and its seed is not handed over
     6   only with 'all': the chain has stopped between two steps; what the parent said stands where it was started
''')
put('''Of several the first in the order 3, 8, 7, 5, 4 is given; all are printed.''', '''Of several the first in the order 3, 8, 5, 4, 7, 6 is given; all are printed.''')
put('''SEEDS = ('20261006', '20261007', '20261008')
PARENT_S = 15
''', '''SEEDS = ('20261006', '20261007', '20261008')
PARENT_S = 15
ORDER = (3, 8, 5, 4, 7, 6)
SAID = ('state', 'category', 'rc', 'open', 'changed', 'unlogged', 'passed_over', 'differs', 'hold', 'order')      # of a step's own words: states and names, no reading


def words(p):
    """The last two lines a step printed, as far as they are states, names and digests."""
    return [json.dumps({k: x[k] for k in SAID if k in x}, ensure_ascii=False) for x in rows(p)[-2:]]


def journal(a, s):
    """What is sealed, on both disks; each disk carries its own journal."""
    d = read(a / 'RELEASE.json')[0]
    spare = None if d['spare_root'] == 'none' else Path(d['spare_root']) / d['run']
    return [x['arm'] for f in (a, spare) if f for x in rows(f / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']
''')
put('''def look(root):
    """(what to print, exit code, what is reached so far)"""
    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
    read(a / 'RELEASE.json')                             # not the folder of a run: this look fails, it does not say that all is well
''', '''def look(root, every=False, ruled=()):
    """(what to print, all codes in their order, what is reached so far)"""
    a, lines, codes, reached, alive, runs = root / 'admin', [], [], [], processes(), False
    doc, pin = read(a / 'RELEASE.json')                  # not the folder of a run: this look fails, it does not say that all is well
    parent = None if alive is None else any(pin in x and any(Path(e).name == 'parent41.py' for e in x) for x in alive)
''')
put('''            later = a / ('EXIT_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))
            codes += [4] * (e['rc'] != 0 and not later.with_name(later.name.replace('EXIT', 'START')).exists())
''', '''            if e['rc'] != 0 and not (a / ('START_%s_%02d.json' % (name[:-3], int(name[-2:]) + 1))).exists():
                lines += ['  it said ' + w for w in words(a / (name + '.out'))]
                codes += [4] * (not (a / ('HANDED_%s.json' % name[:-3])).exists())       # handed over: the four points speak of it
''')
put('''            codes += [5] * (there is False and not out.exists() and not over(a, p))
''', '''            runs = runs or there is not False
            codes += [5] * (there is False and not out.exists() and not over(a, p))
''')
put('''        opened = rows(a / ('ACCESS_%s.jsonl' % s))
        if not opened:
            continue
        sealed = [x['arm'] for x in rows(a / ('STORE_%s.jsonl' % s)) if x['event'] == 'sealed']
''', '''        starts = sorted(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))
        if not starts:
            continue
        gone = (a / starts[-1].name.replace('START', 'EXIT')).exists() or alive is not None and tuple(read(starts[-1])[0]['argv']) not in alive
        if not (a / ('ACCESS_%s.jsonl' % s)).exists():
            lines.append('seed %s: no label opened%s' % (s, ', nothing is spent; the owner says whether it is started again' if gone else ' so far   <- WATCH WITHOUT A BREAK from now on until F_product is sealed'))
            continue
        opened, sealed = rows(a / ('ACCESS_%s.jsonl' % s)) or [{}], journal(a, s)      # there without a whole line: opened as well
''')
put('''        reached += ['F_product_' + s] * safe
''', '''        reached += ['F_product_' + s] * safe
        for x in [x for p in starts for x in rows(a / (p.stem[6:] + '.out')) if x.get('state') == 'labels scanned']:
            lines.append('seed %s: windows whose later times are off the grid of 0.1 s by more than 50 ms: %s of %s' % (s, x.get('future_off_the_grid', 'not said'), x.get('windows', 'not said')))
        if gone and not (a / ('HANDED_%s.json' % s)).exists():
            lines.append('seed %s: its process is gone without a hand-over; F_product %s. Give the line of the parent for this seed: it opens no label again, it closes the seed or refuses with attempt_consumed (spent)'
                         % (s, 'is sealed, so it is not spent' if safe else 'is not in the journal, so it is probably spent'))
''')
put('''else 'STOP, REPORT TO THE OWNER, start nothing'))
            codes += [7] * (not all(points.values()))
''', '''else 'THE OWNER HAS RULED ON IT' if s in ruled else 'STOP, REPORT TO THE OWNER, start nothing; what runs goes on, keep watching it'))
            codes += [7] * (not all(points.values()) and s not in ruled)
''')
put('''            lines += ['HOLD %s sha256 %s' % (p.name, pin), '  why %s, fault %s, open %s' % (h['state'], json.dumps(h.get('fault', 'none')), h.get('open', 'not said'))] + ['  %s: %s' % (k, h[k]) for k in ('differs', 'counts') if h.get(k)]
''', '''            lines += ['HOLD %s sha256 %s' % (p.name, pin), '  why %s, fault %s, open %s' % (h['state'], json.dumps(h.get('fault', 'none')), h.get('open', 'not said'))] + ['  %s: %s' % (k, h[k]) for k in ('differs', 'counts', 'windows', 'unrecorded') if h.get(k)]
            if shutil.disk_usage(root).free < ROOM:
                lines.append('  LESS THAN 5 GB FREE: ANSWER NOTHING, REPORT')
''')
put('''PARENT_S = 15
ORDER''', '''PARENT_S, ROOM = 15, 5e9
ORDER''')
put('''    lines.append('free at the run %.0f GB' % (shutil.disk_usage(root).free / 1e9))
    return lines, next((x for x in (3, 8, 7, 5, 4) if x in codes), 0), reached
''', '''    joint = any(a.glob('JOINT_step_*.json'))
    if not runs:
        lines.append('no step is running%s' % ('' if joint else '; the joint step is not done'))
        codes += [6] * (every and parent is False and not joint)
    lines.append('the parent: %s' % {None: 'not asked here', True: 'there', False: 'not there'}[parent])
    spare = None if doc['spare_root'] == 'none' else Path(doc['spare_root'])
    lines.append('free at the run %.0f GB%s' % (shutil.disk_usage(root).free / 1e9, ', on the spare disk %.0f GB' % (shutil.disk_usage(spare).free / 1e9) if spare and spare.exists() else ', the spare disk is not there' * bool(spare)))
    return lines, [x for x in ORDER if x in codes], reached
''')
put('''def main(root, stay=0):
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
''', '''def main(root, stay=0, *more):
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
''')
put('''    print('EVENT, exit %d: report at once' % code if code else 'nothing to do')
''', '''    print('EVENT, exit %d%s: report at once' % (code, ', also %s' % ', '.join(map(str, codes[1:])) if codes[1:] else '') if code else 'nothing to do')
''')
put('''    sys.exit(main(*sys.argv[1:3]))''', '''    sys.exit(main(*sys.argv[1:]))''')
p.write_text(t, 'utf-8', newline='\n')

p = R / 'watch/answer41.py'; t = p.read_text('utf-8')
put('''<file with the owner's own words, naming the seed>    the hand-over after a death: the last STATE
It refuses:''', '''<file with the owner's own words, naming the seed>    the hand-over after a death: the last STATE,
                                                         only after the line of the parent for this seed was given and asked for it
The owner's words must hold the eight digits of the seed and the English word. Each question needs words of its own: a file used before is refused, so save the
words with the time they were said. Like look41.py this file must not lie in the folder of the program.
It refuses: stage or finish by the session with less than 5 GB free;''')
put('''import json
import sys
''', '''import json
import shutil
import sys
''')
put('''        need(not (root / 'admin' / ('HANDED_%s.json' % seed)).exists(), 'handed_already')
''', '''        need(not (root / 'admin' / ('HANDED_%s.json' % seed)).exists(), 'handed_already')
        asked = [y for p in (root / 'admin').glob('START_%s_*.json' % seed) if json.loads(p.read_bytes())['argv'][-1] == 'close' for y in said_by(root / 'admin' / (p.stem[6:] + '.out'))]
        need(sha256(b).hexdigest() in asked, 'give_the_line_of_the_parent_for_this_seed_first')       # the order is taken once; on a STATE nobody asked for it would be lost
''')
put('''    need(word not in ('accept', 'end') or who == 'owner', 'only_the_owner')
''', '''    need(word not in ('accept', 'end') or who == 'owner', 'only_the_owner')
    need(who == 'owner' or word not in ('stage', 'finish') or shutil.disk_usage(root).free >= 5e9, 'less_than_5_GB_free_answer_nothing_report')
''')
put('''        by = 'owner, own words sha256 ' + sha256(said).hexdigest()
''', '''        by = 'owner, own words sha256 ' + sha256(said).hexdigest()
        need(all(json.loads(p.read_bytes()).get('by') != by for p in (root / 'orders').glob('ORDER_*.json')), 'these_words_answered_another_question_ask_again')
''')
put('''def main(root, name, word, who, words=None):
''', '''def said_by(p):
    """The digests of the states a closing asked a person about."""
    out = []
    for x in p.read_bytes().split(b'\\n')[:-1] if p.exists() else ():
        try:
            out.append(json.loads(x).get('hold'))
        except ValueError:
            pass
    return out


def main(root, name, word, who, words=None):
''')
p.write_text(t, 'utf-8', newline='\n')
print('done')
