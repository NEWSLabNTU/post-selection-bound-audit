nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
date -Is
grep -c '^processor' /proc/cpuinfo
cat /proc/loadavg
df -B1 /home/thsxw/labdrive_home 2>&1 | tail -1
mount | grep labdrive_home | cut -c1-200
F=/home/thsxw/mtr_formal_118/smoke_v1/reference_smoke_b.json
sha256sum "$F"
echo "== CONFIG_JSON_BEGIN"
cat "$F"
echo
echo "== CONFIG_JSON_END"
echo READ_118_CONFIG_DONE
