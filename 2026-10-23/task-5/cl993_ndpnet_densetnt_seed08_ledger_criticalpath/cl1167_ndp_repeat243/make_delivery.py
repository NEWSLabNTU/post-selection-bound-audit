"""Build the delivery of the 243 repeat: tables are filled from the three split files and hosts_118_243.json, every claim is checked here first. Usage: make_delivery.py <out .md (new)>"""
import hashlib, json, math, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent; dest = sys.argv[1]
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'; F = B + 'cl1167_ndp_repeat243\\'; K = B + 'cl1179_checks\\'; V = B + r'cl1180_n1zero243\outputs\verify243_s0_08.txt'; TB = F + r'outputs\TABLES_243_01.txt'
D67 = r'T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md'; D87 = r'T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md'
FS = r'T5\cl131_post_seed2_tools\phase_b\ssh_log\8751_10.4.42.243\stdout.txt'
D79 = next(x for x in T5.glob('cl1179_*/*.md') if hashlib.sha256(x.read_bytes()).hexdigest().startswith('fe233211')); D79 = 'T5\\' + str(D79.relative_to(T5))
P = lambda rel: T5 / rel[3:].replace('\\', '/'); bad = []; text = lambda rel: P(rel).read_text(encoding='utf-8', errors='replace')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, text(rel), re.M)); got == n or bad.append((tag, 'found', got, 'expected', n)); return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
digest = lambda rel: hashlib.sha256(P(rel).read_bytes()).hexdigest(); sha = lambda tag, rel: f'{tag} | sha | {rel} | {digest(rel)}'
def up(x, n=3): e = math.floor(math.log10(x)) - n + 1; m = math.ceil(x / 10 ** e - 1e-9); s = f'{m * 10.0 ** e:.{n - 1}e}'; assert float(s) >= x * (1 - 1e-12), (x, s); return re.sub(r'e([+-])0?', r'e\1', s)  # outward
S = {}
for f in ('SPLIT_118_01', 'SPLIT_243_01', 'SPLIT_FORMAL_01'):
    for x in text(K + rf'outputs\{f}.txt').splitlines():
        m = re.match(r'(\S+)_(0[678]) (all|at_cap|below_cap) windows (\d+) bitwise_equal (\d+) first_choice_differs (\d+) over_1e-5 (\d+) over_1e-3 (\d+) ', x)
        if m: S[m[1], m[2], m[3]] = [int(v) for v in m.groups()[3:]]
pairs = CP / 'cl1179_checks/data/pairs'; file = lambda name, s: CP / f'cl1179_checks/data/h118_202610{s}_p1_p2.jsonl' if name == '118p1_118p2' else pairs / f'{name}_{s}.jsonl'
def top(name, s):  # the maximum again from the per-window file, because the split file holds it rounded to nearest
    return max(json.loads(x)['xy_m'] for x in file(name, s).read_text().splitlines())
G = [json.loads(x) for f in sorted((CP / 'cl1179_checks/data/cap').glob('part_*.jsonl')) for x in f.read_text().splitlines()]; over = {r['window_id'] for r in G if r['polygons_over']}; assert len(over) == 1385
def tops(name): a = [(r['window_id'] in over, r['xy_m']) for s in ('06', '07', '08') for r in map(json.loads, file(name, s).read_text().splitlines())]; return max(x for o, x in a if o), max(x for o, x in a if not o)
zero = lambda v: 'PLAIN' if v[1] == v[2] == v[4] == 0 else 'OTHER'; L = []; T = {}; row = lambda n, s: S[n, s, 'all']; head = '| 颗 | 逐位相同的行 | 首选不同的窗 | 超过 1e-5 m 的窗 | 超过 1e-3 m 的窗 | 最大差 | 出处 |\n|---|---|---|---|---|---|---|\n'
def lines(name, tags):
    o = ''
    for s, t in zip(('06', '07', '08'), tags): v = row(name, s); x = top(name, s); L.append(f'ROW {name} {s} bitwise {v[1]} choice {v[2]} over5 {v[3]} over3 {v[4]} max {x!r} shown {up(x)}'); o += f'| {s} | {v[1]} | {v[2]} | {v[3]} | {v[4]} | {up(x)} m | [{t}] |\n'
    return o
T['REPEAT'] = head + lines('243p1_243p2', ('C20', 'C21', 'C22')); Z = json.loads(text(F + r'outputs\hosts_118_243.json')); hosts = {}
for x in text(F + r'outputs\hosts_118_243.txt').splitlines():
    m = re.match(r"202610(0[678]) (\S+) \{'rows': 5858, 'bitwise_equal': (\d+), 'top_differs_windows': (\d+), 'over_1e5_windows': (\d+), 'over_1e3_windows': (\d+), 'max_abs_xy_m': ([\d.e-]+),", x)
    if m: hosts.setdefault(m[1], []).append((int(m[3]), int(m[4]), int(m[5]), int(m[6]), float(m[7])))
T['HOSTS'] = head.replace('超过 1e-5 m 的窗', '超过 1e-5 m 的窗，四种配对').replace('最大差', '最大差，四种配对里最大的')
for s, t in (('06', 'C23'), ('07', 'C24'), ('08', 'C25')): v = hosts[s]; assert len(v) == 4; x = max(q[4] for q in v); r = [max(q[i] for q in v) for i in range(4)]; lo = min(q[2] for q in v); L.append(f'HOSTS {s} pairs 4 bitwise {r[0]} choice {r[1]} over5 {lo} to {r[2]} over3 {r[3]} max {x!r} shown {up(x)}'); T['HOSTS'] += f'| {s} | {r[0]} | {r[1]} | {lo} 到 {r[2]} | {r[3]} | {up(x)} m | [{t}] |\n'
L.append(f'HOSTS_MAX {max(q[4] for v in hosts.values() for q in v)!r}')
T['FORMAL'] = '第一遍：\n\n' + head + lines('243p1_formal', ('C31', 'C32', 'C33')) + '\n第二遍：\n\n' + head + lines('243p2_formal', ('C34', 'C35', 'C36'))
T['CAP'] = '三颗合在一起数 [C60][C61][C62][C63][C64]：\n\n| 比什么 | 碰上限的窗里超过 1e-5 m 的 | 没碰的窗里超过 1e-5 m 的 | 碰上限的最大差 | 没碰的最大差 |\n|---|---|---|---|---|\n'
for (n, zh), t in zip((('118p1_118p2', '118 两遍'), ('243p1_243p2', '243 两遍'), ('118p1_243p1', '118 对 243，各取第一遍'), ('243p1_formal', '243 第一遍对正式账本'), ('243p2_formal', '243 第二遍对正式账本')), range(60, 65)):
    a, b = ([sum(S[n, s, g][i] for s in ('06', '07', '08')) for i in (0, 3, 4)] for g in ('at_cap', 'below_cap')); x, y = tops(n); assert a[0] == 4155 and b[0] == 13419 and a[2] == b[2] == 0
    L.append(f'CAP {n} at_cap {a[1]} of {a[0]} percent {100 * a[1] / a[0]:.2f} below {b[1]} of {b[0]} percent {100 * b[1] / b[0]:.2f} max_at {x!r} max_below {y!r}'); T['CAP'] += f'| {zh} | {a[1]}（{100 * a[1] / a[0]:.1f}%） | {b[1]}（{100 * b[1] / b[0]:.1f}%） | {up(x)} m | {up(y)} m |\n'
P(TB).exists() and P(TB).rename(P(TB).with_name(f'TABLES_243_01_replaced_{len(list(P(TB).parent.glob("TABLES_243_01_replaced_*"))) + 1}.txt')); P(TB).write_bytes(('\n'.join(L) + '\n').encode()); print('\n'.join(L))
esc = lambda x: re.escape(x).replace('\\ ', ' ').replace('\\-', '-'); pick = lambda p: r'^' + esc(next(x for x in L if x.startswith(p))) + '$'
c = [sha('C01', D67), sha('C02', D79), sha('C03', D87), out('C10', K + r'outputs\SPLIT_243_01.txt', r'^243p1_243p2_0[678] all windows 5858 bitwise_equal 0 ', 3), sha('C11', V), sha('C12', F + r'outputs\hosts_118_243.txt'), out('C13', K + r'outputs\SPLIT_118_01.txt', r'^CAP windows 5858 at_cap 1385 '), sha('C14', K + r'outputs\SPLIT_243_01.txt'), sha('C15', K + r'outputs\SPLIT_FORMAL_01.txt'),
     *(out(t, TB, pick(f'ROW 243p1_243p2 {s} ')) for t, s in (('C20', '06'), ('C21', '07'), ('C22', '08'))), *(out(t, TB, pick(f'HOSTS {s} ')) for t, s in (('C23', '06'), ('C24', '07'), ('C25', '08'))), out('C26', TB, pick('HOSTS_MAX ')), out('C30', K + r'outputs\SPLIT_243_01.txt', r'^\S+ at_cap windows 1385 .* over_1e-3 0 ', 6), out('C37', K + r'outputs\SPLIT_118_01.txt', r'^\S+ at_cap windows 1385 .* over_1e-3 0 ', 3), out('C38', K + r'outputs\SPLIT_FORMAL_01.txt', r'^\S+ at_cap windows 1385 .* over_1e-3 0 ', 6),
     *(out(t, TB, pick(f'ROW {n} {s} ')) for t, n, s in (('C31', '243p1_formal', '06'), ('C32', '243p1_formal', '07'), ('C33', '243p1_formal', '08'), ('C34', '243p2_formal', '06'), ('C35', '243p2_formal', '07'), ('C36', '243p2_formal', '08'))),
     out('C40', V, r'^VERIFY_S0 formal_s0_20261008\.npz same reading .* moved copy: fails as required$', 2), out('C41', V, r'^VERIFY_EXIT 20261008 p[12] 0$', 2), out('C42', V, r'^VERIFY_S0 formal_s0_20261007\.npz same reading .* moved copy: fails as required$', 2), out('C43', V, r'^VERIFY_EXIT 20261007 p[12] 0$', 2),
     out('C16', K + r'outputs\SPLIT_118_01.txt', r'^118p1_118p2_0[678] all windows 5858 bitwise_equal 0 first_choice_differs 0 .* over_1e-3 0 ', 3), out('C44', FS, r'SHARD_CHECK N1_20261006_s00_\S+ rc=0 CHECK_ZERO .*.rows.: 62434, .*.gate.: ..over_1e3_rows.: 0, .over_1e4_rows.: 0, '), out('C45', FS, r'^: 0, .top_differs_rows.: 0, .failing_windows.: 0, .max_m.: 4\.56329853477655e-05, '),
     sha('C50', F + 'ACCEPTANCE_PLAN_CL1167_243.md'), sha('C51', F + r'tools\compare_hosts.py'), sha('C52', K + r'code\split_by_cap.py'), sha('C53', F + 'make_delivery.py'), sha('C54', K + r'code\per_window.py'), *(out(f'C{60 + i}', TB, pick(f'CAP {n} ')) for i, n in enumerate(('118p1_118p2', '243p1_243p2', '118p1_243p1', '243p1_formal', '243p2_formal'))),
     'N01 | nocode | 本会话的设计、动作和没有做的事；如实列出', 'N02 | nocode | 由上面几行推出的判断']
assert not bad, bad; assert all(zero(S[k]) == 'PLAIN' for k in S), [k for k in S if zero(S[k]) != 'PLAIN']
body = (H / 'template.md').read_bytes().decode('utf-8').replace('\r\n', '\n')
for k, v in T.items(): assert body.count(f'@@TABLE_{k}@@') == 1; body = body.replace(f'@@TABLE_{k}@@', v.rstrip('\n'))
acc = [('READ', 'pc', '\\'.join(d.split('\\')[:2])) for d in (D67, D79, D87)] + [('READ', 'pc', B[:-1]), ('WRITE', 'pc', B + '*'), ('READ', '243', '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243'), ('READ', '243', '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'), ('READ', 'pc', r'T5\cl131_post_seed2_tools\phase_b\ssh_log')]
tail = '```access\n' + '\n'.join(f'{a:<6} | {h:<3} | {p}' for a, h, p in acc) + '\n```\n\n```claims\n' + '\n'.join(c) + '\n```\n'
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used and body.count('@@TAIL@@') == 1
body = body.replace('@@TAIL@@', tail); assert '@@' not in body; Path(dest).open('xb').write(body.encode('utf-8')); print('sha256', hashlib.sha256(body.encode('utf-8')).hexdigest())
