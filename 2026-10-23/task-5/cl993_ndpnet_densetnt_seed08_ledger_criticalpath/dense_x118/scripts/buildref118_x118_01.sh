nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-06 on 118: build the 06 reference rows from the uploaded stream; REF_OK only on PASS. Launches nothing.
set -u
J=/home/thsxw/dense_x118_20261211
PY=/home/thsxw/cl820/cl823/venv/bin/python
echo "START $(date -Is)"
sha256sum "$J/ref/ledger06_fh95_rows.gz"
CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/build_ref.py" "$J/ref/ledger06_fh95_rows.gz" "$J/code/first_hour_windows.txt" 30218efeebdc7162d884ec8961ecaee2b276ee964f5e1f9818510ef51f2b4538 58756 "$J/ref/ledger06_fh95.sqlite"
rc=$?
echo "BUILD_EXIT $rc"
if [ "$rc" = 0 ]; then date -Is > "$J/ref/REF_OK"; fi
ls -l "$J/ref"; df -B1 /home
echo "END $(date -Is)"
