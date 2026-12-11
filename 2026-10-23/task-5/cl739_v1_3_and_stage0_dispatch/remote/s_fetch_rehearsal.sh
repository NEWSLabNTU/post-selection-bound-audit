nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 read-only fetch of the rehearsal summaries (synthetic gains): logs, driver records, readouts, group STATUS /
# CONFIG / report / DONE / timing files.  No .npy, no weights.  Prints a gzip tar as base64 and its SHA list.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
cd $R
L=$(find logs inputs runs/chain/driver runs/chain/stage0 runs/chain/readout runs/chain/identity_check.json runs/chain/groups \
      runs/full_G_main_k08 runs/full_P_del_k04 runs/ref_v13_own \
      -type f \( -name '*.json' -o -name '*.log' -o -name '*.txt' -o -name '*.md' -o -name '*.time' -o -name '*.stdout' \
      -o -name '*.stderr' -o -name 'run.status' -o -name '*.csv' -o -name '*.jsonl' \) 2>/dev/null \
      | grep -v '/actions/' | grep -v 'object_ids_' | grep -v 'fits.jsonl' | sort)
echo "$L" | wc -l
echo "--- sha256"
sha256sum $L
echo "--- base64 tar.gz"
tar -cf - $L | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
