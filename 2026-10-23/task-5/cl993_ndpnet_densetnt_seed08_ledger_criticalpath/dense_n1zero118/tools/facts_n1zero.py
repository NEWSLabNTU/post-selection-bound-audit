"""Facts for the CL1077 report, from the fetch record, the window table, SHARDS.json and the S0 precheck. Usage: python -B facts_n1zero.py <record> <out txt (new)> <out tsv (new)>"""
import datetime, json, re, sys
from collections import defaultdict
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; t = Path(sys.argv[1]).read_text(encoding='utf-8'); L = []; say = lambda *a: (L.append(' '.join(map(str, a))), print(*a))
T = {r['window_id']: ((len(r['roster']) - 1), len(r['outside'])) for r in map(json.loads, (CP / 'cl1147_118_abd/data/windows.jsonl').read_text().splitlines())}
want = {s['name']: s for s in json.loads((H / 'shards/SHARDS.json').read_text())['shards']}
got = {a: (b, json.loads(c)) for a, b, c in re.findall(r'^SHARD (\d+_s\d\d) (\S+) (\{.*\})$', t, re.M)}; rec = {a: (int(b), json.loads(c)) for a, b, c in re.findall(r'^SQLITE (\S+) (\d+) RECEIPT (\{.*\})$', t, re.M)}
job = t[t.index('== job.log'):]; ev = defaultdict(list)
for stamp, kind, tag, rest in re.findall(r'^(\S+) (SHARD_START|SHARD_RUNNING|SHARD_END|SHARD_RC|SHARD_CHECK|VERSIONS) (2026100\d_s\d\d) (.*)$', job, re.M):
    ev[kind, tag].append((datetime.datetime.fromisoformat(stamp), rest))
assert len(got) == len(rec) == 36 and all(len(v) == 1 for v in ev.values()) and len(ev) == 36 * 6
say('SHARDS 36 each started, ended, checked once; second attempts', sum(not v[0].endswith('_a1') for v in got.values()), 'run or check exits that are not 0', sum(not ev[k, g][0][1].startswith('rc=0 ') for g in got for k in ('SHARD_RC', 'SHARD_CHECK')))
tsv = ['seed\tshard\twindows\trows\tbitwise_equal_118_s0\tkeys_identity_failed\tgate_r_failing_rows\tgate_r_failing_windows\ttop_differs\tmax_m\tnegatives_fail\tcard\tcard_hours\tsqlite_bytes\tsqlite_sha256\tcheck']
same = 0
for g in sorted(got):
    v = got[g][1]; b, r = rec[g]; a = r['arms']['N1_0']; n = json.loads(ev['SHARD_RC', g][0][1].split('N0_RESULT ')[1])['N1_0']; same += n['sha256'] == a['sha256'] and b == a['sqlite_bytes'] == n['sqlite_bytes'] and r['windows'] == v['windows'] == want[g[-3:]]['windows'] and a['rows'] == v['rows'] == want[g[-3:]]['draws']
    h = (ev['SHARD_END', g][0][0] - ev['SHARD_START', g][0][0]).total_seconds() / 3600; q = v['gate_r']
    tsv.append('\t'.join(map(str, (g[:8], g[-3:], v['windows'], v['rows'], v['bitwise_equal_118_s0'], len(v['keys_failed']) + len(v['identity_failed']), q['failing_rows'], q['failing_windows'], q['top_differs_rows'], f'{q["max_abs_m"]:.6g}', sum(x == 'fails as required' for x in v['negatives'].values()), re.search(r'GPU-\w+', ev['SHARD_START', g][0][1]).group(0), f'{h:.3f}', b, a['sha256'], v['result']))))
say('RECEIPTS digest, bytes, rows and windows agree in receipt, job log, file size and shard list', same, 'of 36; bytes in all', sum(b for b, _ in rec.values()))
say('WINDOWS', len(T), 'with N1 draws', sum(a * b > 0 for a, b in T.values()), 'without (nobody outside)', sum(b == 0 for _, b in T.values()), 'draws', sum(a * b for a, b in T.values()))
pre = (CP / 'dense_s0pre118/S0PRE_COMPARE_01.txt').read_text(encoding='utf-8')
for seed in (20261006, 20261007, 20261008):
    over = re.findall(rf'^OVER {seed} (\S+) .* N (\d+) L (\d+)$', pre, re.M); exp = {w: int(n) * int(l) for w, n, l in over if int(l)}; seen = {w: f for g in got if g.startswith(str(seed)) for w, f, _, _ in got[g][1]['windows_gate_r']}
    say('GATE_R', seed, 'S0 precheck windows over', len(over), 'of them with draws', len(exp), 'rows expected', sum(exp.values()), '| N1 failing windows', len(seen), 'rows', sum(seen.values()), '| same windows and rows', exp == seen)
    g = [x for x in sorted(got) if x.startswith(str(seed))]; say('SPAN', seed, 'first start', min(ev['SHARD_START', x][0][0] for x in g).isoformat(), 'last end', max(ev['SHARD_END', x][0][0] for x in g).isoformat())
say('VERSIONS different lines', len({x[0][1] for k, x in ev.items() if k[0] == 'VERSIONS'}), '|', {x[0][1] for k, x in ev.items() if k[0] == 'VERSIONS'})
app = lambda k: [re.search(r'apps \[(.*?)\]', ev[k, g][0][1]).group(1) for g in got]; say('PROCESS_TABLE starts with an empty card', app('SHARD_START').count(''), 'ends with an empty card', app('SHARD_END').count(''), 'running: exactly one process', sum(x.count(';') == 1 for x in app('SHARD_RUNNING')))
drv = {re.search(r'card (.*?), GPU-', x[0][1]).group(1) + ' driver ' + re.search(r'GPU-[^,]+, ([\d.]+)', x[0][1]).group(1) for k, x in ev.items() if k[0] == 'SHARD_START'}; say('CARDS', drv)
free = [int(x) for x in re.findall(r' free (\d+)', job)]; say('FREE first', free[0], 'lowest', min(free), 'last', free[-1], '| WAIT lines', len(re.findall(r' WAIT_', job)), 'negatives that failed as required', sum(len([x for x in v['negatives'].values() if x == 'fails as required']) for _, v in got.values()), 'of', 36 * 3)
hs = [float(x.split('\t')[12]) for x in tsv[1:]]; say('CARD_HOURS shards', f'{sum(hs):.2f}', 'shortest', min(hs), 'longest', max(hs))
Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n'); Path(sys.argv[3]).open('x', encoding='utf-8', newline='\n').write('\n'.join(tsv) + '\n')
