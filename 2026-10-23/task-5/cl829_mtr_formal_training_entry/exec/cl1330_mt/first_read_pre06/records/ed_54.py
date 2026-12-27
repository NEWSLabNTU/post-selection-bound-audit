"""pre06_54.py and read54.py out of pre06_53.py and read53.py (kept), after the review of 12-25 23:13."""
from pathlib import Path
H = Path(__file__).resolve().parents[1] / 'rehearsal'


def edit(src, dst, pairs):
    t = (H / src).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (src, t.count(a), a)
        t = t.replace(a, b)
    (H / dst).write_text(t, 'utf-8', newline='\n')
    print(dst, len(t.splitlines()), 'lines')


edit('pre06_53.py', 'pre06_54.py', [
    ('"""The run before 06 (mainline', '"""Supersedes pre06_53.py (kept): the pinned list is asked for, a stop that only allows finish gets it, a second go after a stop has its own log.\nThe run before 06 (mainline'),
    ("At a stop the person of this script answers accept where it is allowed, stage once, else end (chain48.answer); every stop is printed and means that this run did not pass.",
     "At a stop the person of this script answers accept or finish where it is allowed, stage once, else end; every stop is printed and means that this run did not pass.\nAfter a stop for an outside reason (a file not readable) go may be given again: parent41.py starts only what has no receipt; the reader then still shows the stop."),
    ('Usage: pre06_53.py make', 'Usage: pre06_54.py make'), ('       pre06_53.py go', '       pre06_54.py go'),
    ("ITEMS = dict(planted='AB', blank='none')\n", "ITEMS = dict(planted='AB', blank='none')\nPINNED = '43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533'\n\n\n" + '''def answer(root, p):
    """chain48.answer with finish: the only thing allowed when the last receipt could not be written."""
    seen, given, holds = set(), set(), []
    while p.poll() is None:
        for h in sorted((root / 'admin').glob('HOLD_*.json')) if (root / 'admin').exists() else ():
            if h.name in seen:
                continue
            try:
                x = json.loads(h.read_bytes())
            except ValueError:
                continue
            seen.add(h.name)
            _, seed, k = h.stem.split('_')
            action = next((a for a in ('accept', 'finish') if a in x['allowed']), 'stage' if 'stage' in x['allowed'] and seed not in given else 'end')
            given |= {seed} if action == 'stage' else set()
            fault = x['fault'] if isinstance(x.get('fault'), dict) else dict(kind=x.get('fault'))
            holds.append([seed, x['state'], fault.get('kind'), fault.get('category'), (fault.get('where') or [])[-3:], action])
            print(time.strftime('%F %T'), 'STOP', json.dumps(holds[-1]), flush=True)
            target = root / 'orders' / h.name.replace('HOLD', 'ORDER')
            target.with_suffix('.part').write_bytes(issue41.wire(dict(seed=int(seed), hold=H(h.read_bytes()), action=action, by='rehearsal')))
            os.replace(target.with_suffix('.part'), target)
        time.sleep(2)
    return holds
'''),
    ("    folder.mkdir(mode=0o700)\n    marks = {}\n", "    name, axis, metres, size_a, push_b = design.split(',')\n    pin = H(issue41.wire(issue41.release41.manifest(HERE.parent / 'code')))\n    assert pin == PINNED, pin\n    folder.mkdir(mode=0o700)\n    marks = {}\n"),
    ("    name, axis, metres, size_a, push_b = design.split(',')\n    told = dict(", "    told = dict("),
    ("programs=H(chain48.issue41.wire(chain48.issue41.release41.manifest(HERE.parent / 'code'))))", "programs=pin)"),
    ("        with open(here / ('parent_%s.txt' % step), 'xb') as out:", "        k = 1 + len(list(here.glob('parent_%s_*.txt' % step)))\n        with open(here / ('parent_%s_%02d.txt' % (step, k)), 'xb') as out:"),
    ("            holds = chain48.answer(here / 'root', p)", "            holds = answer(here / 'root', p)"),
])

edit('read53.py', 'read54.py', [
    ('"""What the run before 06 gave', '"""Supersedes read53.py (kept): the pinned list, the number of windows and the design are asked for; a value that is no number is a fault; the bands are judged first and also when a\nrecord is missing; S acting nowhere does not break it off; repairs the program did by itself are named; W1 without an act and the gain of C-eval are asked, not only printed.\nWhat the run before 06 gave'),
    ('Made-up truths; no label was opened and none is here.', 'Made-up truths; no label was opened and none is here.'),
    ('Usage: read53.py <folder of pre06_53.py> <kept rows of 06> [<file for the numbers, new>]"""', 'What F_pick says beyond its layout, its counts and item 12a in its own header is not worked out again here.\nUsage: read54.py <folder of pre06_54.py> <kept rows of 06> <number of windows> <design> [<file for the numbers, new>]"""'),
    ('def ask(name, seen, want):\n    ok = seen == want\n    BAD.extend([] if ok else [name])', "def ask(name, seen, want):\n    ok = bool(seen == want)\n    BAD.extend([] if ok else ['%s: %s' % (WHO, name)])"),
    ('BAD = []\n', "BAD, WHO = [], 'both'\nPINNED = '43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533'\n"),
    ('    worst = 0.\n', '    worst = [0.]\n'),
    ('        worst = max(worst, float(np.abs(g - table[first[i]:first[i] + size[i]]).max()))\n    return worst, ', '        worst.append(np.abs(g - table[first[i]:first[i] + size[i]]).max())\n    return float(np.max(worst)), '),   # np.max keeps what is no number
    ("print('design', made['design'], '| windows', D.n, '| with a replacement', int((D.L >= 1).sum()))\n",
     "print('design', made['design'], '| windows', D.n, '| with a replacement', int((D.L >= 1).sum()))\nask('the pinned programs', made['programs'], PINNED)\nask('the number of windows', (D.n, made['windows']), (int(sys.argv[3]),) * 2)\nask('the design', made['design'], sys.argv[4])\n"),
    ("for which in ('planted', 'blank'):\n", "for which in ('planted', 'blank'):\n    WHO = which\n"),
    ("    ask('the exits',", "    x = J(admin / 'RELEASE.json')\n    ask('the release: its code, its made-up truth, its windows', (sha256(issue41.wire(x['code'])).hexdigest(), {v['truth']['sha256'] for v in x['labels']['seeds'].values()}, x['counts']['windows']),\n        (PINNED, {made[which]['truth']}, D.n))\n    ask('the exits',"),
    ("    if None in got.values():\n        continue\n    (hp, p), (_, s), (_, x), (hg, g), (hk, k) = (record(got[a]) for a in ('F_product', 'F_statistics', 'F_acted', 'F_gain', 'F_pick'))\n", "    lines = [json.loads(l) for l in (admin / 'STORE_20261006.jsonl').read_text().splitlines()]\n    ask('repairs the program did by itself: folders, records written twice, other events', (len(folders), sorted(l['arm'] for l in lines if '_' in l['arm'] and l['arm'].rsplit('_', 1)[1].isdigit()), sorted({l['event'] for l in lines} - {'sealed'})), (1, [], []))\n    if got['F_product'] is None:\n        ask('F_product is there', False, True)\n        continue\n    hp, p = record(got['F_product'])\n"),
    ("    size = g['replacements'].astype(int)\n", "    numbers[which] = dict(band={w: list(b) for w, b in band.items()})\n    if None in got.values():\n        ask('every record compared here is there', sorted(k for k, v in got.items() if v is None), [])\n        continue\n    (_, s), (_, x), (hg, g), (hk, k) = (record(got[a]) for a in ('F_statistics', 'F_acted', 'F_gain', 'F_pick'))\n    size = g['replacements'].astype(int)\n"),
    ("    ask('replacements of each window as in the menus', bool(np.array_equal(size, [len(m) for m in D.menus])) and len(g['gain']) == size.sum(), True)\n", "    fits = bool(np.array_equal(size, [len(m) for m in D.menus])) and len(g['gain']) == size.sum()\n    ask('replacements of each window as in the menus', fits, True)\n    if not fits:\n        continue\n"),
    ("    ask('F_gain at the place S chose against W1: within 1e-7 mm', bool(len(at) and off.max() <= 1e-7), True)\n    print('        windows compared', len(at), '| largest difference %.2e mm' % off.max(), '| W1 where S did not act, largest', float(np.abs(np.delete(p['W1'], at)).max()))\n",
     "    ask('F_gain at the place S chose against W1: within 1e-7 mm', bool((off <= 1e-7).all()), True)\n    far = float(off.max()) if len(at) else None          # None: S acted in no window, there was nothing to compare\n    print('        windows compared', len(at), '| largest difference', far, 'mm')\n    ask('W1 is zero where S did not act', bool((np.delete(p['W1'], at) == 0).all()), True)\n"),
    ("    print('        replacements', len(g['gain']), '| largest difference %.2e mm' % worst, '| the gain of C-eval itself against F_statistics %.2e mm' % np.abs(ceval - s['baseline']).max())\n",
     "    own = float(np.abs(ceval - s['baseline']).max())\n    ask('the gain of C-eval itself against F_statistics: within 1e-7 mm', own <= 1e-7, True)\n    print('        replacements', len(g['gain']), '| largest difference %.2e mm' % worst, '| of C-eval %.2e mm' % own)\n"),
    ("    numbers[which] = dict(band={w: list(b) for w, b in band.items()}, acted=dict(N6=int(x['N6|F0'].sum()), S=len(at)), gain_at_choice=float(off.max()), gain_all=worst)\n",
     "    numbers[which].update(acted=dict(N6=int(x['N6|F0'].sum()), S=len(at)), gain_at_choice=far, gain_all=worst, gain_ceval=own)\n"),
    ("if len(sys.argv) > 3:\n    with open(sys.argv[3], 'x') as f:", "if len(sys.argv) > 5:\n    with open(sys.argv[5], 'x') as f:"),
    ("import json\nimport sys\nfrom pathlib import Path\n", "import json\nimport sys\nfrom hashlib import sha256\nfrom pathlib import Path\n"),
    ("import common41 as c\n", "import common41 as c\nimport issue41\n"),
])
