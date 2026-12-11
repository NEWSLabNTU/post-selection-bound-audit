# Read-only on 241 (coordinator 12-08 item 1): identity of the A04 window list and digests of its scenario_id set and
# byte order. Prints counts, field names and digests only; writes nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
F=/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
ls -la "$F"
sha256sum "$F"
python3 -I -B - "$F" <<'PYEOF'
import hashlib, json, sys
rows = [json.loads(x) for x in open(sys.argv[1], encoding='utf-8') if x.strip()]
print('lines', len(rows))
print('fields of first row', sorted(rows[0].keys()))
ids = [r['scenario_id'] for r in rows]
print('unique scenario_id', len(set(ids)))
srt = sorted(set(ids), key=lambda s: s.encode('utf-8'))
print('sorted_set_sha256', hashlib.sha256('\n'.join(srt).encode('utf-8')).hexdigest())
print('file_order_sha256', hashlib.sha256('\n'.join(ids).encode('utf-8')).hexdigest())
print('file_order_is_byte_sorted', ids == srt)
PYEOF
