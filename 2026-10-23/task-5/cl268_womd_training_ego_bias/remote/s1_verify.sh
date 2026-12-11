set -u
# CL268 step 1: read-only verification on 241 (no write anywhere; no eval-shard path; no scenario pickle).
date -Iseconds; hostname
echo "=== nvidia-smi"; nvidia-smi
echo "=== df /mnt/evo"; df -B1 /mnt/evo
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "=== paths"
ls -ld /mnt/evo/thsxw/womd_train/cache_v2 /mnt/evo/thsxw/womd_train/converted_v2
echo "cache_v2 entries: $(ls /mnt/evo/thsxw/womd_train/cache_v2 | wc -l)"
echo "converted_v2 entries: $(ls /mnt/evo/thsxw/womd_train/converted_v2 | wc -l)"
ls /mnt/evo/thsxw/womd_train/converted_v2 | head -5
ls /mnt/evo/thsxw/womd_train/converted_v2/00008 | grep -v '\.pkl$' | head -20
ls -la /mnt/evo/thsxw/womd_train/converted_v2/training-00008 2>&1 | head -5
echo "=== targets must not exist"
ls -ld /home/thsxw/cl131/cl268_trbias /mnt/evo/thsxw/womd_train/cl268_trbias 2>&1
echo "=== run dirs"
ls /home/thsxw/womd_training/cl213/restart_v2/
for s in 20261006 20261007 20261008; do
  d=/home/thsxw/womd_training/cl213/restart_v2/womd-s$s-v2
  echo "--- $s"; ls $d 2>&1; ls $d/configs 2>&1; sha256sum $d/configs/*.json 2>&1
  ls $d/job 2>&1 | head -20
  test -f $d/job/terminal.json && cat $d/job/terminal.json; echo
done
echo "=== tools_sha256"
cd /home/thsxw/cl131/formal_s20261008/code && $PY -c "from cl131.common import tools_sha256; print(tools_sha256())"
echo "=== config / roots / bound check"
$PY - <<'PY'
import hashlib, json, os, re
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()
canon = lambda v: hashlib.sha256(json.dumps(v, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
base = '/home/thsxw/womd_training/cl213/restart_v2'
cfgs = {}
for s in ('20261006', '20261007', '20261008'):
    p = '%s/womd-s%s-v2/configs/womd-s%s-v2.json' % (base, s, s)
    if os.path.isfile(p):
        cfgs[s] = json.load(open(p, encoding='utf-8'))['fields']
        print(s, 'config', sha(p))
    else:
        print(s, 'config missing', p)
KEYS = ('train_roots', 'bound_source_sha256', 'bound_import_sha256', 'unitraj_root')
for s, f in cfgs.items():
    print(s, {k: canon(f[k]['value']) for k in KEYS}, 'epochs', f['max_epochs']['value'])
first = next(iter(cfgs.values()))
tr = first['train_roots']['value']
ITEM = ('root_id', 'artifact_sha256', 'h_count', 'h5_dir')
proj = lambda t: sorted([tuple(r[k] for k in ITEM) for r in t])
same = all(proj(f['train_roots']['value']) == proj(tr) for f in cfgs.values())
print('train_roots four fields identical across', sorted(cfgs), same, 'n', len(tr), 'h_count sum', sum(r['h_count'] for r in tr))
print('root_ids unique', len(set(r['root_id'] for r in tr)) == len(tr))
miss = []
for r in sorted(tr, key=lambda r: r['root_id']):
    h5 = os.path.join(r['h5_dir'], '0.h5'); fl = os.path.join(r['h5_dir'], 'file_list.pkl')
    m = re.fullmatch(r'training-(\d{5})', r['root_id'])
    ident = '/mnt/evo/thsxw/womd_train/converted_v2/%s/raw_identity.jsonl' % (m.group(1) if m else '?')
    for p in (h5, fl, ident):
        if not os.path.isfile(p):
            miss.append(p)
    if r['h5_dir'] != '/mnt/evo/thsxw/womd_train/cache_v2/' + r['root_id']:
        miss.append('h5_dir pattern ' + r['h5_dir'])
print('missing files', len(miss), miss[:5])
print('h5 total bytes', sum(os.path.getsize(os.path.join(r['h5_dir'], '0.h5')) for r in tr))
ur = first['unitraj_root']['value']
bad = [k for k, v in first['bound_source_sha256']['value'].items() if sha(os.path.join(ur, k)) != v]
print('bound_source files', len(first['bound_source_sha256']['value']), 'mismatch', bad)
print('yaml keys', {k: first['bound_source_sha256']['value'].get(k) for k in ('unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml')})
PY
echo "=== seed lineage summary (count only)"
for s in 20261006 20261007 20261008; do
  L=/home/thsxw/womd_training/cl213/restart_v2/womd-s$s-v2/runtime/womd-s$s-v2/RUN_LINEAGE.jsonl
  test -f $L && echo "$s checkpoint_complete $(grep -c '"checkpoint_complete"' $L)" || echo "$s no lineage"
done
date -Iseconds
