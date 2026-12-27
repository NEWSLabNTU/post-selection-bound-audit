"""Research 11: unpack the fetched compare.json (digest checked) and print the reading table of the twelve replays.
Usage: python -B read243_01.py <stdout of fetch243_01.sh> <output folder>"""
import base64, gzip, hashlib, json, sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])
files, name = {}, None
for line in src.read_text(encoding='utf-8', errors='replace').splitlines():
    if line.startswith('FILE '):
        _, name, want = line.split(); body = []
    elif line.startswith('END ') and name:
        b = gzip.decompress(base64.b64decode(''.join(body)))
        got = hashlib.sha256(b).hexdigest()
        if got != want: sys.exit(f'DIGEST {name} {got} {want}')
        files[name] = b; print('UNPACKED', name, len(b), got); name = None
    elif name: body.append(line.strip())
out.mkdir(exist_ok=True)
for n, b in files.items():
    p = out / n
    if p.exists():
        if p.read_bytes() != b: sys.exit(f'EXISTS {p}')
    else: p.write_bytes(b)
d = json.loads(files['compare.json'])
print('VERDICT', d['verdict'])
for s in d['shards']:
    print('####', s['name'], s['product'], 'rows', s['rows_compared'], s['verdict'], 'anomalous rows', len(s['anomalous_rows']))
    kinds = {}
    for pair, g in s['groups'].items():
        rows = [r['pairs'][pair] for r in s['anomalous_rows']]
        a, rest, ctl, oth = len(rows), g['rest_of_anomalous_window'], g['control_window'], g['other_windows']
        e = dict(pair=pair, odd_other=sum(not p['same_first_choice'] for p in rows), odd_1e3=sum(p['d60_mm'] > 1 for p in rows), odd_max=max(p['d60_mm'] for p in rows), odd_min=min(p['d60_mm'] for p in rows), odd_d30=max(p['d30_mm'] for p in rows), odd_units=max(p['score_units'] for p in rows),
                 win_other=sum(not p['same_first_choice'] for p in rows) + rest['other_first_choice'], win_1e3=sum(p['d60_mm'] > 1 for p in rows) + rest['over_1e3'], win_max=max(max(p['d60_mm'] for p in rows), rest['max_d60_mm']), win_rows=a + rest['rows'],
                 ctl_rows=ctl['rows'], ctl_max=ctl['max_d60_mm'], ctl_other=ctl['other_first_choice'], ctl_units=ctl['max_score_units'], oth_rows=oth['rows'], oth_max=oth.get('max_d60_mm', 0), oth_other=oth.get('other_first_choice', 0), oth_1e3=oth.get('over_1e3', 0))
        kinds.setdefault(g['kind'], []).append(e)
        print('PAIR %-12s %-11s odd rows: other %2d over1mm %d d60 %.6f..%.6f d30 %.6f units %.1f | window %d rows: other %2d over1mm %d max %.6f | control %d rows: other %d max %.6f units %.1f | others %d rows: other %d over1mm %d max %.6f' % (
            pair, g['kind'], e['odd_other'], e['odd_1e3'], e['odd_min'], e['odd_max'], e['odd_d30'], e['odd_units'], e['win_rows'], e['win_other'], e['win_1e3'], e['win_max'], e['ctl_rows'], e['ctl_other'], e['ctl_max'], e['ctl_units'], e['oth_rows'], e['oth_other'], e['oth_1e3'], e['oth_max']))
    for k, v in kinds.items():
        f = lambda key, how: how(x[key] for x in v)
        print('KIND %-11s pairs %2d | odd rows other-first-choice %d..%d, over 1 mm %d..%d, d60 max %.6f, d30 max %.6f, units max %.1f | whole window other %d..%d, over 1 mm %d..%d, max %.6f | control other %d max %.6f units %.1f | other windows other %d over1mm %d max %.6f' % (
            k, len(v), f('odd_other', min), f('odd_other', max), f('odd_1e3', min), f('odd_1e3', max), f('odd_max', max), f('odd_d30', max), f('odd_units', max), f('win_other', min), f('win_other', max), f('win_1e3', min), f('win_1e3', max), f('win_max', max), f('ctl_other', max), f('ctl_max', max), f('ctl_units', max), f('oth_other', max), f('oth_1e3', max), f('oth_max', max)))
    gaps = {}
    for r in s['anomalous_rows']:
        for t, v in r['gap_units'].items(): gaps.setdefault(t, []).append(v)
    print('GAP of the first two scores on the anomalous rows, units of 2^-24:', {t: (min(v), max(v), sum(x == 0 for x in v)) for t, v in gaps.items()}, '(min, max, exact ties)')
    print('smallest gap in the control window', s['smallest_gap_units_in_control_window'])
