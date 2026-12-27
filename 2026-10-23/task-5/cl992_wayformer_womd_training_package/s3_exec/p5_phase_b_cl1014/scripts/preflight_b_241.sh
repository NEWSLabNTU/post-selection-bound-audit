# CL1014-05 phase B preflight, 241, read-only: disk at the target's filesystem, link resolution, target absent,
# converted shard count (names only), window list digest and P1 conditions. No scene and no manifest is opened.
set -u
export LC_ALL=C
E=/mnt/evo/thsxw/womd_eval
T=$E/wf_eval_inputs_cl1014
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
echo "== links"
for p in /mnt/evo /mnt/evo/thsxw $E $E/formal_v1 $E/formal_v1/converted $E/formal_v1/cache/WINDOWS.jsonl; do echo "$p -> $(readlink -f $p)"; done
echo "== df"
df -B1 "$(readlink -f $E)"
echo "== target"
if [ -e $T ] || [ -L $T ]; then echo "TARGET_EXISTS $T"; else echo "TARGET_ABSENT $T"; fi
echo "== converted shards (names only)"
ls -d $E/formal_v1/converted/*/ | wc -l
ls $E/formal_v1/converted/*/raw_identity.jsonl | wc -l
echo "== window list"
sha256sum $E/formal_v1/cache/WINDOWS.jsonl
$PY -I -B - <<'PY'
import json
rows = [json.loads(l) for l in open('/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl', 'rb').read().splitlines() if l.strip()]
k = [r.get('window_id') for r in rows]
print('ROWS', len(rows), 'UNIQUE_WINDOW_ID', len(set(k)), 'WINDOW_ID_EQ_SCENARIO_ID', sum(1 for r in rows if r.get('window_id') == r.get('scenario_id')), 'KEYS_OF_ROW0', sorted(rows[0]))
PY
echo "CLOCK_END $(date '+%F %T %z')"
