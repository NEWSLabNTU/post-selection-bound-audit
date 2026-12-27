nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: are there local copies of my ledgers and checkpoints on 118, and how fast is the lab drive
E=/home/thsxw/mtr_eval_118_20261212
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
date -Is
find $E -maxdepth 6 -name LEDGER.jsonl -not -path '*/score_gates*' 2>/dev/null | head -60
find $E -maxdepth 5 -name '*.ckpt*' -size +10M 2>/dev/null | head
grep -o '"checkpoint[a-z_]*": *"[^"]*"' $E/prod_r1/jobs/checks_gpu1/gpu1_cert_off_s06.json
df -h /home/thsxw/labdrive_home /home/thsxw /dev/shm | cut -c1-120
grep labdrive /proc/mounts | cut -c1-400
F=$(ls $L/prod_formal_s06/w | sed -n 2001p)
S=$(date +%s.%N); cat $L/prod_formal_s06/w/$F | wc -c; N=$(date +%s.%N); echo "one shard seconds $(echo "$N - $S" | bc)"
date -Is
