"""check_apply r4 from r3 by stated replacements.  usage: python -B tools/make_r4_checker.py
r3 put each threshold exactly on one window's score, where the last bit of the score decides.  r4 keeps that state as `edge` and shows that the only gates
that differ from the reference belong to windows whose score is the threshold; the state `partial` takes thresholds halfway between two neighbouring scores
and must agree everywhere."""
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent.parent
PAIRS = {
    ('tools/check_apply_r3.py', 'tools/check_apply_r4.py'): [
        ("    bad = {}\n    for e, w in enumerate(order):\n", "    bad = {}\n    DIFFER.clear()\n    for e, w in enumerate(order):\n"),
        ("            if a[k][e] != o[k]:\n", "            if a[k][e] != o[k]:\n                DIFFER.setdefault(k, []).append(e)\n"),
        ("def compare(s, ref, pkg):\n", "DIFFER = {}                       # windows behind each differing decision of the last comparison\n\n\ndef compare(s, ref, pkg):\n"),
        ('''partial = json.loads(Path(world['cases']['good']['config']).read_bytes())
for s, (q6, qs, q1) in zip(SYSTEMS, ((0.5, 0.6, 0.75), (0.3, 0.5, 0.6), (0.8, 0.2, None))):
    with np.load(packages['good'] / ('system_%d.npz' % s)) as z:
        n6, sw = (np.sort(z[k][np.isfinite(z[k])]) for k in ('x_N6_score', 'x_S_score'))
    changes = {'s.tau': sw[int(qs * len(sw))]}
    changes.update({k: n6[int(q6 * len(n6))] for k in ('n6.tau', 'm1.ref_n6_tau', 'm2.ref_n6_tau')})
    if q1:
        changes['n6_1se.tau'] = n6[int(q1 * len(n6))]
    data = patched(ROOT / 'fit' / ('HANDOFF_%d.bin' % s), changes)
    receipt = dict(json.loads((ROOT / 'fit' / ('RECEIPT_%d.json' % s)).read_bytes()), handoff_sha256=hashlib.sha256(data).hexdigest())
    (ROOT / 'fit' / ('PARTIAL_%d.bin' % s)).write_bytes(data)
    json_new(ROOT / 'fit' / ('PARTIAL_RECEIPT_%d.json' % s), receipt)
    partial['systems'][str(s)].update({k: dict(path=str(ROOT / 'fit' / f), sha256=file_sha(ROOT / 'fit' / f)) for k, f in (('handoff', 'PARTIAL_%d.bin' % s), ('receipt', 'PARTIAL_RECEIPT_%d.json' % s))})
json_new(ROOT / 'configs/partial.json', partial)
world['cases']['partial'] = dict(config=str(ROOT / 'configs/partial.json'), sha256=file_sha(ROOT / 'configs/partial.json'))
rc, reason, made, out = run('partial')
check('run partial', rc == 0 and made, 'rc %d %s' % (rc, reason))
packages['partial'] = out / 'package'
body['partial'] = json.loads((packages['partial'] / 'PACKAGE.json').read_bytes())
HANDOFF = dict(good='HANDOFF_%d.bin', partial='PARTIAL_%d.bin')
''', '''for state, shift in (('partial', 1), ('edge', 0)):
    cfg = json.loads(Path(world['cases']['good']['config']).read_bytes())
    for s, (q6, qs, q1) in zip(SYSTEMS, ((0.5, 0.6, 0.75), (0.3, 0.5, 0.6), (0.8, 0.2, None))):
        with np.load(packages['good'] / ('system_%d.npz' % s)) as z:
            n6, sw = (np.sort(z[k][np.isfinite(z[k])]) for k in ('x_N6_score', 'x_S_score'))
        at = lambda v, q: (v[int(q * len(v))] + v[int(q * len(v)) + shift]) / 2
        assert not shift or min(np.diff(v)[int(q * len(v))] for v, q in ((n6, q6), (sw, qs))) > 1e-6
        changes = {'s.tau': at(sw, qs)}
        changes.update({k: at(n6, q6) for k in ('n6.tau', 'm1.ref_n6_tau', 'm2.ref_n6_tau')})
        if q1:
            changes['n6_1se.tau'] = at(n6, q1)
        data = patched(ROOT / 'fit' / ('HANDOFF_%d.bin' % s), changes)
        receipt = dict(json.loads((ROOT / 'fit' / ('RECEIPT_%d.json' % s)).read_bytes()), handoff_sha256=hashlib.sha256(data).hexdigest())
        (ROOT / 'fit' / ('%s_%d.bin' % (state, s))).write_bytes(data)
        json_new(ROOT / 'fit' / ('%s_receipt_%d.json' % (state, s)), receipt)
        cfg['systems'][str(s)].update({k: dict(path=str(ROOT / 'fit' / f), sha256=file_sha(ROOT / 'fit' / f)) for k, f in (('handoff', '%s_%d.bin' % (state, s)), ('receipt', '%s_receipt_%d.json' % (state, s)))})
    path = ROOT / 'configs' / (state + '.json')
    json_new(path, cfg)
    world['cases'][state] = dict(config=str(path), sha256=file_sha(path))
    rc, reason, made, out = run(state)
    check('run ' + state, rc == 0 and made, 'rc %d %s' % (rc, reason))
    packages[state] = out / 'package'
    body[state] = json.loads((packages[state] / 'PACKAGE.json').read_bytes())
HANDOFF = dict(good='HANDOFF_%d.bin', partial='partial_%d.bin', edge='edge_%d.bin')
'''),
        ("check('A3 partial: some replaceable windows act", '''for s in SYSTEMS:
    h = parse_handoff(ROOT / 'fit' / (HANDOFF['edge'] % s))
    _, a, _ = compare(s, reference(s, h), packages['edge'])
    gaps = [abs(a[score][e] - h[tau][0]) for gate, score, tau in (('N6_acted', 'x_N6_score', 'n6.tau'), ('S_acted', 'x_S_score', 's.tau')) for e in DIFFER.get(gate, [])]
    check('A3 edge seed %d: gates differ only where the score is the threshold' % s, all(g == 0.0 for g in gaps), '%d such windows' % len(gaps))
check('A3 partial: some replaceable windows act''')],
    ('tools/make_rehearsal_apply_241_r3.py', 'tools/make_rehearsal_apply_241_r4.py'): [("tools/check_apply_r3.py", "tools/check_apply_r4.py")],
}
for (src, dst), pairs in PAIRS.items():
    text = (H / src).read_text(encoding='utf-8')
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit('%s: %d times: %s' % (src, text.count(old), old[:80]))
        text = text.replace(old, new)
    with (H / dst).open('xb') as f:
        f.write(text.encode('utf-8'))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), dst)
