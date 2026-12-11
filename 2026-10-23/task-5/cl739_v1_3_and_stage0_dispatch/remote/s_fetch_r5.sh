nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 09: read-only fetch of the r5 confirmation (synthetic gains only).  Prints sha256 then a base64 tar.gz.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
cd $R
L=$(find runs/s09_r5_P runs/s09_r5_G logs/run_r5.status logs/run_r5_wrapper.log logs/tests_supp09.log logs/s09_r5_* logs/cmp05_s09_r5_* logs/cmp07_s09_r5_* run_r5.sh -type f \( -name '*.json' -o -name '*.log' -o -name '*.txt' -o -name '*.time' -o -name '*.stdout' -o -name '*.stderr' -o -name '*.status' -o -name '*.out' -o -name '*.csv' -o -name '*.sh' -o -name '*.partial' \) 2>/dev/null | grep -v '/actions/' | grep -v 'fits.jsonl' | grep -v 'overlap_pairs' | sort)
echo "--- sha256"
sha256sum $L
echo "--- base64 tar.gz"
tar -cf - $L | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
