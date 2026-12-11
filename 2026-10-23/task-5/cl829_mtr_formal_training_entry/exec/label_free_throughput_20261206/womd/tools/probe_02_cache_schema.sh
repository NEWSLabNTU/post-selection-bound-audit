set -u
# CL829 WOMD label-free throughput, prep probe 02: schema of the named label-free cache
# (first two windows) and of eval_history_map (first record): names, dtypes, shapes only.
# Array headers are parsed from the npz zip members; no array values are printed.
# No writes, no signals, nothing left running.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_WOMD_PROBE02'
import ast, json, zipfile
from pathlib import Path
cache = Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache')
rows = []
with (cache / 'WINDOWS.jsonl').open('rb') as f:
    for i, line in enumerate(f):
        rows.append(json.loads(line))
print('WINDOWS_ROWS', len(rows))
print('WINDOWS_KEYS', sorted(rows[0]))
print('STATUS_COUNTS', json.dumps({s: sum(1 for r in rows if r.get('status') == s) for s in sorted(set(str(r.get('status')) for r in rows))}))
def header(member, zf):
    with zf.open(member) as h:
        raw = h.read(4096)
    if raw[1:6] != b'NUMPY':
        return 'not-npy'
    major = raw[6]
    if major == 1:
        n = raw[8] + 256 * raw[9]; start = 10
    else:
        n = raw[8] + 256 * raw[9] + 65536 * raw[10] + 16777216 * raw[11]; start = 12
    d = ast.literal_eval(raw[start:start + n].decode('latin1'))
    return [d['descr'], list(d['shape'])]
for r in rows[:2]:
    meta = json.loads((cache / r['meta_file']).read_bytes())
    print('META_FILE', r['window_id'], 'keys', sorted(meta))
    text = json.dumps(meta, sort_keys=True)
    print('META_TEXT', text[:3000])
    with zipfile.ZipFile(cache / r['npz_file']) as zf:
        for name in zf.namelist():
            print('NPZ_MEMBER', r['window_id'], name, json.dumps(header(name, zf)))
CL829_WOMD_PROBE02
echo PROBE02_END
