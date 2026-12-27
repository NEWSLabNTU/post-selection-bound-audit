"""r3 sources from the r2 files by stated replacements.  usage: python -B tools/make_r3_sources.py
build_apply: the L bands of actions.quintiles use the 31-slot cut points 19 / 44 (policy31 l_contract.py) in place of AutoBot's 14-slot 26 / 52.
check_apply: the reference's N6 step keeps its own window's axis, size and band (r2 read the loop's last window, so M2 differed); quintiles and L bands
are compared too; a third world state with thresholds in the middle of the scores makes every gate act on a part of the windows."""
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent.parent
PAIRS = {
    ('tools/build_apply_r2.py', 'tools/build_apply_r3.py'): [
        ("for n in ('mtr_apply.py',", "cuts = files['actions.py'].decode('utf-8')\nif cuts.count('np.searchsorted([26, 52], excess') != 1:\n    raise SystemExit('actions replacement')\n"
         "files['actions.py'] = cuts.replace('np.searchsorted([26, 52], excess', 'np.searchsorted([19, 44], excess').encode('utf-8')      # dev terciles of positive L at 31 slots\n"
         "diff += ''.join(difflib.unified_diff(cuts.splitlines(True), files['actions.py'].decode('utf-8').splitlines(True), 'cl965/actions.py 32d8f449', 'actions.py'))\nfor n in ('mtr_apply.py',"),
        ("(out / 'DIFF_handoff.diff')", "(out / 'DIFF_vs_cl965.diff')")],
    ('tools/check_apply_r2.py', 'tools/check_apply_r3.py'): [
        ("        def step(field):\n", "        def step(field, V=V, size=size, b10=b10):                         # bound now: M2 calls it after the loop\n"),
        ("            bad['donor'] = bad.get('donor', 0) + 1\n", "            bad['donor'] = bad.get('donor', 0) + 1\n        n_cand = history[w]['L']\n"
         "        if a['x_L_band'][e] != (-1 if not n_cand else 0 if n_cand <= 19 else 1 if n_cand <= 44 else 2):\n            bad['L_band'] = bad.get('L_band', 0) + 1\n"),
        ("    return bad, a, order\n", "    p = a['x_P_diff']\n    cut = [float(np.percentile(p[np.isfinite(p)], x)) for x in (20, 40, 60, 80)]\n"
         "    if a['x_quintile'].tolist() != [1 + sum(c < x for c in cut) if math.isfinite(x) else -1 for x in p.tolist()]:\n        bad['quintile'] = 1\n    return bad, a, order\n"),
        ("pkg = packages['good']\norder = None\n", '''def patched(path, changes):
    """The stand-in handoff with a few numbers replaced: same layout, its own digests."""
    data = Path(path).read_bytes()
    size = struct.unpack_from('<Q', data, 8)[0]
    meta, blob = json.loads(data[16:16 + size].decode('ascii')), bytearray(data[16 + size:])
    for a in meta['arrays']:
        if a['key'] in changes:
            blob[a['offset']:a['offset'] + a['nbytes']] = np.full(a['shape'], changes.pop(a['key']), dtype=a['dtype']).tobytes()
    assert not changes
    meta['blob_sha256'] = hashlib.sha256(bytes(blob)).hexdigest()
    text = json.dumps(meta, sort_keys=True, separators=(',', ':')).encode('ascii')
    assert len(text) <= size
    return data[:16] + text.ljust(size) + bytes(blob)


# thresholds inside the score ranges of the good run: every gate acts on a part of the windows
partial = json.loads(Path(world['cases']['good']['config']).read_bytes())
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
order = None
'''),
        ('''for s in SYSTEMS:
    h = parse_handoff(ROOT / 'fit' / ('HANDOFF_%d.bin' % s))
    ref = reference(s, h)
    bad, a, order = compare(s, ref, pkg)
    check('A3 A4 A5 seed %d equals the window-by-window reference' % s, not bad, str(bad))
    short = body['good']['unavailable'][str(s)]
''', '''REFERENCE = {}
for state, s in [(x, s) for x in ('good', 'partial') for s in SYSTEMS]:
    pkg = packages[state]
    h = parse_handoff(ROOT / 'fit' / (HANDOFF[state] % s))
    ref = REFERENCE[state, s] = reference(s, h)
    bad, a, order = compare(s, ref, pkg)
    check('A3 A4 A5 %s seed %d equals the window-by-window reference' % (state, s), not bad, str(bad))
    short = body[state]['unavailable'][str(s)]
'''),
        ("    check('A3 seed %d unavailable arms' % s,", "    check('A3 %s seed %d unavailable arms' % (state, s),"),
        ("    print('FACT', s, json.dumps(counts),", "    print('FACT', state, s, json.dumps(counts),"),
        ("        acted_total[k] = acted_total.get(k, 0) + (0 < v < len(ids))\n    if s == SYSTEMS[0]:",
         "        acted_total[k] = acted_total.get(k, 0) + (state == 'partial' and 0 < v < sum(history[w]['L'] > 0 for w in ids))\n    if state == 'partial' and s == SYSTEMS[0]:"),
        ("check('A3 some seed has both acting and abstaining windows in every arm', all(acted_total[k] > 0 for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system')), str(acted_total))",
         "check('A3 partial: some replaceable windows act and some abstain, all seeds', all(acted_total[k] == 3 for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system', 'x_M2_acted')), str(acted_total))"),
        ('''rc, out, reason = join('join_good', pkg)
check('A6 join runs to the end on the package', rc == 0, 'rc %d %s' % (rc, reason))
if rc == 0:
''', '''for state in ('good', 'partial'):
    rc, out, reason = join('join_' + state, packages[state])
    check('A6 %s: join runs to the end on the package' % state, rc == 0, 'rc %d %s' % (rc, reason))
    if rc:
        continue
'''),
        ("        ref = reference(s, parse_handoff(ROOT / 'fit' / ('HANDOFF_%d.bin' % s)))\n        with np.load(out", "        ref = REFERENCE[state, s]\n        with np.load(out"),
        ("    check('A6 window losses of the joined arms equal the reference', worst < 1e-8,", "    check('A6 %s: window losses of the joined arms equal the reference' % state, worst < 1e-8,"),
        ("def sorted_windows(root):\n", "pkg = packages['good']\n\n\ndef sorted_windows(root):\n")],
    ('tools/make_rehearsal_apply_241_r2.py', 'tools/make_rehearsal_apply_241_r3.py'): [
        ("'check_apply.py': (H / 'tools/check_apply_r2.py').read_bytes()}", "'check_apply.py': (H / 'tools/check_apply_r3.py').read_bytes(), 'check_cuts.py': (H / 'tools/check_cuts.py').read_bytes()}"),
        ("echo CACHE $CI\n", "echo CACHE $CI\nnice -n 19 $PY -B pack/check_cuts.py pack/code /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features $FM\n")],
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
