"""receive241_r4.py from r3: inside a piece too, one file at a time with a rest after each, so that the writing of a piece is no burst of a minute."""
from pathlib import Path
X = Path(__file__).resolve().parent
t = (X / 'receive241_r3.py').read_text('utf-8')
for a, b in (("""Supersedes receive241_r2.py (kept): LIMIT slows the second reading too, because it reads the disk that other programs work on; it goes on where that one
stopped.\"\"\"""", """Supersedes receive241_r3.py (kept): LIMIT is kept from file to file inside a piece too; r3 wrote a piece in one go and rested afterwards, and S5 waited for the
disk meanwhile. It goes on where that one stopped.\"\"\""""),
("""def room(need):
""", """def calm(name, rows):
    \"\"\"The same as the four at a time, with a rest after each file while LIMIT says so.\"\"\"
    got = {}
    for size, n in rows:
        t0 = time.time()
        got[n] = take(shared / name / n, home / name / n, size)
        settle(home / name / n)
        if limit():
            time.sleep(max(0, size / 1e6 / limit() - (time.time() - t0)))
    return got


def room(need):
"""),
("""                    with ThreadPoolExecutor(4) as pool:
                        got = dict(zip([b for _, b in rows], pool.map(lambda r: take(shared / name / r[1], home / name / r[1], r[0]), rows)))
                        list(pool.map(lambda r: settle(home / name / r[1]), rows))
""", """                    if limit():
                        got = calm(name, rows)
                    else:
                        with ThreadPoolExecutor(4) as pool:
                            got = dict(zip([b for _, b in rows], pool.map(lambda r: take(shared / name / r[1], home / name / r[1], r[0]), rows)))
                            list(pool.map(lambda r: settle(home / name / r[1]), rows))
""")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
with open(X / 'receive241_r4.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
s = (X / 'try_transfer_r3.py').read_text('utf-8')
n = s.count('receive241_r3')
with open(X / 'try_transfer_r4.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(s.replace('receive241_r3', 'receive241_r4'))
print('names replaced in the try', n)
