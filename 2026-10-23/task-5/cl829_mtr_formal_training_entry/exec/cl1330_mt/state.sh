set -eu
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
hostname
sha256sum CLOSED.json code/PACKAGE.tsv
for f in TRAINING_HOLD GPU0.priority.json downstream 2026100{6,7,8}_{predict,pair};do if test -L "$f"; then echo "$f unknown";elif test -e "$f";then echo "$f present";else echo "$f absent";fi;done
df -B1 .;df -i .;ulimit -n
for n in 1 2 3; do
date -Is
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
grep -E '^Mem(Total|Available)|^SwapTotal' /proc/meminfo
cat /proc/loadavg
if test "$n" != 3;then sleep 3;fi
done
vmstat 1 3
