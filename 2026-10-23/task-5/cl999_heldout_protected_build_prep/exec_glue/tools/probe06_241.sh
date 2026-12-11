set -u
umask 077
# CL999A supplement 01 probe 06 (read-only, prints only): bound sources the held-out loader must call (frozen v5 copies)
# and the dev feature-table manifest/column list/check record, so the loader can be written from the pure functions.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
FZ=/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen/frozen
FD=/home/thsxw/cl131/policy_pipeline_v1_0/features
for f in $FZ/cl162v12/cl162/core.py $FZ/cl162v12/cl162/features_v1.py $FZ/cl131/cl131/common.py \
         $FZ/cl131/cl131/cache_build.py $FZ/cl131/cl131/model_adapter.py $FZ/cl131/cl131/ledger.py \
         $FZ/cl131/cl131/semantics.py; do
  echo "==FILE $f $(sha256sum "$f" | cut -c1-64) $(wc -l < "$f") lines"
  cat -n "$f"
done
echo "==FILE $FD/MANIFEST.json"; cat "$FD/MANIFEST.json"; echo
echo "==FILE $FD/CHECKS.json"; cat "$FD/CHECKS.json"; echo
echo "==FILE $FD/columns_v1_0.csv"; cat "$FD/columns_v1_0.csv"
echo "==FILE $FD/windows_index.csv (head)"; head -3 "$FD/windows_index.csv"; wc -l < "$FD/windows_index.csv"
echo "==FILE $FD/hcv_windows.csv (head)"; head -3 "$FD/hcv_windows.csv"
echo "==DIR /home/thsxw/cl131/policy_pipeline_v1_0"; ls -la /home/thsxw/cl131/policy_pipeline_v1_0
echo "==END"
