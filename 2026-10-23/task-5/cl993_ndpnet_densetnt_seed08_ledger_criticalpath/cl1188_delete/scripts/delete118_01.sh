nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1188 section 3 item 4 on 118, tmux cl1188_delete: the approved program in mode "delete" (all 36 copies on the lab drive read back first, then the 36 files it names). Owner's words 2026-12-14 13:55 and the message naming host 118 and /home/thsxw/dense_n1zero118_20261213/runs/. Only after its mode "check" ended with CHECK_OK files 36.
set -eu; O=/home/thsxw/dense_main118_20261214/cl1188_delete; echo "eecad72feb993c179eeca8234d6e236821fcf4ec75567f33cef0b4b6f5ad5f50  $O/delete_n1zero118.py" | sha256sum -c
tmux has-session -t "=cl1188_delete" 2>/dev/null && { echo REFUSED_session; exit 1; }
tmux new-session -d -s cl1188_delete "nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B $O/delete_n1zero118.py delete >> $O/screen.log 2>&1"; sleep 5; tmux ls; cat $O/screen.log | cut -c1-200
