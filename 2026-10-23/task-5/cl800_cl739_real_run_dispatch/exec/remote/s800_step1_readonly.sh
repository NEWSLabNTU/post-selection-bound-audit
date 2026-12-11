nvidia-smi
# CL800 step 1 (dispatch r2 3428ad0d, section 3 step 1): read-only.  Hashes, existence tests, process and disk
# readings only.  Of the real label table it reads HEADER.json alone (its SHA and slices[].header_sha256); no array.
# Writes nothing, signals nothing.  Observed values only; the comparison is done locally (tools/compare_step1.py).
set -u
T=/home/thsxw/cl131/cl183_seed1/table_real
R=/home/thsxw/cl131/policy_real_cl231/runs/own
P=/home/thsxw/cl131/planted_signal_cl739
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "DATE $(date -Iseconds)"
echo "UPTIME $(cat /proc/uptime)"
echo "ACCOUNT $(id -un)"
echo "ITEM1_header_sha $(sha256sum $T/HEADER.json | cut -d' ' -f1)"
$PY -I -B - "$T/HEADER.json" <<'PYEOF'
import json, sys
h = json.load(open(sys.argv[1], encoding='utf-8'))
print('ITEM1_slice_header_sha ' + json.dumps([s.get('header_sha256') for s in h['slices']]))
PYEOF
cd $R && sha256sum actions/G_direct_s*.csv actions/P_del_s*.csv selection/G_direct_s*.json selection/P_del_s*.json \
  report_P7.json report_P8.json | sed 's/^/ITEM2 /'
echo "ITEM3_object_ids $(sha256sum $P/inputs/object_ids_cache.json | cut -d' ' -f1)"
echo "ITEM3_retention_gate $(sha256sum $P/inputs/PUSH63_DONE.md | cut -d' ' -f1)"
if test -d /home/thsxw/cl131/policy_pipeline_v1_0/features; then echo "ITEM3_features_dir present"; else echo "ITEM3_features_dir absent"; fi
if test -e $P/real_v13; then echo "ITEM4_real_v13 exists"; else echo "ITEM4_real_v13 absent"; fi
if test -x $PY; then echo "ITEM4_python present"; else echo "ITEM4_python absent"; fi
$PY -V
df -h $P
echo "ITEM5_avail_bytes $(df -B1 --output=avail $P | tail -1 | tr -d ' ')"
echo "ITEM5_mps $(ps -eo comm= | grep -c 'cuda-mp[s]')"
ps -u "$(id -un)" -o pid=,etime=,args= | grep -E 'cl162\.run_plante[d]|cl162\.driver_plante[d]|s07_watchdo[g]' | cut -c1-300
echo "ITEM5_own_cl739_processes $(ps -u "$(id -un)" -o args= | grep -cE 'cl162\.run_plante[d]|cl162\.driver_plante[d]|s07_watchdo[g]')"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
echo "DATE $(date -Iseconds)"
echo "=== end"
