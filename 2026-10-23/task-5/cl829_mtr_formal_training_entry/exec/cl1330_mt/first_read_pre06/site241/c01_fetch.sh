nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /mnt/evo/thsxw/cl1346_pre06_b01
date "+%F %T"; ls; ls run/planted/root/admin run/blank/root/admin
[ -e FINISHED ] || echo "NOT FINISHED"
F=$(ls READ.txt NUMBERS.json go_planted.txt go_blank.txt console.txt follow.txt run/MADE.json run/*/root/admin/EXIT_*.json run/*/root/admin/CHECK_*.json run/*/root/admin/HANDED_*.json run/*/root/admin/HOLD_*.json run/*/parent_*.txt 2>/dev/null || true)
echo "=== SUMS"; sha256sum $F
echo "=== APART"
/usr/bin/python3 - <<'PY'
import glob, json
for p in sorted(glob.glob('run/*/root/admin/PRELABEL_*.json')):
    x = json.load(open(p))
    print(p, json.dumps({k: x.get(k) for k in ('apart_mm', 'apart_feature', 'apart_windows', 'unequal', 'below_a_hundredth', 'windows', 'bytes', 'files', 'seconds', 'read_seconds', 'peak_mb', 'unrecorded')}))
PY
echo "=== PACK"; tar czf - $F | base64 -w 200; echo "=== END"
df -h /mnt/evo /home | cat
