"""Per-seed totals from a fetch118_checks record. Usage: python -B summarize_n1zero.py <record>
Asserts that every shard of SHARDS.json appears once per finished seed, with the listed windows and draws."""
import datetime, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = Path(sys.argv[1]).read_text(encoding='utf-8')
doc = json.loads((H / 'shards/SHARDS.json').read_text()); want = {s['name']: s for s in doc['shards']}
got = {}
for tag, run, body in re.findall(r'^SHARD (\d+_s\d\d) (\S+) (\{.*\})$', t, re.M):
    assert tag not in got; got[tag] = json.loads(body)
at = lambda kind, tag: [datetime.datetime.fromisoformat(x) for x in re.findall(rf'^(\S+) {kind} {tag} ', t, re.M)]
hours_all = 0
for seed in (20261006, 20261007, 20261008):
    S = {k[-3:]: v for k, v in got.items() if k.startswith(str(seed))}; sec = 0
    for n, v in S.items():
        assert (v['windows'], v['rows'], v['result'], v['exit']) == (want[n]['windows'], want[n]['draws'], 'PASS', 0), (seed, n)
        assert all(x == 'fails as required' for x in v['negatives'].values()) and len(v['negatives']) == 3
        a, b = at('SHARD_START', f'{seed}_{n}'), at('SHARD_END', f'{seed}_{n}'); sec += sum((y - x).total_seconds() for x, y in zip(a, b))
    g = [v['gate_r'] for v in S.values()]; hours_all += sec / 3600
    print(f'SEED {seed} shards {len(S)} of 12 windows {sum(v["windows"] for v in S.values())} rows {sum(v["rows"] for v in S.values())} bitwise_equal_118_S0 {sum(v["bitwise_equal_118_s0"] for v in S.values())} '
          f'gate_R failing_rows {sum(x["failing_rows"] for x in g)} failing_windows {sum(x["failing_windows"] for x in g)} top_differs {sum(x["top_differs_rows"] for x in g)} max_m {max((x["max_abs_m"] for x in g), default=0):.4f} card_hours {sec / 3600:.2f}')
print(f'SHARDS {len(got)} of 36 card_hours {hours_all:.2f}')
