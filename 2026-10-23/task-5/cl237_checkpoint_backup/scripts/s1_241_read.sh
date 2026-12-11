# CL237 step 1 on 241: READ-ONLY (nvidia-smi, ls, stat, sha256sum). No access to policy_real_cl231.
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
uptime
R2=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
R3=/home/thsxw/unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1
for f in /home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt $R2/RUN_LINEAGE.jsonl $R3/RUN_LINEAGE.jsonl; do
  stat -c '%s %n' "$f"; sha256sum "$f"; done
for R in $R2 $R3; do echo "== $R/checkpoints"; ls $R/checkpoints | wc -l; ls $R/checkpoints | grep -c '\.part$'; done
