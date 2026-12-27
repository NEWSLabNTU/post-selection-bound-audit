from pathlib import Path
X = Path(__file__).resolve().parent


def change(name, *pairs):
    p = X / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('receive241.py', ("""    size, t0, small = 0, time.time(), 0
""", """    gone = sorted(n for n in want if n not in came or n not in here)
    if gone:
        return dict(name=name, accepted=False, why='missing', missing=len(gone), first=gone[:3])
    size, t0, small = 0, time.time(), 0
"""), ("""    if digest(root / 'LEDGER.jsonl')[0]""", """    if not (root / 'LEDGER.jsonl').is_file() or digest(root / 'LEDGER.jsonl')[0]"""))
change('try_transfer.py', ("import subprocess\nimport sys\n", "import subprocess\nimport sys\nfrom concurrent.futures import ThreadPoolExecutor\n"),
 ("for case, act, rc_want in (", "\n\ndef one(case, act, rc_want):\n    global bad\n    for _ in (0, ):\n        pass\n\n\nCASES = ("),
 ("('room', 'too little room', 7)):\n", "('room', 'too little room', 7))\n\n\ndef one(z):\n    case, act, rc_want = z\n"),
 ("    check(act + ' is refused', res, (rc_want, None))\n", "    why = [json.loads(q.read_bytes()).get('why') for q in (d / 'home/admin').glob('REFUSED_*')]\n    return act + ' is refused', (*res, why), (rc_want, None, dict(missing=['missing'], room=[]).get(case, [None]))\n\n\nwith ThreadPoolExecutor(5) as pool:\n    for z in pool.map(one, CASES):\n        check(*z)\n"))
t = (X / 'try_transfer.py').read_text('utf-8').replace("\n\ndef one(case, act, rc_want):\n    global bad\n    for _ in (0, ):\n        pass\n", "")
(X / 'try_transfer.py').write_text(t, 'utf-8', newline='\n')
