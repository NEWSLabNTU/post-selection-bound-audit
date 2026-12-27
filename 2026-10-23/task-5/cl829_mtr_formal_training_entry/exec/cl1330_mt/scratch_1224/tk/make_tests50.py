"""kept_try50.py out of kept_try49.py, with_without50.py out of with_without49.py; the first two stay. Usage: make_tests50.py <rehearsal folder>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])


def make(old, new, pairs):
    t = (R / old).read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (old, t.count(a), a[:100])
        t = t.replace(a, b)
    with open(R / new, 'wb') as f:
        f.write(t.encode('utf-8'))


make('kept_try49.py', 'kept_try50.py', [
    ('"""F_gain and F_pick (mainline', '"""Supersedes kept_try49.py (kept), which asked only that a spoiled record is named and not by which words. F_gain and F_pick (mainline'),
    ("  spoiled records given to check_records42.py: named in a HELD line as NOT TO BE USED or absent, and the exit code stays\nUsage: kept_try49.py",
     "  spoiled records given to check_records42.py: named in a HELD line as NOT TO BE USED or absent, by the condition that is meant to see it, and the exit code stays; a file the\n"
     "  disk does not give back too. Of equal winners the first; S that acted nowhere; nothing to compare with\nUsage: kept_try50.py"),
    ("from pathlib import Path\n\nimport numpy", "from pathlib import Path\nfrom types import SimpleNamespace as NS\n\nimport numpy"),
    ("import direct41 as D\nfrom fit29 import cl298_core, independent\n", "import direct41 as D\nimport kept43\nfrom fit29 import cl240_core, cl298_core, independent\n"),
    ("    fakes(seed, there, h, g, hp, p)\n\n\ndef fakes(seed, there, h0, g0, hp0, p0):\n", "    fakes(seed, there, h, g, hp, p, st, pr)\n\n\ndef fakes(seed, there, h0, g0, hp0, p0, st, pr):\n"),
    ("    rolled = np.concatenate(", "    acted, eps = np.flatnonzero(st[1]['S_choice'] >= 0), pr[0]['eps']\n"
     "    chosen = int(first[acted[0]] + st[1]['S_choice'][acted[0]])\n    still = np.flatnonzero((size > 0) & (st[1]['S_choice'] < 0))\n"
     "    none = np.flatnonzero(p0['draws'] == 0)\n    rolled = np.concatenate("),
    ("    changes = {\n        ('F_gain', 'absent'): None, ('F_pick', 'absent'): None,\n        ('F_gain', 'each menu moved by one place'): dict(gain=rolled),\n",
     "    W1, SHIFT, SIZE = 'its gain at the place S chose is not W1', 'an error behind C-eval below 0, or further', 'the numbers of replacements are not those'\n"
     "    PLACE, COUNT, MEAN = 'a place that the menu of its window does not have', 'counts, or windows in which the mean', 'other draws than item 12a'\n"
     "    changes = {\n        ('F_gain', 'absent', 'it was not kept'): None, ('F_pick', 'absent', 'it was not kept'): None,\n        ('F_gain', 'cannot be read', 'not readable, OSError'): 'disk', ('F_pick', 'cannot be read', 'not readable, OSError'): 'disk',\n"
     "        ('F_gain', 'each menu moved by one place', W1): dict(gain=rolled),\n        ('F_gain', 'one gain at a place S chose moved by ten tolerances', W1): dict(gain=one(g0['gain'], chosen, g0['gain'][chosen] + 10 * eps)),\n"
     "        ('F_gain', 'a gain where S did not act moved by more than twice the largest shift', SHIFT): dict(gain=one(g0['gain'], first[still[0]], g0['gain'][first[still[0]]] - 2 * h0['largest_shift_mm'] - 1)),\n"
     "        ('F_gain', 'an error 1 mm below 0 behind C-eval, and a shift told so large that it allows anything', SHIFT): 'below',\n"
     "        ('F_gain', 'another count in the header', SIZE): 'gains', ('F_pick', 'another count in the header', COUNT): 'picks',\n"
     "        ('F_pick', 'a window without a donor told as drawn, and the header with it', MEAN): 'drawn',\n"),
    ("('F_gain', 'one value short'):", "('F_gain', 'one value short', 'arrays, gain'):"),
    ("('F_gain', 'one value no number'):", "('F_gain', 'one value no number', 'arrays, gain'):"),
    ("('F_gain', 'an error below 0 behind C-eval'):", "('F_gain', 'an error below 0 behind C-eval', SHIFT):"),
    ("one more for the next'):", "one more for the next', SIZE):"),
    ("        ('F_gain', 'another gate'): 'gate', ('F_pick', 'another gate'): 'gate',\n        ('F_gain', 'another order of the windows'): 'order', ('F_pick', 'another order of the windows'): 'order',\n",
     "        ('F_gain', 'another gate', 'another gate than'): 'gate', ('F_pick', 'another gate', 'another gate than'): 'gate',\n        ('F_gain', 'another order of the windows', 'window'): 'order', ('F_pick', 'another order of the windows', 'window'): 'order',\n"),
    ("'a place that the menu does not have'):", "'a place that the menu does not have', PLACE):"), ("'not a whole number'):", "'not a whole number', PLACE):"), ("'less than -1'):", "'less than -1', PLACE):"),
    ("'nineteen draws'):", "'nineteen draws', 'twenty draws per window, or none'):"), ("'one window told as without a donor'):", "'one window told as without a donor', PLACE):"),
    ("'the mean of item 12a not found again in one window'):", "'the mean of item 12a not found again in one window', COUNT):"),
    ("    for (arm, name), change in changes.items():\n", "    if not len(none):\n        changes = {k: x for k, x in changes.items() if x != 'drawn'}\n        print('       no window without a donor in this seed: one case less')\n    for (arm, name, words), change in changes.items():\n"),
    ("        if change is not None:\n", "        if change == 'disk':\n            shutil.copy(there[arm], x / arm)\n        elif change is not None:\n"),
    ("            elif change == 'mean':\n", "            elif change == 'gains':\n                h['counts']['replacements'] += 1\n            elif change == 'picks':\n                h['counts']['replaceable'] += 1\n"
     "            elif change == 'below':\n                h['largest_shift_mm'] = 1e9\n                v['gain'][first[still[0]]] = pr[1]['errors'][still[0]] - st[1]['baseline'][still[0]] + 1\n"
     "            elif change == 'drawn':\n                v['draws'][none[0]] = 20\n                h['counts']['empty_pool'] -= 1\n                h['item_12a'] = {k: n + 1 for k, n in h['item_12a'].items()}\n            elif change == 'mean':\n"),
    ("        code, f, held = judge(x)\n", "        right = Path.read_bytes\n\n        def broken(p, at=x / arm):\n            if p == at:\n                raise OSError(5, 'made-up')\n            return right(p)\n        if change == 'disk':\n            Path.read_bytes = broken\n"
     "        try:\n            code, f, held = judge(x)\n        finally:\n            Path.read_bytes = right\n"),
    ("(code, f, len(said) > 0, len(said) == len(held)), (0, [], True, True))\n        print('      ', said[:3])\n",
     "(code, f, any(words in q for q in said), len(said) == len(held)), (0, [], True, True))\n        print('      ', said[:3])\n"
     "    for arm in ('F_product', 'F_statistics'):\n        code, f, held = judge(folder(arm))\n        check('%d without %s: refused for that, and F_gain is only said to be compared with nothing' % (seed, arm), (code, arm + ': absent' in f, [q for q in held if 'F_gain' in q]),\n"
     "              (1, True, ['F_gain: its values are compared with nothing, F_product or F_statistics is not there']))\n"
     "    code, f, held = judge(folder('F_projection'))\n    check('%d without F_projection: refused for that, and of F_pick only that its draws are compared with nothing' % seed, (code, f, held),\n"
     "          (1, ['F_projection: absent'], ['F_pick: its number of draws is compared with nothing, F_projection is not there']))\n"
     "    s = K.Seed([there['F'].parent, *{p.parent for p in there.values()} - {there['F'].parent}])\n    s.formal()\n    bad, held, still = [], [], (s.got['F_statistics'][0], dict(s.got['F_statistics'][1], S_choice=np.full(len(size), -1.)))\n"
     "    K.every_gain(h0, g0, dict(s.got, F_statistics=still), s.ids, s.rows, bad, held)\n    check('%d S that acted in no window: it is said that no value is compared with W1' % seed, (bad, held), ([], ['F_gain: S acted in no window, so no value is compared with W1']))\n\n\n"
     "def equal_ones():\n    \"\"\"A menu in which three replacements have one path and that path wins: the first of them. A replacement with the path of S0: never.\"\"\"\n"
     "    t = np.arange(30) / 10.\n    s0, good, poor = np.stack([10 * t, 0 * t], 1), np.stack([10 * t, .02 * t], 1), np.stack([10 * t, -.03 * t], 1)\n"
     "    kind = np.array([cl240_core.A_S0, cl240_core.A_DEL] + [cl240_core.A_REP] * 6)\n    Y = np.stack([s0, poor, s0, poor, good, poor, good, good])\n"
     "    E = np.stack([s0 * 0 + [0, .1], s0 * 0 + [0, -.2], s0 * 0 + [0, .4]])                       # S0 minus truth: the pseudo-truth of a donor lies on the other side\n"
     "    right, kept43.head = kept43.head, lambda *a: ({}, True)\n    try:\n"
     "        z = NS(placebo=({('swap', 'donor'): np.zeros(3)}, [[1] * 10 + [2] * 10, [], []]), fixed_menu=[('a',), ('b',), ('c',)])\n"
     "        _, v = kept43.picks(None, z, dict(E=E, acts={0: dict(Y=Y, kind=kind)}))\n    finally:\n        kept43.head = right\n"
     "    want = []\n    for d in [1] * 10 + [2] * 10:\n        y = s0 - E[d] * (loss(s0, s0 - E[0]) / loss(s0, s0 - E[d]))\n        gain = [loss(s0, y) - loss(q, y) for q in Y[2:]]\n        want.append(float(gain.index(max(gain))) if max(gain) > 0 else -1.)\n"
     "    check('of equal winners the first', (v['pick'][0].tolist(), v['pick'][1:].tolist(), v['draws'].tolist(), sorted(set(want))), (want, [[-1.] * 20] * 2, [20., 0., 0.], [1., 2.]))\n"),
    ("for seed in D.SEEDS:\n    seed_try(seed)\n", "equal_ones()\nfor seed in D.SEEDS:\n    seed_try(seed)\n")])
make('with_without49.py', 'with_without50.py', [
    ("Supersedes with_without46.py (kept) for the change of 2026-12-25.\n", "Supersedes with_without49.py (kept), which did not ask for both of them in every seed.\n--but: which of them a seed is known not to have, as 20261007:F_gain,20261008:F_pick; that it has none of these is asked too.\n"),
    ("Usage: with_without49.py [--spoiled] <base", "Usage: with_without50.py [--spoiled] [--but <seed>:<record>,...] <base"),
    ("spoiled = sys.argv[1] == '--spoiled'\nnew, old, *runs = sys.argv[1 + spoiled:]\n", "given = sys.argv[1:]\nspoiled = given[0] == '--spoiled'\ngiven = given[spoiled:]\nlacking = set()\nif given[0] == '--but':\n    lacking, given = {tuple(x.split(':')) for x in given[1].split(',')}, given[2:]\nnew, old, *runs = given\n"),
    ("    differ = sorted(", "    both = {(s, NEW.fullmatch(n)[1]) for s, _, n in set(a) - set(b) if NEW.fullmatch(n)} == {(s, k) for s, *_ in b for k in ('gain', 'pick') if (s, 'F_' + k) not in lacking}\n    differ = sorted("),
    ("and bool(more) and all(", "and bool(more) and both and all(")])
