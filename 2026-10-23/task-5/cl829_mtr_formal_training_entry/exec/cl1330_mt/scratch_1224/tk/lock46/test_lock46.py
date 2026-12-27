"""fill_lock46.py and fill_ruling44.py one after the other, on made-up texts. Usage: test_lock46.py <candidate>"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
W, T = Path(__file__).resolve().parents[3] / 'first_read_two_kept', Path(__file__).resolve().parent / datetime.now().strftime('%H%M%S')
T.mkdir()
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
cand = Path(sys.argv[1])
d = json.loads(cand.read_bytes())
ls = hashlib.sha256((json.dumps(d['code'], sort_keys=True, separators=(',', ':')) + '\n').encode()).hexdigest()
bad = 0


def run(tool, *a):
    p = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(W / tool), *map(str, a)], capture_output=True, text=True, encoding='utf-8')
    return p.returncode, (p.stderr.strip().splitlines() or p.stdout.strip().splitlines())[-1]


def check(what, seen, asked):
    global bad
    bad += seen != asked
    print('ok  ' if seen == asked else 'FAIL', what, '| observed', seen, '| expected', asked)


def paper(name, text):
    (T / name).write_text(text, 'utf-8', newline='\n')
    return T / name


good = 'made-up paper, MTR WOMD\nprogram list %s\ncandidate %s\n' % (ls, H(cand))
p = paper('PAPER_MADE_UP.md', good)
print('RESULT list', ls)
rc, last = run('fill_lock46.py', cand, H(cand), p, H(p), T / 'c2.json')
check('filled', rc, 0)
e = json.loads((T / 'c2.json').read_bytes())
leaf = lambda x, at='': {k: v for a, b in x.items() for k, v in leaf(b, at + '/' + a).items()} if isinstance(x, dict) else {at: json.dumps(x)}
a, b = leaf(d), leaf(e)
check('only the two fields are other', sorted(k for k in b if a.get(k) != b[k]), ['/science_lock/path', '/science_lock/sha256'])
check('no key more or less', set(a) == set(b), True)
check('path and digest', e['science_lock'], dict(path='/home/thsxw/mtr_womd_first_read_run1/signed/PAPER_MADE_UP.md', sha256=H(p)))
for what, name, text, sha, word in (('another digest told', 'P1.md', good, '0' * 64, 'paper'), ('another program list', 'P2.md', good.replace(ls, '1' * 64), None, 'program_list'),
                                   ('without MTR WOMD', 'P3.md', good.replace('MTR WOMD', 'MTR'), None, 'MTR_WOMD'), ('another candidate', 'P4.md', good.replace(H(cand), '2' * 64), None, 'this_candidate'),
                                   ('an open field', 'P5.md', good + 'TO_BE_FILLED\n', None, 'open_field'), ('the name of the registration page', Path(d['registration']['page']['path']).name, good, None, 'another_signed_file')):
    q = paper(name, text)
    rc, last = run('fill_lock46.py', cand, H(cand), q, sha or H(q), T / 'no.json')
    check(what + ': refused, nothing written', (rc != 0, word in last, (T / 'no.json').exists()), (True, True, False))
rc, last = run('fill_lock46.py', T / 'c2.json', H(T / 'c2.json'), p, H(p), T / 'no.json')
check('a lock already filled: refused', (rc != 0, (T / 'no.json').exists()), (True, False))
now = datetime.now().strftime('%Y-%m-%d %H:%M')
q = paper('RULING_MADE_UP.md', 'made-up ruling, MTR WOMD, %s\ncandidate %s\n' % (now, H(T / 'c2.json')))
rc, last = run('fill_ruling44.py', T / 'c2.json', H(T / 'c2.json'), q, H(q), now + ', UTC+08:00', T / 'release.json')
check('the ruling then fills the rest', (rc, 'TO_BE_FILLED' in (T / 'release.json').read_text('utf-8')), (0, False))
q = paper('RULING_OLD.md', 'made-up ruling, MTR WOMD, %s\ncandidate %s\n' % (now, H(cand)))
rc, last = run('fill_ruling44.py', T / 'c2.json', H(T / 'c2.json'), q, H(q), now + ', UTC+08:00', T / 'no.json')
check('a ruling that names the candidate before: refused', (rc != 0, 'this_candidate' in last, (T / 'no.json').exists()), (True, True, False))
print('checks failed', bad)
