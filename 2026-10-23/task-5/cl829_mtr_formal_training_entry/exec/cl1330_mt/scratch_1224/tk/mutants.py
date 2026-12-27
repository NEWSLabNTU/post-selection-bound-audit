"""kept_try50.py against check_records42.py and kept43.py with one condition taken out at a time: each time the test has to fail. Usage: mutants.py <folder with code and rehearsal> <base of a run> <new folder> <number> ..."""
import shutil
import subprocess
import sys
from pathlib import Path
N, B, OUT = (Path(x).resolve() for x in sys.argv[1:4])
C, K = 'check_records42.py', 'kept43.py'
CASES = [
    ('as it is', C, '', ''),
    ('W1 not compared', C, "    if off.any():\n        bad.append(who + 'in %d of %d windows where S acted", "    if False:\n        bad.append(who + 'in %d of %d windows where S acted"),
    ('below 0 not looked at', C, "    if (left < -eps).any() or (abs(left - own)", "    if (abs(left - own)"),
    ('bound of the shift not looked at', C, "(left < -eps).any() or (abs(left - own) > h['largest_shift_mm'] + eps).any()", "(left < -eps).any()"),
    ('F_gain counts not looked at', C, "    if not np.array_equal(v['replacements'], size) or h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):", "    if not np.array_equal(v['replacements'], size):"),
    ('a winner without a draw not looked at', C, " or (x[d == 0] != -1).any():", ":"),
    ('F_pick counts not looked at', C, "    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or h['item_12a']", "    if h['item_12a']"),
    ('mean of item 12a not looked at', C, " or h['item_12a'] != dict(windows=drawn, same_mean=drawn):", ":"),
    ('draws of F_projection not compared', C, "    elif q[0]['document']['donor_sequence']['draws'] != d.sum():", "    elif False:"),
    ('unreadable refuses again', C, "            except Exception as e:                       # the disk does not give this one file back\n", "            except ZeroDivisionError as e:\n"),
    ('the last of equal winners', K, "            k = D.argmax(1)\n", "            k = D.shape[1] - 1 - D[:, ::-1].argmax(1)\n"),
]
for i in map(int, sys.argv[4:]):
    name, file, a, b = CASES[i]
    here = OUT / ('m%02d' % i)
    for x in ('code', 'rehearsal'):
        shutil.copytree(N / x, here / x)
    if a:
        p = here / 'code' / file
        t = p.read_bytes().decode('utf-8')
        assert t.count(a) == 1, (name, t.count(a))
        p.write_bytes(t.replace(a, b).encode('utf-8'))
    q = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(here / 'rehearsal/kept_try50.py'), str(B / 'varied_ppp'), str(B / 'plain_01/root'), str(here / 'out')], capture_output=True)
    said = q.stdout.decode('utf-8').splitlines()
    print('%s | %s | rc %d | %s | %s' % ('ok  ' if (q.returncode != 0) == bool(a) else 'FAIL', name, q.returncode, said[-1] if said else q.stderr.decode()[-200:], [x[5:90] for x in said if x.startswith('FAIL')][:2]), flush=True)
