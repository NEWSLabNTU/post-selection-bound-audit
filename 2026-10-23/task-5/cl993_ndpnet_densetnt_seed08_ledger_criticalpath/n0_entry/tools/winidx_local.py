"""Same digests as scripts/winidx241.sh, for the N0 window table (T5 copy of native_v1/windows.jsonl, 7ebad77d)."""
import hashlib, json, sys
p = sys.argv[1]
data = open(p, 'rb').read()
print('file_sha256', hashlib.sha256(data).hexdigest())
rows = [json.loads(x) for x in data.decode('utf-8').splitlines() if x.strip()]
print('lines', len(rows))
ids = [r['scenario_id'] for r in rows]
print('unique scenario_id', len(set(ids)))
srt = sorted(set(ids), key=lambda s: s.encode('utf-8'))
print('sorted_set_sha256', hashlib.sha256('\n'.join(srt).encode('utf-8')).hexdigest())
print('file_order_sha256', hashlib.sha256('\n'.join(ids).encode('utf-8')).hexdigest())
print('file_order_is_byte_sorted', ids == srt)
