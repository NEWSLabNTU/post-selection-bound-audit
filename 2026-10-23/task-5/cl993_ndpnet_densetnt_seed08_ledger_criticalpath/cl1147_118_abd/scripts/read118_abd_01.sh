nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 step 1 on 118, read only: weights, code, inputs, the zero job's markers and processes. Writes nothing.
echo "NOW $(date -Is) HOST $(hostname) NPROC $(nproc) LOAD $(cat /proc/loadavg)"
R=/home/thsxw/ndpnet_womd_prep_20261202; O=/home/thsxw/ndp_hours118_20261211; Z=/home/thsxw/dense_n1zero118_20261213
NAS=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
echo "== NDPNet weights on this host"
for d in "$R/formal_06_07/20261006" "$R/formal_06_07/20261007" "$R/formal_08/20261008"; do ls -la "$d" | cut -c1-200; sha256sum "$d/epoch32.ckpt" "$d/training_config.json"; done
echo "== NDPNet weights on the lab share"
ls -d "$NAS"/private_ndpnet_s0*; for d in "$NAS"/private_ndpnet_s06_20261209 "$NAS"/private_ndpnet_s07_20261210 "$NAS"/private_ndpnet_s08_20261211; do nice -n 10 sha256sum "$d/epoch32.ckpt"; done
echo "== NDPNet code of 12-11"
(cd "$O" && find entry sources code -path sources/deps -prune -o -type f -print | sort | xargs sha256sum)
echo "DEPS_LISTING $(cd "$O/sources/deps" && find . -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-64) files $(find "$O/sources/deps" -type f | wc -l) bytes $(du -sb "$O/sources/deps" | cut -f1)"
echo "== 12-11 checks"; cat "$O/smoke_check.json" | tr '\n' ' '; echo; cat "$O/cpu_dryrun_check.json" | tr '\n' ' '; echo; tail -3 "$O/cpu_dryrun.log"
echo "== zero job"
ls -la "$Z" "$Z/done" "$Z/sessions" "$Z"/sessions/*/ | cut -c1-160
(cd "$Z" && sha256sum code/* entry/* shards/*; find sources -type f | sort | xargs sha256sum)
grep -nE "JOB_START|JOB_STOP|JOB_END|LANE_END|DRYRUN_EXIT" "$Z/job.log" | cut -c1-200
echo "== processes of this account naming the zero job"; pgrep -u "$(id -u)" -af dense_n1zero118_20261213 | cut -c1-260
echo "== tmux"; tmux ls
echo "== compute processes"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,uid=,user=,etime=,args= -p "$p" | cut -c1-200; done
echo "== new folder"; ls -ld /home/thsxw/cl1147_118_abd 2>&1
df -B1 --output=target,avail / /mnt/renegade; free -b | head -2
echo "END $(date -Is)"
