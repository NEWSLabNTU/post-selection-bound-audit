"""check_dev_sup.py = the functions of check_dev_chain.py + the replacements below + the original J1-J5 block; every replacement must match exactly once."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
src = (H.parent / 'tools/check_dev_chain.py').read_text(encoding='utf-8')
assert hashlib.sha256((H.parent / 'tools/check_dev_chain.py').read_bytes()).hexdigest() == '9d7397e486b586ad16c39a617a8bf7be4f4af997bb882d1c5799688f77795dac'


def once(text, a, b):
    assert text.count(a) == 1, (text.count(a), a[:80])
    return text.replace(a, b)


cut = "def join(name, code, root):\n"
head = src[:src.index(cut)]
assert src.count(cut) == 1
head = once(head, '"""Checks of the held-out chain on the development ledgers', '"""Supplement 01 (made by make_sup.py): nothing is applied or joined again, the packages and results of the chain are read.\nChecks of the held-out chain on the development ledgers')
head = once(head, "usage: python -B check_dev_chain.py APPLY_CODE JOIN_R1 JOIN_R2 ROOT ", "usage: python -B check_dev_sup.py APPLY_CODE CHAIN_LOG RESULTS_PKL ROOT ")
head = once(head, "APPLY, JOIN_R1, JOIN_R2, ROOT = ", "APPLY, CHAIN_LOG, KEEP, ROOT = ")
head = once(head, "import json\nimport math\n", "import json\nimport math\nimport pickle\n")
head = once(head, "    out = {}\n    for r in index['windows']:\n        with np.load(Path(world['formal']", "    out, g = {}, np.random.default_rng(20261226)\n    for r in index['windows']:\n        with np.load(Path(world['formal']")
head = once(head, "wrong=t[a, kept[:, 0]].astype(np.float64))\n    return out\n", """wrong=t[a, kept[:, 0]].astype(np.float64),
                                   same=int((kept[:, 0] == top).sum()), n=len(p))
        if s == SYSTEMS[0]:                                               # two faults that are faults on a ledger whose kept list is in the order of the probabilities
            out[r['window_id']].update(second=t[a, kept[:, 1]].astype(np.float64), shuffled=t[a, g.permuted(kept, axis=1)[:, 0]].astype(np.float64))
    return out
""")
head = once(head, "            lines.append((bool(found), 'SELFTEST top1 = kept position 0 is seen', str(found)))\n", """            same, n = (sum(r[k] for r in ledgers[s].values()) for k in ('same', 'n'))
            lines.append((same == n and not found, 'S1 the fault as first written changes nothing on this ledger', 'kept position 0 is the top-1 in %d of %d actions; arrays that differ %s' % (same, n, found)))
            plain = ledgers[s]
            for tag, key, name in (('S2', 'second', 'top1 = kept position 1'), ('S3', 'shuffled', 'top1 = position 0 of a shuffled kept list')):
                ledgers[s] = {w: dict(r, wrong=r[key]) for w, r in plain.items()}
                want = sum(float(np.abs(r[key][0] - r['Y'][0]).max()) > 1e-11 for r in plain.values())
                found = compare(s, reference(s, h, wrong_top1=True), pkg)[0]
                lines.append((found.get('S0', 0) == want > 0, '%s SELFTEST %s is seen' % (tag, name), 'windows whose reference trajectory really changed %d; seen %s' % (want, found)))
            ledgers[s] = plain
""")
a, b = "    check('J1 the second revision leaves", "print('RESULT: %s' % ('PASS' if not failed"
tail = src[src.index("if not failed:\n" + a):]
assert src.count("if not failed:\n" + a) == 1
handoff = next(x for x in src.splitlines(True) if x.startswith('HANDOFF = '))
middle = handoff + '''packages, body = {}, {}
for name in ('good', 'partial', 'edge'):
    packages[name] = ROOT / 'runs' / name / 'package'
    body[name] = json.loads((packages[name] / 'PACKAGE.json').read_bytes())
natural, history = load_history()
ids = sorted(history, key=lambda s: s.encode())
print('%6.0f FACT histories %d windows, %d replaceable' % (time.time() - t0, len(ids), sum(bool(r['L']) for r in history.values())), flush=True)
ledgers = {}
if KEEP.exists():
    results = pickle.loads(KEEP.read_bytes())
else:
    with get_context('fork').Pool(3) as pool:
        results = {r[0]: r[1:] for r in pool.map(seed_job, SYSTEMS, chunksize=1)}
    with open(KEEP, 'xb') as f:
        pickle.dump(results, f)
for s in SYSTEMS:
    for ok, name, detail in results[s][0]:
        print('%6.0f FACT %s %s' % (time.time() - t0, name, detail), flush=True) if ok == 'FACT' else check(name, ok, detail)
order = results[SYSTEMS[0]][3]
check('A7 package order is the ledger order and not the window_id order', order == natural and order != ids)
print('%6.0f FACT waiting for the end of the chain' % (time.time() - t0), flush=True)
for _ in range(600):
    said = CHAIN_LOG.read_text(encoding='utf-8')
    if 'CHAIN_END' in said:
        break
    time.sleep(30)
check('A6 joins run to the end (the line of the chain itself)', ' PASS A6 joins run to the end' in said and 'CHAIN_END' in said)
out1, out2, out3 = (ROOT / 'runs' / x for x in ('join_r1_good', 'join_r2_good', 'join_r2_partial'))
'''
(H / 'check_dev_sup.py').write_bytes((head + middle + tail).encode('utf-8'))
import difflib
(H / 'DIFF_vs_check_dev_chain.diff').write_bytes(''.join(difflib.unified_diff(src.splitlines(True), (head + middle + tail).splitlines(True), 'check_dev_chain.py', 'check_dev_sup.py')).encode('utf-8'))
compile((H / 'check_dev_sup.py').read_text(encoding='utf-8'), 'check_dev_sup.py', 'exec')
print('MADE')
