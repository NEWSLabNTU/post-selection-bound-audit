nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 08: read-only fetch of the r4 confirmation (synthetic gains only).  Prints sha256 then a base64 tar.gz.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
cd $R
L=$(find runs/s08_r4_P runs/s08_r4_G runs/kill_r4 logs/run_r4.status logs/run_r4_wrapper.log logs/tests_supp08.log logs/s08_r4_* logs/cmp05_s08_r4_* logs/cmp07_s08_r4_* logs/kill_r4.out run_r4.sh inputs/driver_kill_r4.json -type f \( -name '*.json' -o -name '*.log' -o -name '*.txt' -o -name '*.time' -o -name '*.stdout' -o -name '*.stderr' -o -name '*.status' -o -name '*.out' -o -name '*.csv' -o -name '*.sh' -o -name '*.partial' \) 2>/dev/null | grep -v '/actions/' | grep -v 'fits.jsonl' | grep -v 'overlap_pairs' | sort)
echo "--- sha256"
sha256sum $L
echo "--- base64 tar.gz"
tar -cf - $L | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
