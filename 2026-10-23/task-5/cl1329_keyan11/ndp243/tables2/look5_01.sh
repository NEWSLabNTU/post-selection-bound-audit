# Research 11, read-only: my chain of the table readings, and what the original N2 06 checks recorded about their own files.
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
date -Is; cat $D/chain.log; tail -n +7 $D/tests_01.log | cut -c1-260; tail -2 $D/rows.log $D/ledger_2026100?.log 2>/dev/null | cut -c1-600
if [ ! -e $D/out/rows.json ] || [ "$1" = all ]; then
$E/venv/bin/python -B - <<'EOF'
import json
from pathlib import Path
J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'); F = Path('/mnt/disk1/thsxw/k11_ndp_fourwin_20261219')
t = json.loads((F / 'tables/tables.json').read_text())['N2_20261006']['windows_over_gate_line_or_other_choice']; bad = json.loads((F / 's17/shard.json').read_text())['bad']; w = [x for x in t if x != bad]; print(len(t), len(w))
at = {x: s['name'] for s in json.loads((J / 'shards/SHARDS.json').read_text())['shards'] for x in (J / f"shards/{s['name']}.txt").read_text().split()}
for x in w: s = at[x]; line = (J / f'done/N2_20261006_{s}').read_text().split(); c = json.loads((J / f'checks/{line[2]}.json').read_text()); print(x, s, line[1], {k: v for k, v in c.items() if 'sha' in k or k in ('exit', 'rows')}, (J / 'runs' / line[1] / 'N2_0.sqlite').stat().st_size >> 20, 'MiB')
EOF
fi
date -Is