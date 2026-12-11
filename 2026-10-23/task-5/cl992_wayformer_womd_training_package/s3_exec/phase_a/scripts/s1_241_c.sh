nvidia-smi -L
# CL992-S3 phase A step 1 (c), 241, read-only.
# (1) what archive_source_sha256.txt and the inventories cover (is any of them a per-file list of converted_v2?);
# (2) env_stage0_py39_plan2: h5py present? how metadrive / scenarionet are installed (paths they import from);
# (3) df / free again (drift of /mnt/evo between readings);
# (4) AutoBot cache_v2 record fields usable as identity (one root, first 3 groups), file_list.pkl structure.
# Only cl211_logs, env_stage0_py39_plan2, cache_v2.  No write anywhere.
L=/mnt/evo/thsxw/womd_train/cl211_logs
E=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
C=/mnt/evo/thsxw/womd_train/cache_v2
echo "=== date"; date -Iseconds
echo "=== archive_source_sha256.txt lines / first 2 lines (cut) / lines naming converted_v2"
wc -l $L/archive_source_sha256.txt; head -n 2 $L/archive_source_sha256.txt | cut -c1-200; grep -c converted_v2 $L/archive_source_sha256.txt
echo "=== lines naming converted_v2 in the other inventories and validation files"
for f in archive_inventory.json cleanup_inventory.json final_validation.json full_status.json stage1_result.json archive_result.json cleanup_result.json; do printf '%s ' $f; grep -c converted_v2 $L/$f; done
echo "=== archive_result.json"; cat $L/archive_result.json; echo
echo "=== cleanup_result.json"; cat $L/cleanup_result.json; echo
echo "=== env_stage0 site-packages: h5py / metadrive / scenarionet entries"
SP=$E/lib/python3.9/site-packages
ls -la $SP | grep -i -E 'h5py|metadrive|scenarionet|[.]pth$|egg-link'
for f in $SP/*.pth $SP/*.egg-link; do [ -f "$f" ] && { echo "--- $f"; cat "$f"; }; done
for d in $SP/metadrive*.dist-info $SP/scenarionet*.dist-info $SP/metadrive*.egg-info $SP/scenarionet*.egg-info; do [ -d "$d" ] && { echo "--- $d"; ls "$d"; [ -f "$d/direct_url.json" ] && cat "$d/direct_url.json"; echo; }; done
echo "=== df -B1 /mnt/evo"; df -B1 /mnt/evo
echo "=== free -b"; free -b
echo "=== cache_v2/training-00008 listing"; ls -la $C/training-00008
echo "=== cache_v2 record fields (python of env_stage0, read-only)"
if [ -d $SP/h5py ]; then
nice -n 19 ionice -c2 -n7 env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $E/bin/python -I -B - $C/training-00008 <<'PYEOF'
import sys, pickle, h5py
root = sys.argv[1]
with open(root + '/file_list.pkl', 'rb') as f:
    fl = pickle.load(f)
print('file_list type', type(fl).__name__, 'len', len(fl))
items = list(fl.items())[:2] if isinstance(fl, dict) else list(fl)[:2]
for it in items:
    print('file_list item', repr(it)[:400])
with h5py.File(root + '/0.h5', 'r') as h:
    keys = list(h.keys())
    print('h5 groups', len(keys), 'first', keys[:3])
    g = h[keys[0]]
    print('group fields', sorted(g.keys()))
    for k in keys[:3]:
        g = h[k]
        out = {}
        for name in ('scenario_id', 'center_objects_id', 'center_objects_type', 'dataset_name', 'track_index_to_predict', 'kalman_difficulty', 'trajectory_type'):
            if name in g:
                v = g[name][()]
                out[name] = (repr(v)[:120], getattr(v, 'dtype', None).__str__(), getattr(v, 'shape', None).__str__())
        print('group', k, out)
PYEOF
else echo "h5py not present in env_stage0"; fi
echo "=== date end"; date -Iseconds
