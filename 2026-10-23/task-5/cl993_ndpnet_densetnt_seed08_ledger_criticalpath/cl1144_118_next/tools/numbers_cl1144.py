"""Numbers of the CL1144 answer, all from stored records. Usage: python -B numbers_cl1144.py  (prints; redirect to a new file)"""
import hashlib, re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; R = CP / 'n0_entry/records'
t1 = (R / 'cl1144_survey118_01.txt').read_text(encoding='utf-8'); t2 = (R / 'cl1144_survey118_02.txt').read_text(encoding='utf-8')
w3 = (CP / 'dense_n1zero118/watch/watch_long_03.log').read_text(encoding='utf-8'); w2 = (CP / 'dense_n1zero118/watch/watch_long_02.log').read_text(encoding='utf-8')
print('== folders of this account on 118 at the first reading of watch 03')
for b, p in re.findall(r'^\s*DU (\d+)\s+(/home/thsxw\S*)$', w3, re.M): print('FOLDER', b, p)
print('== zero job')
du = {p: int(b) for b, p in re.findall(r'^DU (\d+)\t(\S+)$', t1, re.M)}; J = '/home/thsxw/dense_n1zero118_20261213'
done = int(re.search(r'^DONE_SHARDS (\d+)', t1, re.M)[1]); sh = {p.split('/')[-1]: b for p, b in du.items() if re.search(r'/runs/2026100\d_s\d\d_', p)}
full = [b for b in sh.values() if b > 8e8]; assert len(full) == done
mean = sum(full) / len(full); part = sum(b for b in sh.values() if b <= 8e8); left = 36 * mean - sum(full) - part
free = int(re.search(r'^DF / \S+ ext4 \d+ \d+ (\d+) ', t1, re.M)[1])
print('JOB_NOW', du[J], 'runs', du[J + '/runs'], 'done', done, 'mean_done_shard', round(mean)); print('JOB_END_ESTIMATE', round(du[J] + left), 'still_to_write', round(left))
print('FREE_NOW', free, 'FREE_AT_END_OWN_WRITES_ONLY', round(free - left), 'ABOVE_30GB', round(free - left - 30e9))
t = re.findall(r'NOW (\S+)\n\s+FREE (\d+)', w2); x0 = datetime.fromisoformat('2026-12-13T16:00:00+08:00'); p = [(datetime.fromisoformat(a), int(b)) for a, b in t if datetime.fromisoformat(a) >= x0]
xs = [(a - p[0][0]).total_seconds() / 3600 for a, _ in p]; ys = [b for _, b in p]; mx, my = sum(xs) / len(xs), sum(ys) / len(ys); s = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
now = datetime.fromisoformat(re.search(r'^NOW (\S+)', t1, re.M)[1])
for end in ('2026-12-14T04:20:00+08:00', '2026-12-14T05:15:00+08:00'): print('FREE_AT', end, round(free + s * (datetime.fromisoformat(end) - now).total_seconds() / 3600), 'slope_B_per_h', round(s))
db = [int(x) for x in re.findall(r'^SIZE (\d+) runs/2026100\d_s\d\d_\S+/N1_0\.sqlite$', t1, re.M)]; print('DATABASES', len(db), 'bytes', sum(db))
print('== copies of the two job folders on the PC, by digest')
pc = defaultdict(list)
for root in ('dense_n1zero118', 'dense_s0pre118', 'n0_entry', 'dense_x118', 'ndp_hours118'):
    for f in (CP / root).rglob('*'):
        if f.is_file(): pc[hashlib.sha256(f.read_bytes()).hexdigest()].append(f.relative_to(CP).as_posix())
for tag, label in (('FILE', 'zero job'), ('S0FILE', 'S0 job')):
    rows = re.findall(rf'^{tag} (\d+) ([0-9a-f]{{64}}) (\S+)$', t1, re.M); g = defaultdict(lambda: [0, 0, 0, 0])
    for size, d, name in rows:
        top = name.split('/')[0] if '/' in name else '(top)'
        if top in ('runs', 'checks'): top += '/' + (name.split('/')[-1] if name.endswith(('receipt.json', 'eval.1')) else Path(name).suffix or 'other') if tag == 'FILE' else '/' + name.split('/')[1]
        k = g[top]; k[0] += 1; k[1] += int(size)
        if d in pc: k[2] += 1; k[3] += int(size)
    for k in sorted(g): print('COPY', label, k, 'files', g[k][0], 'bytes', g[k][1], 'on_PC_same_digest', g[k][2], 'bytes', g[k][3])
    print('COPY_TOTAL', label, 'files', len(rows), 'bytes', sum(int(a) for a, _, _ in rows), 'on_PC', sum(v[2] for v in g.values()), 'bytes', sum(v[3] for v in g.values()))
print('== rates on 118')
draws = {x['name']: x['draws'] for x in __import__('json').loads((CP / 'dense_n1zero118/shards/SHARDS.json').read_text())['shards']}; tot = sum(draws.values())
a, b = (dict((k, datetime.fromisoformat(x)) for x, k in re.findall(rf'(\S+) SHARD_{w} (2026100[67]_s\d\d) ', w2)) for w in ('START', 'END'))
both = sorted(set(a) & set(b)); n = sum(draws[k.split('_')[1]] for k in both); sec = sum((b[k] - a[k]).total_seconds() for k in both)
print('DENSE shards', len(both), 'draws', n, 'per_s_with_start_and_close', round(n / sec, 2), 'hours_per_seed', round(tot / (n / sec) / 3600, 2)); D = n / sec
rec = (CP / 'seed08_prep/records/s7_after_stop118_01.txt').read_text(encoding='utf-8'); f = [(int(x), float(y)) for x, y in re.findall(r'"forwards": (\d+), .*?"wall": ([\d.]+)', rec)]; f = [x for x in f if x[0]]
st = [float(x) for x in re.findall(r'"setup": ([\d.]+)', rec)]; N = sum(x for x, _ in f) / sum(y for _, y in f); ns = sum(st) / len(st)
print('NDPNET arm_lines', len(f), 'forwards', sum(x for x, _ in f), 'wall_s', round(sum(y for _, y in f), 2), 'per_s', round(N, 2), 'setup_mean_s', round(ns, 4), 'setups', len(st))
row = sum(int(x) for x in re.findall(r'"sqlite_bytes": (\d+)', w3)) / sum(int(x) for x in re.findall(r'"N1_0": \{"rows": (\d+), "landed', w3)); print('BYTES_PER_ROW', round(row, 1))
print('== candidates'); gb = lambda rows: round(rows * row / 1e9, 2)
p1 = 5858 * (1 / N + ns); print('A NDPNet S0 full, six passes: minutes_per_pass', round(p1 / 60, 1), 'card_h', round(6 * p1 / 3600, 2), 'GB', round(6 * 23552000 / 1e9, 2))
print('B NDPNet 95 windows, three zero arms: forwards 171235 card_h', round(171235 / N / 3600, 2), 'GB', gb(171235))
print('C DenseTNT 95 windows, all actions, 07 and 08: forwards', 2 * 58756, 'card_h', round(2 * 58756 / D / 3600, 2), 'GB', gb(2 * 58756))
print('D same-card 1/2/3 processes, N1:0 on 95 windows: forwards', 6 * 53723, 'card_h_at_most', round(6 * 53723 / D / 3600, 2), 'GB', gb(6 * 53723))
print('E NDPNet zero N1, per seed card_h', round(2996460 / N / 3600, 1), 'three', round(3 * 2996460 / N / 3600, 1), 'two_cards_h', round(1.5 * 2996460 / N / 3600, 1), 'GB per seed', gb(2996460), 'three', gb(3 * 2996460))
print('F DenseTNT zero N2 without O, per seed card_h', round(3150786 / D / 3600, 1), 'GB', gb(3150786))
m = 387903; dh, nh = m / D / 3600, m / N / 3600; ds = 122 / 5858
print('G training rows upper bound', m, 'forward-only h per seed dense', round(dh, 2), 'ndp', round(nh, 2), 'with evaluation setup time dense', round(dh + m * ds / 3600, 2), 'ndp', round(nh + m * ns / 3600, 2),
      'three seeds both models card_h', round(3 * (dh + nh + m * (ds + ns) / 3600), 1), 'two_cards_h', round(1.5 * (dh + nh + m * (ds + ns) / 3600), 1), 'GB six', gb(6 * m))
print('H NDPNet positive reading subset per seed card_h', round(12294492 / N / 3600, 1), 'three', round(3 * 12294492 / N / 3600, 1), 'two_cards_days', round(1.5 * 12294492 / N / 86400, 1))
print('A+B card_h', round(6 * p1 / 3600 + 171235 / N / 3600, 2), 'C+D card_h', round((2 * 58756 + 6 * 53723) / D / 3600, 2), 'GB A-D', round(6 * 23552000 / 1e9 + gb(171235) + gb(2 * 58756) + gb(6 * 53723), 2))
ren = int(re.search(r'^DF /mnt/renegade \S+ ext4 \d+ \d+ (\d+) ', t1, re.M)[1]); print('RENEGADE_FREE', ren, 'after G', round(ren - 6 * m * row), 'after E three seeds', round(ren - 3 * 2996460 * row))
