"""Attacks on fill_ruling43.py: made-up rulings and copies below fill/, outputs below fill/. Each case is a process of its own, as a person would give it."""
import hashlib, json, os, shutil, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent
T5 = Path('D:/Codex/2026-10-23/task-5')
R = T5 / 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'
CAND = R / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json'
F = HERE / 'fill'
for old in F.iterdir():
    if old.is_file(): old.unlink()
h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
TPE = timezone(timedelta(hours=8))
now = datetime.now(TPE)
good = (now - timedelta(minutes=30)).strftime('%Y-%m-%d %H:%M')
n = 0
def run(what, text, at, name=None, told=None, cand=CAND, cpin=None, out=None, path=None, enc='utf-8'):
    global n
    n += 1
    p = path or F / (name or 'OWNER_RULING_%02d.txt' % n)
    if path is None and text is not None: p.write_bytes(text.encode(enc) if isinstance(text, str) else text)
    o = out or F / ('OUT_%02d.json' % n)
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(R / 'fill_ruling43.py'), str(cand), cpin or h(cand), str(p), told or h(p), at, str(o)], capture_output=True, text=True, encoding='utf-8')
    last = (r.stdout if r.returncode == 0 else r.stderr).strip().split('\n')
    print('%02d %-62s rc %d %s' % (n, what, r.returncode, last[0] if r.returncode == 0 else last[-1][:140]))
    return o, p
z = ', UTC+08:00'
print('now', now.isoformat(), 'good time', good)
o1, p1 = run('the plain case', '批准 MTR WOMD 首读。\n%s\n' % good, good + z)
d = json.loads(o1.read_bytes())
c = json.loads(CAND.read_bytes())
print('   changed:', sorted(k for k in d if d[k] != c[k]), 'hours', (d['expires_ns'] - d['valid_from_ns']) / 3.6e12, 'start', datetime.fromtimestamp(d['valid_from_ns'] / 1e9, TPE), '| own reckoning equal', d['valid_from_ns'] == int((datetime.strptime(good, '%Y-%m-%d %H:%M') - datetime(1970, 1, 1)).total_seconds() - 8 * 3600) * 10**9)
print('   canonical', (json.dumps(d, sort_keys=True, separators=(',', ':')) + '\n').encode() == o1.read_bytes(), 'mode 0600 cannot be shown on Windows; bits', oct(os.stat(o1).st_mode & 0o777))
print('--- how the time is written')
g = datetime.strptime(good, '%Y-%m-%d %H:%M')
run('ruling with seconds, minute given', '批准。%s:37\n' % good, good + z)
run('ruling with seconds, seconds given', '批准。%s:37\n' % good, good + ':37' + z)
run('ruling: 2026 年 12 月 24 日 15:07', '批准。%d 年 %d 月 %d 日 %s\n' % (g.year, g.month, g.day, good[11:]), good + z)
run('ruling: 2026/12/24 15:07', '批准。%s\n' % good.replace('-', '/'), good + z)
run('ruling: 2026-12-24T15:07', '批准。%s\n' % good.replace(' ', 'T'), good + z)
run('ruling: two spaces', '批准。%s\n' % good.replace(' ', '  '), good + z)
run('ruling: full-width colon', '批准。%s\n' % good.replace(':', '：'), good + z)
run('ruling: 12-24 15:07 without the year', '批准。%s\n' % good[5:], good + z)
run('argument without the zone', '批准。%s\n' % good, good)
run('argument UTC+8', '批准。%s\n' % good, good + ', UTC+8')
run('argument UTC+00:00', '批准。%s\n' % good, good + ', UTC+00:00')
utc = (now - timedelta(minutes=30)).astimezone(timezone.utc).strftime('%Y-%m-%d %H:%M')
o, _ = run('RULING SAYS UTC, given as UTC+08:00', '批准。%s UTC\n' % utc, utc + z)
if o.exists(): print('   true start', (now - timedelta(minutes=30)).isoformat()[:16], 'written start', datetime.fromtimestamp(json.loads(o.read_bytes())['valid_from_ns'] / 1e9, TPE).isoformat()[:16])
run('time that is another one in the ruling (what it answers)', '答 2026-12-24 13:54 的说明。批准。%s\n' % good, '2026-12-24 13:54' + z)
run('a ruling five days old', '批准。2026-12-19 10:00\n', '2026-12-19 10:00' + z)
fut = (now + timedelta(minutes=5)).strftime('%Y-%m-%d %H:%M')
run('five minutes in the future', '批准。%s\n' % fut, fut + z)
run('24:00', '批准。2026-12-23 24:00\n', '2026-12-23 24:00' + z)
run('no time in the ruling', '批准 MTR WOMD 首读。\n', good + z)
run('gbk ruling', '批准。%s\n' % good, good + z, enc='gbk')
run('utf-8 with a byte order mark, CR LF', ('\ufeff批准。%s\r\n' % good), good + z)
print('--- what the ruling says')
run('says 48 hours', '批准，放行期 48 小时。%s\n' % good, good + z)
run('says NOT approved', '首读先不批。%s\n' % good, good + z)
run('is for NDPNet', '批准 NDPNet WOMD 首读。%s\n' % good, good + z)
note = T5 / 'cl_mainline_signatures_20261224/NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md'
o_note, _ = run('THE NOTE that says neither read is approved', None, '2026-12-24 13:54' + z, path=note)
rec = note.with_name('SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md')
run('the signature record of the lock', None, '2026-12-24 13:53' + z, path=rec)
lock = T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md'
run('the lock file itself', None, '2026-12-24 13:40' + z, path=lock)
print('--- names')
run('chinese name', '批准。%s\n' % good, good + z, name='首读批示.txt')
run('name with a space', '批准。%s\n' % good, good + z, name='OWNER RULING.txt')
run('name with TBD in it', '批准。%s\n' % good, good + z, name='OWNER_TBD.txt')
run('other text under the name of the lock', '批准。%s\n' % good, good + z, name=lock.name)
(F / 'OWNER_Case.txt').write_bytes(('批准。%s\n' % good).encode())
o_case, _ = run('typed in another case than on the disk', None, good + z, path=F / 'owner_CASE.TXT')
if o_case.exists(): print('   path written:', json.loads(o_case.read_bytes())['owner_ruling']['path'].rsplit('/', 1)[1], '| on the disk:', [x for x in os.listdir(F) if x.lower() == 'owner_case.txt'])
print('--- digests, second use, output')
run('wrong digest of the ruling', '批准。%s\n' % good, good + z, told='ab' * 32)
run('upper-case digest', '批准。%s\n' % good, good + z, told=h(p1).upper(), name='OWNER_UP.txt')
run('wrong digest of the candidate', '批准。%s\n' % good, good + z, cpin='ab' * 32)
run('the draft in place of the candidate', '批准。%s\n' % good, good + z, cand=R / 'RELEASE_DRAFT_MTR_WOMD_20261224.json')
run('a release already filled', '批准。%s\n' % good, good + z, cand=o1)
run('output exists', '批准。%s\n' % good, good + z, out=o1)
o2, _ = run('SAME CANDIDATE, SECOND RULING, new output', '再批一次。%s\n' % (now - timedelta(minutes=3)).strftime('%Y-%m-%d %H:%M'), (now - timedelta(minutes=3)).strftime('%Y-%m-%d %H:%M') + z)
print('   two releases of one candidate:', h(o1)[:12], h(o2)[:12] if o2.exists() else '-')
t = json.loads(CAND.read_bytes()); t['science']['tolerance'] = [1.0, 1.0]
bad = F / 'CHANGED_CANDIDATE.json'; bad.write_bytes((json.dumps(t, sort_keys=True, separators=(',', ':')) + '\n').encode())
run('another candidate, tolerance 1.0, with its own digest', '批准。%s\n' % good, good + z, cand=bad)
print('candidate unchanged', h(CAND) == 'e48c8e657875786fce57af34934bfaa6a355b3fb7a4cee74a825c8c1a4c3fc7f', 'pycache in code', (R / 'code/__pycache__').exists())
