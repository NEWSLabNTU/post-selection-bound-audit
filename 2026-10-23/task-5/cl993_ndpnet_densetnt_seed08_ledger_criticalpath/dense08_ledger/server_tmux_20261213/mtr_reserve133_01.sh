nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: the free-space rule of the MTR shared noise queue on 133 (another session's). Reads no result file.
D=/var/tmp/thsxw_mtr_womd06_133_curves_20261212; S=/var/tmp/thsxw_mtr_womd_share_pkg_20261212
echo "--- RESERVE.json"; cut -c1-600 $D/reg_0p1m/RESERVE.json; echo
ls -la $S | cut -c1-140
echo "--- space rules in the shared package and driver"
grep -nEi 'reserve|space|avail|df |free_b' $S/*.sh $D/tools/*.sh 2>/dev/null | cut -c1-330 | head -60
for f in $S/*.log; do echo "--- tail $f"; tail -n 18 "$f" | cut -c1-260; done
echo "--- procs"; pgrep -u "$(id -un)" -af 'shareq|share_pkg|noise_reg' | cut -c1-260
date -Is; df -B1 --output=avail /var/tmp | tail -1
