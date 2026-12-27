nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
cd /mnt/evo/thsxw/cl1346_pre06_b01
[ ! -e warm.sh ]
cat > warm.sh <<'RUN'
#!/bin/bash
# Reads the 5,858 input files once into the page cache (11.6 GB), four at a time, ordinary disk priority. Nothing is written, no program of the run is touched: the six passes,
# which stood in one and the same queue of small files at 0.8 MB/s, then find them in memory.
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
date "+%F %T"
ls -f /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/w/ | grep '\.npz$' | nice -n 19 ionice -c 2 -n 4 xargs -P 4 -I{} dd if=/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/w/{} of=/dev/null bs=4M status=none
date "+%F %T done"
RUN
tmux -L cl1346b02 -f /dev/null new-session -d -s warm "bash warm.sh 2>&1 | tee warm.txt"
io() { awk '/^rchar/{print $2}' /proc/601878/io; }
a=$(io); sleep 40; b=$(io); echo "one pass reads $(( (b-a)/40000 )) KB/s, $((b/1000000)) MB so far"; cat warm.txt
awk '$3=="sdb"{printf "%.0f\n",$6*512}' /proc/diskstats
