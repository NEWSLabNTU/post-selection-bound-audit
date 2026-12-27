"""One condition taken out at a time: each time the test named with it has to fail. Supersedes mutants_r2.py (kept). Usage: mutants_r3.py <folder with code, rehearsal> <base of a run> <new folder> <number> ..."""
import shutil
import subprocess
import sys
from pathlib import Path
N, B, OUT = (Path(x).resolve() for x in sys.argv[1:4])
C, K, S = 'check_records42.py', 'kept43.py', 'seed41.py'
CASES = [
    ('as it is', C, '', ''),
    ('W1 not compared', C, "    if off.any():\n        bad.append(who + 'its gain at", "    if False:\n        bad.append(who + 'its gain at"),
    ('below 0 not looked at', C, "    if (left < -eps).any() or (abs(left - own)", "    if (abs(left - own)"),
    ('bound of the shift not looked at', C, "(left < -eps).any() or (abs(left - own) > h['largest_shift_mm'] + eps).any()", "(left < -eps).any()"),
    ('sizes of F_gain not looked at', C, "    if not np.array_equal(v['replacements'], size) or h['counts']", "    if h['counts']"),
    ('F_gain replaceable not looked at', C, "h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):", "h['counts']['replacements'] != int(size.sum()):"),
    ('F_gain replacements not looked at', C, "h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):", "h['counts']['replaceable'] != int((size > 0).sum()):"),
    ('twenty columns not asked for', C, "    if x.shape != (len(f), 20) or not np.isin(d, (0, 20)).all():", "    if not np.isin(d, (0, 20)).all():"),
    ('0 or 20 draws not asked for', C, "    if x.shape != (len(f), 20) or not np.isin(d, (0, 20)).all():", "    if x.shape != (len(f), 20):"),
    ('whole places not asked for', C, "    if (x != np.floor(x)).any() or (x < -1).any()", "    if (x < -1).any()"),
    ('places below -1 taken', C, " or (x < -1).any() or (x >= size[:, None]).any()", " or (x >= size[:, None]).any()"),
    ('places beyond the menu taken', C, " or (x >= size[:, None]).any()", ""),
    ('a winner without a draw not looked at', C, " or (x[d == 0] != -1).any():", ":"),
    ('F_pick replaceable not looked at', C, "    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or", "    if h['counts']['empty_pool'] != len(f) - drawn or"),
    ('F_pick empty_pool not looked at', C, "    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or", "    if h['counts']['replaceable'] != int((size > 0).sum()) or"),
    ('windows of item 12a not looked at', C, " or h['item_12a'] != dict(windows=drawn, same_mean=drawn):", " or h['item_12a']['same_mean'] != drawn:"),
    ('mean of item 12a not looked at', C, " or h['item_12a'] != dict(windows=drawn, same_mean=drawn):", " or h['item_12a']['windows'] != drawn:"),
    ('draws of F_projection not compared', C, "    elif q[0]['document']['donor_sequence']['draws'] != d.sum():", "    elif False:"),
    ('unreadable refuses again', C, "            except Exception as e:                       # the disk does not give this one file back\n", "            except ZeroDivisionError as e:\n"),
    ('the entry asked for first', C, "if not re.fullmatch(r'(F|C|F_decision|F_gain|F_pick|%s)(_\\d+)?' % '|'.join(ALL), p.name) and p.is_file()})", "if p.is_file() and not re.fullmatch(r'(F|C|F_decision|F_gain|F_pick|%s)(_\\d+)?' % '|'.join(ALL), p.name)})"),
    ('gate not compared', C, "    if any(x is not None and x[0]['gate'] != h['gate'] for x in map(got.get, ('F_product', 'F_statistics', 'F_acted'))):\n        bad.append(who + 'another gate than the other records')\n    if h['gate']['pass']:\n        window_list(who, h, ids, bad)\n    return", "    if h['gate']['pass']:\n        window_list(who, h, ids, bad)\n    return"),
    ('window list not compared', C, "    if h['gate']['pass']:\n        window_list(who, h, ids, bad)\n    return h['gate']['pass']", "    return h['gate']['pass']"),
    ('the last of equal winners', K, "            k = D.argmax(1)\n", "            k = D.shape[1] - 1 - D[:, ::-1].argmax(1)\n"),
    ('a gain of 0 wins', K, "np.where(top > 0, k, -1)", "np.where(top >= 0, k, -1)"),
    ('the closing asks about the three', S, " if weighs(x.get(a) or ())}", " if x.get(a)}", 'beside_gone'),
    ('which F is handed over is not said', S, " if state == 'F_differs' or self.differs else {}))", " if state == 'F_differs' else {}))", 'beside_again'),
    ('always said to be the F sealed first', S, " if number_of_stage(Path(first[0])) == 1 else 'given again')", " if True else 'given again')", 'beside_again'),
    ('F_decision decides nothing, as in the rounds before', S, "BOTH = ('F_gain', 'F_pick') ", "BOTH = ('F_gain', 'F_pick', 'F_decision') ", 'beside_gone'),
    ('the three decide which stage counts', S, "    return {a for a in arms if re.sub(r'_\\d+$', '', a) not in BOTH}\n", "    return {*arms}\n", 'beside_dies'),
]
for i in map(int, sys.argv[4:]):
    name, file, a, b, *case = CASES[i]
    here = OUT / ('m%02d' % i)
    for x in ('code', 'rehearsal'):
        shutil.copytree(N / x, here / x)
    if a:
        p = here / 'code' / file
        t = p.read_bytes().decode('utf-8')
        assert t.count(a) == 1, (name, t.count(a))
        p.write_bytes(t.replace(a, b).encode('utf-8'))
    line = [str(here / 'rehearsal/run41.py'), str(B), *case] if file == S else [str(here / 'rehearsal/kept_try52.py'), str(B / 'varied_ppp'), str(B / 'plain_01/root'), str(here / 'out')]
    q = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', *line], capture_output=True)
    said = q.stdout.decode('utf-8').splitlines()
    print('%s | %s | rc %d | %s | %s' % ('ok  ' if (q.returncode != 0) == bool(a) else 'FAIL', name, q.returncode, said[-1] if said else q.stderr.decode()[-200:], [x[5:100] for x in said if x.startswith('FAIL')][:2]), flush=True)
print('cases', len(CASES))
