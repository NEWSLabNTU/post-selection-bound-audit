set -eu
date -Is; hostname; id -un
for p in /home/thsxw /mnt/renegade/thsxw; do
 df -B1 "$p"; stat -fc '%T %S %a %d' "$p"; findmnt -no FSTYPE,OPTIONS -T "$p"
done
if command -v quota >/dev/null; then quota -s || echo quota_rc=$?; else echo NO_QUOTA_TOOL; fi
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
for p in /home/thsxw/dense_B1_cl1306 /mnt/renegade/thsxw/dense_B1_cl1306 /mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306; do
 if test -e "$p" || test -L "$p"; then echo PRESENT "$p"; else echo ABSENT "$p"; fi
done
cd /home/thsxw/dense_subset118_20261214
ls done | cut -c1-8 |sort |uniq -c
awk '$2=="SEED_TOTAL" || $2=="JOB_END" || $2=="JOB_START" || ($2=="SHARD_RC" && $4!="rc=0"){print substr($0,1,93)}' job.log |tail -12
tail -5 job.log |cut -c1-64
date -Is
