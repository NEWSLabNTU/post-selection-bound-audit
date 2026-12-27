# CL1014-01, 241 read-only: the scene identities of training shard 00008 (rule step 1). Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
F=/mnt/evo/thsxw/womd_train/converted_v2/00008/raw_identity.jsonl
sha256sum $F
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import json
rows = [json.loads(l) for l in open('/mnt/evo/thsxw/womd_train/converted_v2/00008/raw_identity.jsonl', 'rb').read().splitlines()]
print('ROWS', len(rows), 'CURRENT_VALID', sum(bool(r['sdc_current_valid']) for r in rows))
for r in rows:
    print('ID', json.dumps({'scenario_id': r['scenario_id'], 'sdc_id': r['sdc_id'], 'sdc_current_valid': r['sdc_current_valid'], 'converted_file': r['converted_file']}, sort_keys=True))
PY
echo "CLOCK_END $(date '+%F %T %z')"
