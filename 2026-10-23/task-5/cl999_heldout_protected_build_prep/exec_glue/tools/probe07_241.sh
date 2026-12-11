set -u
umask 077
# CL999A supplement 01 probe 07 (read-only, prints only): the dev decision-time cache layout the held-out loader reads
# (header keys, one WINDOWS.jsonl row, that window's meta keys and identity fields, npz member names) and the rehearsal
# binding's input keys, to find where city stratum and the window fields live without the folds table.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl999_glue_rehearsal/r1 || exit 1
nice -n 19 $PY -I -B - <<'EOF'
import json, os, numpy as np
cfg = json.load(open('input/config.json'))
print('config keys', sorted(cfg))
b = json.load(open(cfg['systems']['20261007']['binding']['path'] if isinstance(cfg['systems']['20261007']['binding'], dict) else cfg['systems']['20261007']['binding']))
inp = b['inputs']
print('binding keys', sorted(b))
print('binding inputs keys', sorted(inp))
print('split', inp['split'], 'features_dir', inp['features_dir'], 'cache_dir', inp['cache_dir'], 'ledger_dir', inp['ledger_dir'])
print('expected_fold_counts', b.get('expected_fold_counts'))
cd = inp['cache_dir']
h = json.load(open(os.path.join(cd, 'HEADER.json')))
print('cache header keys', sorted(h))
print('cache header (short values)', {k: v for k, v in h.items() if not isinstance(v, (dict, list)) or len(json.dumps(v)) < 200})
row = json.loads(open(os.path.join(cd, 'WINDOWS.jsonl')).readline())
print('windows row', row)
meta = json.load(open(os.path.join(cd, row['meta_file'])))
print('meta keys', sorted(meta))
print('meta short fields', {k: v for k, v in meta.items() if isinstance(v, (str, int, float, bool)) or v is None})
if row.get('npz_file'):
    with np.load(os.path.join(cd, row['npz_file']), allow_pickle=False) as z:
        print('npz members', {k: (z[k].shape, str(z[k].dtype)) for k in z.files})
lh = json.load(open(os.path.join(inp['ledger_dir'], 'HEADER.json')))
print('ledger header keys', sorted(lh), 'split', lh.get('split'))
lrow = json.loads(open(os.path.join(inp['ledger_dir'], 'LEDGER.jsonl')).readline())
print('ledger row keys', sorted(lrow))
EOF
