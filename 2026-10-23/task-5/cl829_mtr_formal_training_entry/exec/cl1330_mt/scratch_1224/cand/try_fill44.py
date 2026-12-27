"""fill_ruling44.py with made-up rulings: which it takes, which it refuses. Everything is written below a new folder beside this file. No server, no label."""
import json, subprocess, sys
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
C, T5 = R / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json', R.parents[3]
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
pin = H(C)
base = Path(sys.argv[1]); base.mkdir()
now = datetime.now(timezone(timedelta(hours=8)))
f = lambda t: t.strftime('%Y-%m-%d %H:%M')
t0 = f(now - timedelta(minutes=20))
good = '造的批示，只为试填格程序，不是负责人的话。\nMTR WOMD 首读，候选 %s\n%s（UTC+08:00）批，72 小时。\n' % (pin, t0)
def go(name, text, want, at=t0, file='MADE_UP_RULING.txt', typed=None, told=None, out='release.json', enc='utf-8', ruling=None):
    d = base / name; d.mkdir(exist_ok=True)
    p = ruling or d / file
    if ruling is None: p.write_bytes(text.encode(enc))
    x = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(R / 'fill_ruling44.py'), str(C), pin, str(p.parent / (typed or p.name)), told or H(p), at + ', UTC+08:00', str(d / out)], capture_output=True, text=True, encoding='utf-8')
    got = 'taken' if x.returncode == 0 else x.stderr.strip().splitlines()[-1].split(': ')[-1]
    ok = got == want and (x.returncode == 0) == (d / out).exists() if name != 'second_output' else got.startswith(want) or want in x.stderr
    print('%-34s expected %-42s observed %-42s %s' % (name, want, got[:60], 'ok' if ok else 'WRONG'))
    return x, d / out, ok
res = []
x, rel, ok = go('good', good, 'taken'); res.append(ok); print(x.stdout)
a, b = json.loads(C.read_bytes()), json.loads(rel.read_bytes())
print('fields that differ at the top:', sorted(k for k in a if a[k] != b[k]), '| hours', (b['expires_ns'] - b['valid_from_ns']) / 3.6e12)
res.append(sorted(k for k in a if a[k] != b[k]) == ['expires_ns', 'owner_ruling', 'valid_from_ns'])
cases = [('by_file_name', good.replace(pin, C.name), 'taken', {}),
         ('names_no_candidate', good.replace(pin, 'x'), 'ruling_does_not_name_this_candidate', {}),
         ('another_line', good.replace('MTR WOMD', 'NDPNet WOMD'), 'ruling_does_not_say_MTR_WOMD', {}),
         ('other_minute', good, 'time_not_in_the_ruling', dict(at=f(now - timedelta(minutes=21)))),
         ('future', good.replace(t0, f(now + timedelta(hours=1))), 'ruling_in_the_future', dict(at=f(now + timedelta(hours=1)))),
         ('five_days_old', good.replace(t0, f(now - timedelta(days=5))), 'period_is_over', dict(at=f(now - timedelta(days=5)))),
         ('72_hours_old', good.replace(t0, f(now - timedelta(hours=72, minutes=1))), 'period_is_over', dict(at=f(now - timedelta(hours=72, minutes=1)))),
         ('name_in_another_case', good, 'name_of_the_ruling_in_another_case', dict(typed='Made_Up_Ruling.txt')),
         ('name_with_open_mark', good, 'name_of_the_ruling', dict(file='RULING_%s.txt' % json.loads(C.read_bytes())['valid_from_ns'])),
         ('name_in_chinese', good, 'name_of_the_ruling', dict(file='批示.txt')),
         ('name_of_the_lock', good, 'name_of_another_signed_file', dict(file='SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md')),
         ('wrong_digest', good, 'ruling', dict(told='0' * 64))]
for name, text, want, kw in cases:
    res.append(go(name, text, want, **kw)[2])
note = T5 / 'cl_mainline_signatures_20261224/NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md'
res.append(go('the_note_that_approves_nothing', '', 'ruling_does_not_name_this_candidate', ruling=note)[2])
print('__pycache__ in code:', (R / 'code/__pycache__').exists(), '| candidate unchanged:', H(C) == pin)
print('RESULT', 'ALL AS EXPECTED' if all(res) else 'NOT AS EXPECTED', len(res), 'cases')
sys.exit(0 if all(res) else 1)
