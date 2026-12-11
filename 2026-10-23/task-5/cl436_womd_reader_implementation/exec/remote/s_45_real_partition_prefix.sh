nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
D=/home/thsxw/cl436_womd_reader/dev_12
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$D:$D/cl298:$D/frozen:$V12
cd $D && nice -n 19 ionice -c2 -n7 $PY -B - <<'PYEOF'
# One-off, read-only: the production consumer's partition validation (womdr.noise.Seal.partition) on the one real CL308
# partition already produced (data/20261006/N1/a0). Reads IDENTITY_MAP.jsonl, the partition's HEADER.json and
# INDEX.jsonl; shard presence comes from the index rows' digests (no shard is opened). Prints only check outcomes.
import hashlib, json, os
from womdr import noise as NZ
from womdr.common import Stop
W = '/home/thsxw/cl131/cl308_womd_noise_w1/work'
G, DATA = W + '/gates', W + '/data'
rel = '20261006/N1/a0'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()
seal = object.__new__(NZ.Seal)
seal.seed, seal.data = 20261006, DATA
seal.imap = {}
with open(G + '/IDENTITY_MAP.jsonl', encoding='utf-8') as f:
    for line in f:
        if line.strip():
            x = json.loads(line); seal.imap[x['scenario_id']] = x
seal.order = sorted(seal.imap, key=lambda s: int(seal.imap[s]['w']))
seal.formal = {'INDEX.json': 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
               'HEADER.json': '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
               'ACTION_IDENTITIES.jsonl': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'}
seal.cache_sha = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
present = sorted(os.listdir(os.path.join(DATA, rel)))
meta_kinds = [k for k in NZ.META_KINDS if k in present]
lines = []
for k in meta_kinds:
    p = os.path.join(DATA, rel, k)
    lines.append({'method': 'N1', 'a': 0, 'kind': k, 'path': rel + '/' + k, 'sha256': sha(p), 'bytes': os.path.getsize(p)})
idx = [json.loads(x) for x in open(os.path.join(DATA, rel, 'INDEX.jsonl'), encoding='utf-8') if x.strip()]
for r in idx:
    if int(r['n_rows']) > 0:
        lines.append({'method': 'N1', 'a': 0, 'kind': 'shard', 'path': rel + '/' + r['file'], 'sha256': r['sha256'],
                      'bytes': r['bytes'], 'scenario_id': r['scenario_id']})
seal.by_part = {('N1', 0): lines}
full_order = list(seal.order)
prod = [r['scenario_id'] for r in idx]
prefix_ok = prod == full_order[:len(prod)]
# produced prefix only: the consumer's own checks with the metadata files present and the produced window order
NZ.META_KINDS = meta_kinds
seal.order = prod
out = {'meta_files_present': meta_kinds, 'index_rows': len(idx), 'identity_map_rows': len(seal.imap),
       'index_is_prefix_of_identity_map_order': prefix_ok, 'imap_counts_consistent': all(int(x['counts']['N1']) == int(x['k']) * int(x['L']) and
                                     int(x['counts']['N2']) == 1 + int(x['k']) + int(x['k']) * int(x['L'])
                                     for x in seal.imap.values())}
try:
    part = seal.partition('N1', 0)
    out['consumer_partition_validation'] = 'pass'
    out['rows_total'] = sum(int(r['n_rows']) for r in part['rows'].values())
    out['windows_with_rows'] = len(part['shards'])
except Stop as e:
    out['consumer_partition_validation'] = 'stop: %s / %s' % (e.category, e.detail)
print(json.dumps(out, sort_keys=True))
PYEOF
