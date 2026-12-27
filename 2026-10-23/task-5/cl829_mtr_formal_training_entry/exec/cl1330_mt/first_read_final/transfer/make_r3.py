"""Writes receive241_r3.py: the second reading of a ledger obeys LIMIT too, file by file; the reading speed counts only the time spent reading."""
from pathlib import Path
X = Path(__file__).resolve().parent
t = (X / 'receive241_r2.py').read_text('utf-8')


def put(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)


put('''Supersedes receive241.py (kept): four files at a time, and the files of a piece are synced together at its end; it goes on where that one stopped."""''',
    '''Supersedes receive241_r2.py (kept): LIMIT slows the second reading too, because it reads the disk that other programs work on; it goes on where that one
stopped."""''')
put('receive241_r2.py <plan.json>', 'receive241_r3.py <plan.json>')
put('''    size, t0, small = 0, time.time(), 0
    for n, h in sorted(want.items()):
        d, k = digest(base / n)
        size += k
''', '''    size, used, small = 0, 0., 0
    for n, h in sorted(want.items()):
        t0 = time.time()
        d, k = digest(base / n)
        size, spent = size + k, time.time() - t0
        used += spent
        if limit():
            time.sleep(max(0, k / 1e6 / limit() - spent))
''')
put('''    used = time.time() - t0
    extra = ''', '''    extra = ''')
(X / 'receive241_r3.py').write_text(t, 'utf-8', newline='\n')
u = (X / 'try_transfer_r2.py').read_text('utf-8')
assert 'receive241_r2.py' in u
(X / 'try_transfer_r3.py').write_text(u.replace('receive241_r2.py', 'receive241_r3.py').replace('try_transfer_r2', 'try_transfer_r3').replace('receive_r2', 'receive_r3'), 'utf-8', newline='\n')
print('written')
