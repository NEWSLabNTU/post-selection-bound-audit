nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 09: read-only fetch of the r5 confirmation (synthetic gains only).  Prints sha256 then a base64 tar.gz.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
cd $R
L=$(find runs/s11_final_P runs/s11_final_G logs/run_final.status logs/run_final_wrapper.log logs/tests_supp11.log logs/s11_final_* logs/cmp05_s11_final_* logs/cmp07_s11_final_* run_final.sh -type f \( -name '*.json' -o -name '*.log' -o -name '*.txt' -o -name '*.time' -o -name '*.stdout' -o -name '*.stderr' -o -name '*.status' -o -name '*.out' -o -name '*.csv' -o -name '*.sh' -o -name '*.partial' \) 2>/dev/null | grep -v '/actions/' | grep -v 'fits.jsonl' | grep -v 'overlap_pairs' | sort)
echo "--- sha256"
sha256sum $L
echo "--- base64 tar.gz"
tar -cf - $L | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
