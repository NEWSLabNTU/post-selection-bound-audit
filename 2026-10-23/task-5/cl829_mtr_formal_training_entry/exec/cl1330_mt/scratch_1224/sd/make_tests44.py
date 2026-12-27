"""donor_try44, with_without44 and one_passes45 out of their first forms, which stay as they were run. What two readers found missing is asked for now."""
from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal'


def make(old, new, pairs):
    t = (R / old).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (old, t.count(a), a)
        t = t.replace(a, b)
    (R / new).write_text(t, 'utf-8', newline='\n')
    print(new, len(pairs), 'places')


make('donor_try43.py', 'donor_try44.py', [
    ('"""The column Sdonor_choice of F_statistics (owner, 2026-12-24 22:42), on a finished made-up run. Test only.\n',
     '"""The column Sdonor_choice of F_statistics (owner, 2026-12-24 22:42), on a finished made-up run. Test only. Supersedes donor_try43.py (kept): the header explains the column,\n'
     'the first of equal bests is asked for, every window is asked for and not only those that act, every act has to refuse the next index, and the exit record is compared key by key.\n'),
    ('  meaning  the donor of each window, the replacement it is best served by and the gain that gives, worked out here once more from the definitions: the stored\n           index has to be that replacement, and the gain that of the stored total. The column one place on, or that of S, must not fit\n',
     '  meaning  the donor of each window; among the replacements of the donor the one with the largest predicted gain for the window itself, that is with the predicted residual of the\n'
     '           RECEIVING window; and the gain it gives, worked out here once more from the definitions: the stored index has to be that replacement, the first of equal ones, and\n'
     '           the gain that of the stored total. The column one place on, or that of S, must not fit\n'),
    ('Usage: donor_try43.py', 'Usage: donor_try44.py'),
    ("    check('%d F_statistics: the header differs in the list of arrays only, which has one more at its end' % seed,\n          ([k for k in set(h) | set(g) if h.get(k) != g.get(k)], h['arrays'][:-1] == g['arrays'], h['arrays'][-1]), (['arrays'], True, [NEW, [len(v['baseline'])]]))\n",
     "    check('%d F_statistics: the header differs in the list of arrays, which has one more at its end, and in one sentence more about it' % seed,\n"
     "          (sorted(k for k in set(h) | set(g) if h.get(k) != g.get(k)), h['arrays'][:-1] == g['arrays'], h['arrays'][-1], h['arms'].startswith(g['arms'] + '; Sdonor_choice = ')),\n"
     "          (['arms', 'arrays'], True, [NEW, [len(v['baseline'])]], True))\n"),
    ("    at, gain, score, ties, best, wrong = [], [], [], 0, 0, {'the next index': 0, 'the column of S': 0}\n    for i in np.flatnonzero(v[NEW] >= 0):\n        d, c = mine[i], chosen[int(dev.fold[i])]\n",
     "    at, gain, ties, best, wrong, asked = [], [], 0, 0, {'the next index': 0, 'the column of S': 0}, {'the next index': 0, 'the column of S': 0}\n    should = []\n    for i in np.flatnonzero(mine >= 0):\n        d, c = mine[i], chosen[int(dev.fold[i])]\n"),
    ("        guess, j = long(prior) - long(move + prior), int(v[NEW][i])\n        ties += int((guess > guess.max() - 1e-9).sum() > 1)\n        best += j == int(np.argmax(guess)) or guess[j] > guess.max() - 1e-9\n",
     "        guess, j = long(prior) - long(move + prior), int(v[NEW][i])\n"
     "        if dev.repl[i] and guess.max() > K.fields31.back(c['tau']):\n            should.append(int(i))\n        if j < 0:\n            continue\n"
     "        ties += int((guess > guess.max() - 1e-9).sum() > 1)\n        best += j == int(np.flatnonzero(guess > guess.max() - 1e-9)[0])\n"),
    ("        at.append(i), gain.append(abs(real[j] - told)), score.append(guess[j] > K.fields31.back(c['tau']))\n        wrong['the next index'] += abs(real[(j + 1) % len(real)] - told) > 1e-9\n        s = int(v['S_choice'][i])\n        wrong['the column of S'] += not 0 <= s < len(real) or abs(real[s] - told) > 1e-9\n",
     "        at.append(int(i)), gain.append(abs(real[j] - told))\n        s = int(v['S_choice'][i])\n"
     "        for name, other in (('the next index', (j + 1) % len(real)), ('the column of S', s)):\n            if 0 <= other < len(real) and np.abs(move[other] - move[j]).max() > 0:      # another replacement, not the same one twice\n"
     "                asked[name] += 1\n                wrong[name] += bool(abs(real[other] - told) > 1e-9)\n"),
    ("    check('%d the stored index is the best replacement of the donor, its score is above the threshold, and its gain is that of the stored total' % seed,\n          (best, sum(score), sum(x < 1e-9 for x in gain)), (len(at),) * 3)\n",
     "    print('       %d another index has a gain to compare in' % seed, asked, 'windows and does not fit in', wrong)\n    ALL.update(seen=ALL['seen'] + len(at), ties=ALL['ties'] + ties, S=ALL['S'] + asked['the column of S'])\n"
     "    check('%d the windows with an index are exactly those whose best predicted gain is above the threshold of the fold' % seed, at, should)\n"
     "    check('%d the stored index is the first of the best replacements of the donor, and its gain is that of the stored total' % seed, (best, sum(x < 1e-9 for x in gain)), (len(at),) * 2)\n"),
    ("    check('%d another column does not fit' % seed, {k: x > 0 for k, x in wrong.items()}, {k: len(at) > 0 for k in wrong})\n",
     "    check('%d no other index fits, in any window that has one' % seed, wrong, asked)\n"),
    ("LOG, NEW = [], 'Sdonor_choice'\n", "LOG, NEW, ALL = [], 'Sdonor_choice', dict(seen=0, ties=0, S=0)\n"),
    ("    # The fit gives no such choice: two tries,",
     "    v = dict(v0, **{NEW: np.where(v0[NEW] >= 0, 0, -1.)})\n    x = folder()\n    (x / 'F_statistics').write_bytes(D.canon(h0) + b''.join(w.astype('<f8').tobytes() for w in v.values()))\n"
     "    print('       %d what the acceptance cannot see, as its text says: every act put to the first replacement ->' % seed, K.verdict(x)[:2])\n"
     "    # The fit gives no such choice: two tries,"),
    ("print('       the exit records differ in', [k for k in x if x[k] != y.get(k)])\n", "check('the exit records differ in the time only', sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k)), ['at_ns'])\n"),
    ("print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))\n", "check('the three seeds together: S_donor acts somewhere, and the column of S has a gain to compare somewhere', (ALL['seen'] > 0, ALL['S'] > 0), (True, True))\nprint('       windows with an equal best, all seeds', ALL['ties'])\nprint('checks=%d failed=%d' % (len(LOG), LOG.count(False)))\n"),
])
make('with_without43.py', 'with_without44.py', [
    ('column more. A run whose', 'column more and one sentence more in its header, and the files of the joint step with the same bytes but the time in the exit record. Supersedes\nwith_without43.py (kept). A run whose'),
    ('Usage: with_without43.py', 'Usage: with_without44.py'),
    ("new, old, *runs = sys.argv[1:]\n", "def joint(root):\n    \"\"\"The files of the last joint step, the time taken out of the exit record.\"\"\"\n    steps = sorted((root / 'admin').glob('JOINT_step_*.json'))\n    if not steps:\n        return None\n"
     "    got = {p.name: p.read_bytes() for p in Path(J(steps[-1])['folder']).iterdir()}\n    x = json.loads(got.pop('MTR_F_EXIT.json'))\n    need(x.pop('at_ns') > 0, 'exit_record')\n    return dict(got, exit=x)\n\n\n"
     "new, old, *runs = sys.argv[1:]\nneed(runs, 'no_run_named')\n"),
    ("import check_records42 as K\n", "import check_records42 as K\nfrom store41 import need\n"),
    ("more.append(([k for k in set(h) | set(g) if h.get(k) != g.get(k)],", "more.append((sorted(k for k in set(h) | set(g) if h.get(k) != g.get(k)),"),
    ("h['arrays'][:-1] == g['arrays']))\n", "h['arrays'][:-1] == g['arrays'] and h['arms'].startswith(g['arms'] + '; Sdonor_choice = ')))\n"),
    ("(['arrays'], [NEW], [], True)", "(['arms', 'arrays'], [NEW], [], True)"),
    ("for m in more) and all(same_head)\n", "for m in more) and all(same_head)\n    x, y = joint(Path(new) / run / 'root'), joint(Path(old) / run / 'root')\n    ok = ok and x == y\n"),
    ("'seeds that did not pass', same_head", "'| seeds that did not pass', same_head, '| joint files', len(x or {}), 'the same', x == y"),
])
make('one_passes44.py', 'one_passes45.py', [
    ('gate and 06 does. Supersedes one_passes43.py (kept): there', 'gate and 06 does. Supersedes one_passes44.py (kept), which printed what it now asks for, and one_passes43.py (kept): there'),
    ('Usage: one_passes44.py set', 'Usage: one_passes45.py set'), ('one_passes44.py prepare', 'one_passes45.py prepare'),
    ('one_passes44.py run <folder> <windows> [prelabel <seed> ... joint]   a new made-up release on that set, then parent41.py step by step; default all', 'one_passes45.py run <folder> <windows>                           a new made-up release on that set, then parent41.py with "all"'),
    ("def told(root, codes, steps):", "def told(root, codes, steps, n):"),
    ("    if codes != [0] * len(steps) or steps != ['all']:\n        return bad\n", "    if bad:\n        return bad\n"),
    ("        check('%d records accepted once more, C' % s, (code, f, state), (0 if good else 3, [], 'accepted' if good else 'not there') if good else (code, [], state))\n",
     "        check('%d records accepted once more' % s, (code, f, state, c), (0, [], 'accepted' if good else 'not due', []))\n        check('%d windows' % s, ', %d windows,' % n in line, True)\n"
     "        check('%d hand-over' % s, J(admin / ('HANDED_%d.json' % s))['acceptance'], 0)\n"),
    ("        check('%d the column of the owner' % s, 'Sdonor_choice' in v, good)\n",
     "        check('%d the column of the owner' % s, 'Sdonor_choice' in v, good)\n        check('%d records of C and what the joint step needs' % s, ('C_product' in names, 'F_product' in names, names.count('F_statistics')), (good, True, 1))\n"
     "        print('      ', s, 'S_donor acted in', int((v['Sdonor_choice'] >= 0).sum()) if good else 'no window asked', 'windows')\n"),
    ("    print('       rows of the main table'", "    check('acceptance of the joint step with one seed that passed', d['acceptance'], 2)\n    check('seeds the main table names', sorted({w for r in rows for w in r if w in map(str, SEEDS)}), [str(PASSES)])\n    print('       rows of the main table'"),
    ("        steps = more or ['all']\n", "        steps = ['all']\n"), ("told(root, codes, steps)\n", "told(root, codes, steps, int(n))\n")])
