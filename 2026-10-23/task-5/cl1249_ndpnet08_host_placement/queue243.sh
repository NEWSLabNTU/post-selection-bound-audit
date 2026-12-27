set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux list-sessions -F '#S' | grep -E '^cl1180_n1$|^cl1187_switch$' || :
sha256sum code/config_N1_02.json code/runner.py code/check_zero.py switch_n2_06/config_N2_06.json switch_n2_06/switch_n2_06.sh
for p in N1_20261006 N2_20261006 N1_20261007 N1_20261008; do
  printf '%s done ' "$p"
  find done -maxdepth 1 -type f -name "$p*" -printf '.\n' | wc -l
done
awk '$2=="SHARD_START" && $3 ~ /^N1_20261006_/ {print $1,$2,$3,$4,$5} $2=="SHARD_RC" && $3 ~ /^N1_20261006_/ {print $1,$2,$3,$4,$5,$6} $2=="JOB_END" || $2=="GATE_R_HIT" {print $1,$2,$3}' job_N1.log
date -Is
