set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
# CL999G supplement 05 (13a2a6b1), g4_04: read-only. Interfaces the acceptance plan needs: bound cl131 scoring/ledger
# source, cl253/cl247 helpers, ledger shard field names/shapes (label-free ledgers, granted by supplement 05 item 1),
# r2 package structure (names, dtypes, shapes, counts; no values), file lists. Reads no label, no H5, no cache.
R3=/home/thsxw/cl999_ho7b_decision/code_r3
G1=/home/thsxw/cl999_ho7b_decision/code_g1
P=/home/thsxw/cl999_glue_rehearsal/r2/private
I=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input
J=/home/thsxw/cl999_glue_rehearsal/join_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== code_r3 tree (names)"; (cd "$R3" && find . -type f | sort)
echo "== code_g1 tree (names)"; (cd "$G1" && find . -type f | sort)
echo "== scoring.py 1-140"; sed -n '1,140p' "$R3/cl131/scoring.py"
echo "== ledger.py 1-60,100-125,170-202"; sed -n '1,60p;100,125p;170,202p' "$R3/cl131/ledger.py"
echo "== common.py constants"; grep -n "^[A-Z_0-9]* *=\|^def check_split\|^def guard_path\|^def sha256_file" "$R3/cl131/common.py"
echo "== cache_build.py cache_index/load_window"; grep -n "^def " "$R3/cl131/cache_build.py"
sed -n "$(grep -n '^def cache_index' "$R3/cl131/cache_build.py" | cut -d: -f1),+30p" "$R3/cl131/cache_build.py"
echo "== cl253_core.py 140-176"; sed -n '140,176p' "$R3/cl253_core.py"
echo "== cl247_core.py native_gains"; sed -n "$(grep -n '^def native_gains' "$R3/cl247_core.py" | cut -d: -f1),+14p" "$R3/cl247_core.py"
echo "== stage1_r2_retry/input listing"; ls -la "$I"
echo "== r2 private listing"; ls -la "$P" "$P/displacement"
echo "== join_build listing"; ls -la "$J"; ls -la "$J/st01" 2>/dev/null | head -30
"$PY" -I -B - "$P" /home/thsxw/cl131/formal_s20261006/ledger "$R3" <<'PYEOF'
import json, sys
import numpy as np
P, LD, R3 = sys.argv[1], sys.argv[2], sys.argv[3]

def struct(node, depth=0, path=''):
    pad = '  ' * depth
    if isinstance(node, dict):
        if set(node) == {'array'}:
            return
        for k in sorted(node):
            v = node[k]
            if isinstance(v, dict) and set(v) == {'array'}:
                a = Z[v['array']]
                print('%s%s: array %s %s' % (pad, k, a.dtype, a.shape))
            elif isinstance(v, dict):
                print('%s%s: dict' % (pad, k)); struct(v, depth + 1)
            elif isinstance(v, list):
                kinds = sorted({type(x).__name__ for x in v})
                print('%s%s: list len %d of %s' % (pad, k, len(v), kinds))
                if v and isinstance(v[0], dict):
                    if set(v[0]) == {'array'}:
                        a = Z[v[0]['array']]; print('%s  [0]: array %s %s' % (pad, a.dtype, a.shape))
                    else:
                        print('%s  [0] keys %s' % (pad, sorted(v[0])))
            else:
                print('%s%s: %s' % (pad, k, type(v).__name__))

for name in ('common.npz', 'system_20261006.npz'):
    print('== structure', name)
    with np.load('%s/%s' % (P, name), allow_pickle=False) as z:
        Z = {k: z[k] for k in z.files}
        meta = json.loads(bytes(Z['metadata']).decode('utf-8'))
    struct(meta)
print('== displacement json top keys')
d = json.load(open('%s/displacement/20261006.json' % P, encoding='utf-8'))
print(sorted(d))
print('first keys', sorted(d['first']) if isinstance(d.get('first'), dict) else type(d.get('first')))
print('ledger_digests', sorted(d['ledger_digests']) if isinstance(d.get('ledger_digests'), dict) else type(d.get('ledger_digests')))
print('== package.json'); print(open('%s/package.json' % P).read()[:600])
sys.path.insert(0, R3)
from cl131 import ledger
rows = ledger._ledger_rows(LD)
print('== ledger rows', type(rows).__name__, len(rows))
k0 = sorted(rows)[0]
print('row field names', sorted(rows[k0]))
shard, extra = ledger.load_shard(LD, rows[k0])
print('shard type', type(shard).__name__, 'extra type', type(extra).__name__)
for k in sorted(shard):
    v = shard[k]
    print('shard', k, getattr(v, 'dtype', type(v).__name__), getattr(v, 'shape', ''))
PYEOF
echo "== done"
