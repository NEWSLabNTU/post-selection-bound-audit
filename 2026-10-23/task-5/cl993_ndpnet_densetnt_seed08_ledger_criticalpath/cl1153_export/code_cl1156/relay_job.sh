# CL1156 on 133: the three verified exports and their lists to the share. CPU only, nice 19. Deletes nothing.
set -u
W=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/cl1156_work; export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=; PY=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
echo "$(date -Is) JOB_START pid $$ share free $(df -B1 --output=avail /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay | tail -1 | tr -d ' ')"
nice -n 19 "$PY" -B "$W/code/copy_verified.py" relay "$W/code/config_cl1156.json"; rc=$?
echo "$(date -Is) JOB_END relay rc=$rc"; echo "$(date -Is) relay rc=$rc" > "$W/ENDED_${TAG:-01}"; exit "$rc"
