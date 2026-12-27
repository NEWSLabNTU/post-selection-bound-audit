nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: digests of the model code in the allowed folders, what the NDPNet dependency folder holds, the training logs' weight digests. Writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202; N=/home/thsxw/ndpnet_womd_prep_20261202
lscpu | grep -i '^CPU(s)'; cat /proc/loadavg
echo "== dense"; find "$D/run03/densetnt/formal" "$D/run03/shared" -type f \( -name '*.py' -o -name '*.so' -o -name '*.yaml' \) -exec sha256sum {} +
echo "== ndpnet"; find "$N/ndpnet" "$N/shared" -type f -name '*.py' -not -path '*/graph_deps/*' -not -path '*/deps/*' -exec sha256sum {} +
echo "== top"; ls "$N" "$N/ndpnet" "$N/ndpnet/executor"; ls -d "$N"/*deps* "$N"/ndpnet/*/*deps* "$D"/*deps* "$D"/run03/* 2>/dev/null
for d in $(ls -d "$N"/deps "$N"/ndpnet/executor/graph_deps 2>/dev/null); do echo "-- $d"; ls "$d" | head -40; done
grep -n "python\|PYTHONPATH\|deps" "$N/two_seed_launcher/run_serial.sh" "$N/two_seed_launcher/train_seed.py" "$N/seed08_launcher/run_seed08.sh" | cut -c1-260
ls -la "$N"/formal_06_07/*/ "$N"/formal_08/*/ | head -40
